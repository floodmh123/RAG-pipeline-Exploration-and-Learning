"""
Phase 3 "redo" chunking - two changes from chunking.py/chunking_text.py,
both motivated by the retrieval-ceiling gap measured in the 9-mode sweep
(README.md's "Stage 2b" section) and the specific failure mode confirmed
by inspection afterward (a question's real answer and the chunk
containing it never share the named entity the question is phrased with,
because first-person narration refers to itself as "I"/"my," not by name):

1. PARAGRAPH-LEVEL granularity instead of sentence-level. The original
   segmentation prompt asked for "one coherent unit of content," which on
   dialogue-heavy narrative prose produced near-sentence-sized chunks
   (measured: 501 chunks, median 95 chars, 71% single-sentence). A short
   line like "She died just two years ago" never restates WHO "she" is -
   that's established several sentences earlier - so a retrieval method
   scoring this chunk alone against a question phrased with the real name
   has nothing to match. Grouping chunks to ~3-5 sentences (a short
   paragraph) keeps more of a pronoun's antecedent inside the same chunk
   as the fact about it, without ballooning granularity so far that
   unrelated facts get glued together - a natural paragraph break is
   still respected first, and a paragraph is only split further if it is
   longer than roughly 3-5 sentences.

2. CONTEXTUAL HEADINGS (Anthropic's "Contextual Retrieval," Sept 2024):
   for each chunk, a second LLM call is given the WHOLE document plus just
   that chunk, and asked for a short passage situating the chunk within
   the document - who/what it's about, which part of the story/filing
   it's from. This situating text is PREPENDED to the chunk's own text
   before it's used for retrieval, specifically to restore the subject a
   chunk's own sentence never names (e.g. "my mother died" -> prepended
   with "This passage is Helen Stoner recounting the death of her
   mother," putting "Helen Stoner" and "mother" back into the same chunk
   a keyword or embedding method can actually match). Both documents here
   (SEC filing: ~30K chars; Speckled Band: ~55K chars) are well within a
   single call's context window, so the FULL raw document is used as
   context for every chunk - no summarization/truncation needed, matching
   Anthropic's own recommended approach for a document this size.

Produces NEW cache files (ensg_chunks_contextual.json,
speckled_band_chunks_contextual.json) rather than overwriting the existing
ensg_chunks.json/speckled_band_chunks.json - so Phase 1/2's already-
published results and Phase 3's own Stage 1/Stage 2 BM25 reports (which
depend on the original chunking) stay reproducible, and the new chunking
can be compared old-vs-new the same way every other Phase 3 redesign has
been (coverage, groundedness, etc.).
"""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from chunking_text import split_into_windows

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "phase 1" / "ingestion"))
from chunking import client, MODEL


SEGMENTATION_PROMPT = """You are segmenting one portion of a document into short-paragraph-sized chunks for a search index. The text below was extracted from the source, so its original paragraph/line spacing may not be reliable - judge chunk boundaries by meaning, not by whitespace or punctuation alone.

Group the text into chunks of roughly 3-5 sentences each - a short paragraph's worth of content, not a single sentence and not several paragraphs. If a natural paragraph in the source is already about this size, keep it as one chunk. If a paragraph is much longer than that, split it into multiple chunks of roughly this size, at sentence boundaries - never split a single sentence across two chunks. 3-5 sentences is a target, not a hard rule: a very short standalone line of dialogue can stay its own chunk rather than be padded out.

Copy each chunk's text verbatim from the source - do not paraphrase, summarize, or drop any content.

For each chunk, give:
1. "text": the exact chunk content, copied verbatim from the source text.
2. "section": a short label (2-4 words) describing what this chunk covers.

Respond with ONLY a JSON array of these objects, no other text.

Text:
{window_text}"""

CONTEXT_PROMPT = """<document>
{whole_document}
</document>

Here is the chunk we want to situate within the whole document:
<chunk>
{chunk_text}
</chunk>

Please give a short, succinct context (1-2 sentences) to situate this chunk within the overall document, for the purpose of improving search retrieval of the chunk - mention who or what it's about and which part of the document/story it comes from. Answer only with the succinct context itself, nothing else - no preamble, no quotation marks."""


