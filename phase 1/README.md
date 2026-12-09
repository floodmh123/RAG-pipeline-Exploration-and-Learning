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
   question/answer set grounded in exact verbatim quotes from the source document (not
   a chunk ID or section label — chunking is non-deterministic between runs, so
   quote-based ground truth is the only thing that stays valid regardless of how the
   document happens to get chunked). Started as 10 hand-curated questions in this
   phase; later expanded to 57 across 8 question types as part of Phase 2's work (see
   that phase's README) — this file is shared between both phases, which is why it
   still lives here rather than being duplicated.

Generation (`generation/generate.py`) and LLM-as-Judge (`eval/judge.py`,
`eval/full_report.py`) were originally built in this phase, then moved to
`../phase 2/` once that phase's BM25 work made them part of a larger, ongoing
retrieval comparison rather than something specific to embedding-only search. See
`../phase 2/README.md` for the RAG-Triad methodology and full-pipeline results.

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

**Why this happens:** My guess is an embedding model doesn't encode "does this chunk answer the question". it encodes what general topic, register, and content a chunk is *about*,
compressed into one fixed-length vector. A question like "who is the CEO" and a chunk
that's generically about "the company's investor contact information" can land in the
same semantic neighborhood, because both are topically about *Ensign, as a company* —
even though one contains the actual answer and the other doesn't. Embedding search is
good at **topic matching**, not **fact matching**. It reliably finds "things in the
right neighborhood," but has no mechanism to specifically prefer "the one sentence that
actually answers this."

**Note:** `eval/embedding_search_results.md` was later regenerated against Phase 2's
expanded 57-question golden set (38/57 hits there) — the original 3 misses above are
still misses at that larger scale, and a new, more severe blind spot emerged
(false-premise questions). See `../phase 2/README.md` for that analysis.

## Candidate directions for Phase 2

Three retrieval techniques were discussed as possible fixes for the gap above. BM25 has
since been built and verified in Phase 2 (see that phase's README); HyDE and
cross-encoder reranking have not. Keeping all three documented here as originally
written, so the reasoning that motivated each isn't lost once Phase 2 moves past them:

- **BM25 / hybrid (sparse + dense) search.** Fixes exact-term misses cheaply (e.g. the
  CEO-name case — "Chief Executive Officer" is a literal, high-value term overlap BM25
  would catch). Risk: can also *break* currently-correct answers, since financial/legal
  boilerplate repeats semi-common defined terms ("Facility", "Closing") across many
  unrelated chunks, inflating irrelevant matches. Partially self-limiting (BM25's IDF
  term already down-weights ubiquitous words), further limited by rank-based fusion
  (e.g. RRF) rather than raw score combination — but whether it nets positive or
  negative on *this* corpus is an empirical question, not a given.
- **HyDE (Hypothetical Document Embeddings).** Embeds an LLM-generated hypothetical
  answer instead of the bare question, aiming to close the question/answer
  style mismatch. Risk: the hypothetical answer reflects the LLM's zero-shot *prior*
  about what this kind of answer usually looks like — for trap questions specifically
  (where the real answer contradicts the common pattern, e.g. "hasn't closed yet"), the
  hypothetical answer is likely to reproduce the *wrong*, more-common narrative and
  anchor retrieval to it, making exactly the hardest questions in this golden set worse,
  not better.
- **Cross-encoder reranking.** Unlike the bi-encoder used in this phase (query and
  chunk embedded independently, compared only by vector angle — which is why it learns
  "topic match" rather than "answer match"), a cross-encoder scores query and chunk
  *jointly* in one forward pass, letting it directly judge "does this chunk answer this
  question." Used as a second stage over a wider first-pass candidate pool (since it's
  too expensive to run against every chunk for every query). Hard limit: it can only
  re-rank candidates already in that pool — it can't recover a fact the first-pass
  retrieval (BM25/embedding) never surfaced at all.

The open question going into Phase 2: for each of this phase's 3 missed questions, is
the correct chunk present-but-low-ranked in the candidate pool (rerank could fix it), or
absent from the pool entirely (only a different first-pass retrieval method could)? That
distinguishes which of the above is actually worth building first.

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

See `eval/embedding_search_results.md` for retrieval-only results against every
golden-set question (`uv run python eval/run_embedding_eval.py` to regenerate). For the
full retrieval + generation + RAG-Triad judging report, see `../phase 2/README.md` —
that part of the pipeline now lives there.
