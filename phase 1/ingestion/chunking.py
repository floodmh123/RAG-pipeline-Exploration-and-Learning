"""
Ingests a single PDF: extracts its text per page, then asks an LLM to
segment each page's text into logical chunks by meaning - not by whitespace
or punctuation, since neither survives PDF extraction reliably. Concretely
verified failures that ruled out those naive approaches:
- pypdf's extract_text() does not preserve blank-line paragraph breaks.
- splitting on "." breaks decimal numbers apart (e.g. "$1.06 billion" ->
  "$1" + "06 billion"), a serious problem for a financial document.

Segmentation runs PER PAGE, not on the whole document in one call. Whole-
document segmentation was tried first and silently dropped real facts in
one run (3 of 10 golden-set quotes vanished entirely, not just reworded or
split) - the model is less likely to lose content when it only has to
faithfully reproduce one page at a time instead of an entire filing. This
also fixes the earlier scaling problem (one giant call growing linearly
with document size) and lets pages run in parallel.

To handle facts that span a page break (confirmed to actually happen - one
run split "...real estate portfolio will increase to 227 real" | "estate
portfolio will increase to 227 properties nationwide" exactly at a page
boundary), each page's input is prefixed with the tail of the previous
page's text before segmentation. This means the overlapping region gets
segmented twice (once as the end of page N's own call, once as the start
of page N+1's input) - chunk_pdf() deduplicates exact-duplicate chunk text
afterward so genuinely new content survives while pure repeats don't.
"""

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pypdf import PdfReader
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"


def extract_pdf_pages(file_path: Path) -> list[str]:
    reader = PdfReader(str(file_path))
    return [page.extract_text() for page in reader.pages]


def segment_page(page_text: str) -> list[dict]:
    """Asks an LLM to split one page's text into logical chunks by meaning.
    Returns a list of {"text": ..., "section": ...} dicts."""
    if not page_text.strip():
        return []

    prompt = f"""You are segmenting one page of a document into distinct chunks for
a search index. The text below was extracted from a PDF, so its original
paragraph/line spacing may not be preserved - judge chunk boundaries by
meaning, not by whitespace or punctuation.

Split it into logical chunks - each chunk should be one coherent unit of
content (e.g. one clause of an agreement, one financial fact with its
context, one quoted statement). Copy each chunk's text verbatim from the
source - do not paraphrase, summarize, or drop any content.

For each chunk, give:
1. "text": the exact chunk content, copied verbatim from the source text.
2. "section": a short label (2-4 words) describing what this chunk covers.

Respond with ONLY a JSON array of these objects, no other text.

Text:
{page_text}"""
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=6000,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = response.choices[0].message.content.strip()
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(raw)


def chunk_pdf(
    file_path: Path,
    cache_path: Path | None = None,
    max_workers: int = 4,
    overlap_chars: int = 500,
) -> list[dict]:
    """Extracts and segments a PDF, one page at a time, in parallel - each
    page's input is prefixed with the last overlap_chars of the previous
    page, so a fact spanning a page break appears whole in at least one
    call. Exact-duplicate chunks (from the overlapping region being
    segmented twice) are dropped afterward. If cache_path exists, loads the
    cached chunks instead of re-running segmentation - delete that file to
    force a fresh re-chunk."""
    if cache_path and cache_path.exists():
        with cache_path.open(encoding="utf-8") as f:
            return json.load(f)

    pages = extract_pdf_pages(file_path)
    page_inputs = []
    for i, page_text in enumerate(pages):
        if i == 0:
            page_inputs.append(page_text)
        else:
            overlap = pages[i - 1][-overlap_chars:]
            page_inputs.append(overlap + page_text)

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        per_page_chunks = list(executor.map(segment_page, page_inputs))

    seen_texts = set()
    chunks = []
    for page_chunks in per_page_chunks:
        for chunk in page_chunks:
            if chunk["text"] in seen_texts:
                continue
            seen_texts.add(chunk["text"])
            chunks.append(chunk)

    if cache_path:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        with cache_path.open("w", encoding="utf-8") as f:
            json.dump(chunks, f, indent=2, ensure_ascii=False)

    return chunks


if __name__ == "__main__":
    chunks = chunk_pdf(
        Path("sample_data/sec_filings/ensg_8k.pdf"),
        cache_path=Path("data/processed/ensg_chunks.json"),
    )
    print(f"{len(chunks)} chunks ready (cached at data/processed/ensg_chunks.json)")