def segment_paragraphs(window_text: str, max_retries: int = 2) -> list[dict]:
    """Same JSON-array-of-{text,section} contract as chunking.py's
    segment_page(), but with the paragraph-level (~3-5 sentence) prompt
    above instead of the original "one coherent unit" prompt. Hardened
    with the same retry-on-malformed-JSON pattern as chunking_text.py's
    wrapped segment_page(), for the same underlying reason."""
    if not window_text.strip():
        return []

    prompt = SEGMENTATION_PROMPT.format(window_text=window_text)
    last_error = None
    for attempt in range(max_retries + 1):
        response = client.chat.completions.create(
            model=MODEL,
            max_tokens=6000,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = response.choices[0].message.content.strip()
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        try:
            return json.loads(raw)
        except json.JSONDecodeError as e:
            last_error = e
    raise ValueError(f"segment_paragraphs produced invalid JSON after {max_retries + 1} attempt(s): {last_error}")


def generate_chunk_context(whole_document: str, chunk_text: str) -> str:
    """Anthropic Contextual Retrieval: asks an LLM to situate one chunk
    within the whole document, using the full document as context (both
    corpora here are small enough that no truncation/summarization is
    needed). Returns a short (1-2 sentence) situating passage, meant to be
    PREPENDED to the chunk's own text before indexing - never shown on its
    own, same "not a real answer, exists only to improve retrieval" spirit
    as hyde.py's hypothetical answers.
    """
    prompt = CONTEXT_PROMPT.format(whole_document=whole_document, chunk_text=chunk_text)
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip()


def chunk_document_with_context(
    raw_text: str,
    cache_path: Path | None = None,
    max_workers: int = 4,
    overlap_chars: int = 500,
    window_chars: int = 3000,
) -> list[dict]:
    """Full pipeline: paragraph-level segmentation (windowed + overlap-
    dedupe, same pattern as chunking_text.py's chunk_text_file()) followed
    by per-chunk contextual-heading generation. Each returned chunk has:
        "text": context + "\\n\\n" + original_text - this is what gets
            embedded/BM25-indexed, and what retrieval_coverage.py's
            exact-substring check runs against (a golden-set source_quote
            still matches here, since the original text is preserved
            verbatim as a substring - only prepended to, never altered).
        "section": the short 2-4 word label from segmentation (unchanged
            role from the original chunking - used for citation display).
        "context": the contextual heading on its own, kept separately in
            case a report wants to show it distinctly from the real text.
        "original_text": the segmented text before the context was
            prepended, kept for clarity/debugging.
    """
    if cache_path and cache_path.exists():
        with cache_path.open(encoding="utf-8") as f:
            return json.load(f)

    windows = split_into_windows(raw_text, window_chars)
    window_inputs = []
    for i, window in enumerate(windows):
        if i == 0:
            window_inputs.append(window)
        else:
            overlap = windows[i - 1][-overlap_chars:]
            window_inputs.append(overlap + window)

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        per_window_chunks = list(executor.map(segment_paragraphs, window_inputs))

    seen_texts = set()
    raw_chunks = []
    for window_chunks in per_window_chunks:
        for chunk in window_chunks:
            if chunk["text"] in seen_texts:
                continue
            seen_texts.add(chunk["text"])
            raw_chunks.append(chunk)

    def _contextualize(chunk: dict) -> dict:
        context = generate_chunk_context(raw_text, chunk["text"])
        return {
            "text": f"{context}\n\n{chunk['text']}",
            "section": chunk["section"],
            "context": context,
            "original_text": chunk["text"],
        }

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        final_chunks = list(executor.map(_contextualize, raw_chunks))

    if cache_path:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        with cache_path.open("w", encoding="utf-8") as f:
            json.dump(final_chunks, f, indent=2, ensure_ascii=False)

    return final_chunks
