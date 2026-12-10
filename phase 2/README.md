# Phase 2 — Sparse Retrieval, Generation, and LLM-as-Judge (Work in Progress)

**This phase is not finished.** BM25/hybrid retrieval is built and verified; HyDE and
cross-encoder reranking (the other two candidate directions identified at the end of
Phase 1) are not yet started. This README will be updated as those are added.

## Structure: what's shared from Phase 1, what's new here

Phase 2 does not duplicate Phase 1's infrastructure. It imports three things directly
from `../phase 1/`:

- `ingestion/chunking.py` — PDF → chunks (unchanged from Phase 1).
- `eval/golden_set.py` — the golden question set. Note: this file was expanded during
  Phase 2's work from 10 to 57 questions across 8 question types (comparison,
  aggregation, multi_hop, temporal, false_premise added to the original lookup/
  synthesis/trap) — it lives in Phase 1's folder because Phase 1's own eval scripts
  also depend on it, but the expansion itself was motivated by Phase 2 needing a
  richer, more diverse test set than embedding-only retrieval's original 10 questions.
- `eval/report.py` — the reusable `generate_report()` function, which works with any
  retrieval object exposing `.search(query, k)`. Both `EmbeddingIndex` (Phase 1) and
  `BM25Index` (Phase 2) implement that same interface, so this function needed zero
  changes to work with Phase 2's new retrieval method.

Everything else here is new:

1. **BM25 retrieval** (`retrieval/bm25_search.py`) — `BM25Index`, a sparse/keyword
   retrieval index built on `rank_bm25`, with its own tokenizer (`_tokenize()`) tuned
   for this document's financial text (preserves internal digits and decimal points —
   `isalnum()`, not `isalpha()`, decides what counts as punctuation to strip from token
   edges, since this document is full of numeric tokens like "$600" and "78.7%" that a
   naive tokenizer would mangle).
2. **Generation** (`generation/generate.py`) — given a question and retrieved chunks,
   produces a final answer using only that context, with citations, and an explicit
   instruction to decline rather than guess when the context is insufficient.
3. **LLM-as-Judge** (`eval/judge.py`, `eval/full_report.py`) — the RAG Triad (Context
   Relevance, Groundedness, Answer Relevance), carried over from Phase 1 where it was
   first built and verified, now re-run against the expanded 57-question set.

## Findings so far: BM25 vs. embedding-only, on the expanded 57-question set

| Method | Hits (source evidence in top-5) |
|---|---|
| Embedding-only (Phase 1 baseline) | 38 / 57 |
| BM25-only | 44 / 57 |

BM25 outperforms embedding-only retrieval on this larger, more diverse question set,
consistent with the smaller-scale result from Phase 1's original 10-question set (where
BM25 fixed 2 of 3 known misses with zero regressions on previously-correct questions).

**A new blind spot the expanded golden set surfaced that the original 10 questions never
could — false-premise questions specifically break embedding search, and BM25 largely
fixes it.** Of the 10 false-premise questions (each phrases the query around a
*deliberately wrong* fact — e.g. asking about Ensign's "CFO" when the document names a
CEO, or facilities "in Florida" when they're in Texas), **embedding-only missed 8 of
10**, while **BM25 missed only 4 of 10**:

- **Why embedding does so badly here:** a false-premise question's own wording is
  anchored to the *wrong* concept. Embedding a query like "which stock exchange does
  Cantex trade on" lands in the semantic neighborhood of "Cantex as a public company" —
  but the document never discusses that, because Cantex is privately owned. There's no
  topically-similar neighborhood for the retriever to land in near the *correct*,
  contradicting fact, because the query's own framing is built around a concept the
  document doesn't contain.
- **Why BM25 does better:** even though the query's central premise is wrong, it still
  shares plenty of correct, literal terms with the document (e.g. "Cantex," "facilities,"
  "acquired" in the Florida example) - and those shared terms are often enough to
  retrieve the chunk containing the correct, contradicting fact, which a purely semantic
  similarity search is less likely to surface when the query's overall "gist" is wrong.

Neither method fixed the 2 **aggregation** misses (counting named speakers, counting
exhibits) — expected, since aggregation requires every scattered instance of something
to appear in the retrieved set simultaneously, a structural limit of single-pass top-k
retrieval that neither a better similarity metric nor better keyword matching solves on
its own.

See `eval/bm25_search_results.md` and `../phase 1/eval/embedding_search_results.md` for
the full per-question breakdown with complete chunk text.

## Full-pipeline results: BM25 vs. embedding-only

Both methods run through the complete pipeline (retrieval → generation → all 3 judges)
on the same 57 questions:

| Metric | Embedding-only | BM25 |
|---|---|---|
| Context Relevance | 1.86 / 3 | **2.09 / 3** |
| Groundedness | 2.91 / 3 | **3.00 / 3** |
| Answer Relevance | 3.00 / 3 | 3.00 / 3 |

BM25 improves all three dimensions, not just the retrieval hit-rate. The Groundedness
jump from 2.91 to a perfect 3.00 is the more interesting result of the two: better
retrieval doesn't just mean the right fact is more likely present — it also means
generation has less low-quality, topically-adjacent-but-irrelevant context to get pulled
into an unsupported claim by. A retrieval improvement produced a generation-honesty
improvement, even though generation's prompt itself never changed.

See `eval/full_pipeline_results_bm25.md` and `eval/full_pipeline_results_embedding.md`
for the complete per-question reports.

## Still to come

- HyDE (Hypothetical Document Embeddings) — building the query-encoding wrapper around
  `EmbeddingIndex` discussed at the end of Phase 1, and testing empirically whether its
  theorized risk (anchoring trap questions to the LLM's wrong zero-shot prior) actually
  materializes on this document.
- Cross-encoder reranking — a second-stage reranker over a widened first-pass candidate
  pool, and the diagnostic question from Phase 1's README: for each remaining miss, is
  the correct chunk present-but-low-ranked (rerank could fix it), or absent from the
  candidate pool entirely (rerank cannot)?
- A final comparison write-up once all three directions have been built and measured
  against the same 57-question set.

## Running it

### Reproducing the BM25-only result (44/57) from scratch

This is fully reproducible with **zero real OpenAI API calls** — the chunked document
(`phase 1/data/processed/ensg_chunks.json`) is committed to the repo, so `chunk_pdf()`
hits that cache instead of re-segmenting the PDF with an LLM, and `BM25Index` itself is
pure local keyword scoring (`rank_bm25`), with no embedding or generation calls anywhere
in the path. A placeholder key is enough — it's only required because `chunking.py`
imports the `openai` SDK at module load time, which needs *some* string present to
construct its client, even though that client is never actually called for this path.

```bash
git clone https://github.com/floodmh123/RAG-pipline-Exploration-and-Learning.git
cd "RAG-pipline-Exploration-and-Learning/phase 2"

# install uv if you don't have it: https://docs.astral.sh/uv/getting-started/installation/
uv sync

echo "OPENAI_API_KEY=sk-placeholder" > .env   # no real key needed for this command

uv run python eval/run_bm25_eval.py
```

Expected output: `Saved to .../phase 2/eval/bm25_search_results.md. 44/57 hits.` — and
that file's content should be identical to the one already committed in this repo.

### Running the rest of Phase 2 (costs real API calls)

```bash
# with a real OPENAI_API_KEY in .env this time:
uv run python eval/run_full_eval.py   # BM25 + generation + RAG-Triad judging, 4 LLM calls/question (228 total)
```

For the embedding-only baseline's own commands, see `../phase 1/README.md`.
