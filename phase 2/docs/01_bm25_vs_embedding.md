# BM25 vs. Embedding-only, on the expanded 57-question set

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

See `../eval/bm25_search_results.md` and `../../phase 1/eval/embedding_search_results.md`
for the full per-question breakdown with complete chunk text.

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

See `../eval/full_pipeline_results_bm25.md` and
`../eval/full_pipeline_results_embedding.md` for the complete per-question reports.
