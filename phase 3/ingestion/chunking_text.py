"""
Chunks a plain-text document (not a PDF) using the same meaning-based
segmentation as phase 1's chunking.py - reused directly (segment_page() is
already PDF-agnostic; only extract_pdf_pages() and the PDF-specific I/O in
chunk_pdf() are not), so this file exists only to supply plain-text "pages"
in its place.

A .txt file has no natural page boundaries, so this splits the text into
fixed-size windows instead, breaking at a paragraph boundary near the target
size rather than mid-sentence/mid-word - approximating what a PDF page
boundary gives chunk_pdf() for free. The same overlap + exact-duplicate-
dedupe strategy from chunk_pdf() is reused for the same reason: a fact
split across two windows should still appear whole in at least one
segmentation call.

segment_page() itself has no JSON validation/retry (confirmed: running it
over this story's 20 windows hit "Expecting value" JSONDecodeError on 2 of
them - quote-heavy dialogue prose is more prone to this than the SEC
filing's legal text was, likely from an unescaped embedded quote inside a
chunk's "text" value). Rather than edit phase 1's already-finished,
already-reported chunking.py, the retry is added here instead, wrapping the
call - the same hardening pattern already used in generate.py/judge.py/
groundedness.py for the same underlying risk (response_format=json_object
guarantees valid JSON syntax, never that the content is well-formed).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "phase 1" / "ingestion"))

import json
from concurrent.futures import ThreadPoolExecutor

from chunking import segment_page as _segment_page


def segment_page(page_text: str, max_retries: int = 2) -> list[dict]:
    """Wraps phase 1's segment_page() with a retry on malformed JSON output -
    see module docstring for why this lives here instead of in chunking.py."""
    last_error = None
    for attempt in range(max_retries + 1):
        try:
            return _segment_page(page_text)
        except json.JSONDecodeError as e:
            last_error = e
    raise ValueError(
        f"segment_page produced invalid JSON after {max_retries + 1} attempt(s): {last_error}"
    )

WINDOW_CHARS = 3000


def split_into_windows(text: str, window_chars: int = WINDOW_CHARS) -> list[str]:
    """Splits text into ~window_chars-sized windows, breaking at the nearest
    paragraph boundary (a blank line) at or before the target size, so a
    window never cuts a paragraph in half. Falls back to a hard cut only if
    no paragraph boundary exists within the window."""
    windows = []
    pos = 0
    n = len(text)
    while pos < n:
        target = pos + window_chars
        if target >= n:
            windows.append(text[pos:])
            break
        break_at = text.rfind("\n\n", pos, target)
        if break_at == -1 or break_at <= pos:
            break_at = target
        windows.append(text[pos:break_at])
        pos = break_at
    return windows


def chunk_text_file(
    file_path: Path,
    cache_path: Path | None = None,
    max_workers: int = 4,
    overlap_chars: int = 500,
    window_chars: int = WINDOW_CHARS,
) -> list[dict]:
    """Same contract as phase 1's chunk_pdf(): reads file_path, segments it
    into {"text", "section"} chunks, caches to cache_path (loads from cache
    instead of re-chunking if it already exists)."""
    if cache_path and cache_path.exists():
        with cache_path.open(encoding="utf-8") as f:
            return json.load(f)

    with file_path.open(encoding="utf-8") as f:
        full_text = f.read()

    windows = split_into_windows(full_text, window_chars)
    window_inputs = []
    for i, window in enumerate(windows):
        if i == 0:
            window_inputs.append(window)
        else:
            overlap = windows[i - 1][-overlap_chars:]
            window_inputs.append(overlap + window)

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        per_window_chunks = list(executor.map(segment_page, window_inputs))

    seen_texts = set()
    chunks = []
    for window_chunks in per_window_chunks:
        for chunk in window_chunks:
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
    chunks = chunk_text_file(
        Path("sample_data/literature/speckled_band.txt"),
        cache_path=Path("data/processed/speckled_band_chunks.json"),
    )
    print(f"{len(chunks)} chunks ready (cached at data/processed/speckled_band_chunks.json)")
