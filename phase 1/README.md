# Phase 1 — Embedding-Only Retrieval, and Why It Isn't Enough

This is the first phase of a from-scratch RAG (Retrieval-Augmented Generation) learning
project. The goal of this repo is not to ship a polished product — it's to build each
piece of a RAG pipeline by hand, verify every claim empirically against a real document,
and understand *why* each technique exists by first watching the simpler approach fail.

## What's in this phase

A minimal end-to-end pipeline, built against a real SEC 8-K filing (The Ensign Group's
~$1.06B acquisition of 38 Texas skilled nursing facilities from Cantex):

1. **Ingestion** (`ingestion/chunking.py`) — extracts text from the filing PDF and uses
   an LLM to segment it into semantically coherent chunks, page by page, with overlap
   between pages so facts that span a page break aren't lost. See the Findings section
   below for why this approach was chosen over naive regex/whitespace chunking.
2. **Embedding** (`embedding/embedding.py`) — turns chunk text (and queries) into vectors
   using OpenAI's `text-embedding-3-small`, via a single batched API call rather than one
   call per chunk.
3. **Retrieval** (`retrieval/embedding_search.py`) — a pure cosine-similarity vector
   search (`EmbeddingIndex`): embed every chunk once, embed the query, rank by cosine
   similarity, return the top-k.
4. **Evaluation** (`eval/golden_set.py`, `eval/embedding_search_results.md`) — a
   hand-curated set of 10 question/answer pairs, each grounded in an exact verbatim
   quote from the source document (not a chunk ID or section label — chunking is
   non-deterministic between runs, so quote-based ground truth is the only thing that
   stays valid regardless of how the document happens to get chunked).

## Findings: where embedding-only search succeeds, and where it breaks

Running the full golden set through `EmbeddingIndex` alone: **7 out of 10 questions**
had their source evidence land in the top-5 retrieved chunks.

The 3 misses are not random — they share a specific, structural cause:

- **"Who is Ensign's Chief Executive Officer?"** (expected: *Barry Port*) — the top-5
  results were all topically *adjacent* chunks (contact info, a "more information
  available at..." boilerplate line, a registrant-info block) — none contained the name.
- **"Has the Cantex acquisition already closed?"** (a trap question — it hasn't;
  closing is expected March 2027) — retrieval surfaced general transaction-overview
  chunks, not the one specific clause stating the deal hadn't closed yet.
- **"Will Ensign retain ownership of the ancillary businesses?"** (also a trap — no,
  they expect to divest them) — similarly, the precise answer-bearing clause didn't
  make the top-5, even though broadly related chunks did.

**Why this happens:** an embedding model doesn't encode "does this chunk answer the
question" — it encodes what general topic, register, and content a chunk is *about*,
compressed into one fixed-length vector. A question like "who is the CEO" and a chunk
that's generically about "the company's investor contact information" can land in the
same semantic neighborhood, because both are topically about *Ensign, as a company* —
even though one contains the actual answer and the other doesn't. Embedding search is
good at **topic matching**, not **fact matching**. It reliably finds "things in the
right neighborhood," but has no mechanism to specifically prefer "the one sentence that
actually answers this."

This is the concrete, measured motivation for Phase 2: adding **keyword-based (sparse)
retrieval** such as BM25 to complement embeddings. Sparse retrieval is comparatively
strong on exact terms, proper nouns, and specific phrasing — the exact failure pattern
seen here — because it matches on literal token overlap rather than topical similarity.
Hybrid retrieval (combining both signals) is the planned next step.

## Other things learned building this phase

- **PDF text extraction doesn't preserve paragraph structure** — `pypdf`'s
  `.extract_text()` returns text without reliable blank-line breaks, so naive
  `split("\n\n")` paragraph splitting doesn't work.
- **Regex/heuristic sentence splitting is unreliable on financial text** —
  `split(".")` breaks dollar amounts and percentages (`"$1.06 billion"` →
  `"...$1"` + `"06 billion..."`), since decimal points look identical to sentence-ending
  periods to a naive splitter. This is why chunking here is LLM-driven (segment "by
  meaning," not by punctuation).
- **Asking an LLM to reproduce an entire large document verbatim in one call is risky**
  — a single whole-document segmentation call was measured to silently *drop* 3 of 10
  golden-set facts entirely (not reword or split them — the content was verifiably
  absent from the output). Switching to **per-page segmentation** (smaller completeness
  burden per call, run in parallel) eliminated this failure across repeated test runs.
- **Per-page segmentation introduces its own narrower risk**: a fact can get cut exactly
  at a page boundary. Fixed by prefixing each page's input with a tail-overlap of the
  previous page, then de-duplicating the resulting exact-duplicate chunks.
- **LLM output-token budgets must scale with input size** when the model is asked to
  echo back large portions of its input — a too-small `max_tokens` silently truncates
  the response into invalid JSON, which surfaces as a confusing parse error rather than
  an obvious "ran out of tokens" signal.

## Running it

```bash
cd "phase 1"
uv sync
# .env needs OPENAI_API_KEY=sk-...
uv run python -c "
import sys
sys.path.insert(0, 'ingestion'); sys.path.insert(0, 'retrieval'); sys.path.insert(0, 'eval')
from pathlib import Path
from chunking import chunk_pdf
from embedding_search import EmbeddingIndex

chunks = chunk_pdf(Path('sample_data/sec_filings/ensg_8k.pdf'), cache_path=Path('data/processed/ensg_chunks.json'))
index = EmbeddingIndex(chunks)
for r in index.search('How much is the Bridge Facility from Truist Bank?', k=3):
    print('-', r['section'], '|', r['text'][:100])
"
```

See `eval/embedding_search_results.md` for the full set of retrieval results against
every golden-set question.
