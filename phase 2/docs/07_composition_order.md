# Composition order matters: rerank-then-fuse vs. fuse-then-rerank

One more composition worth isolating directly: instead of fusing embedding and BM25
first and reranking the fused result (Reranked-RRF, [`03_reranking.md`](03_reranking.md)), or fusing RRF
with Reranked-RRF (Meta-RRF, [`04_meta_rrf.md`](04_meta_rrf.md)), what if each method is reranked
*separately* first, and only *then* fused? `main.py --rrf-rerank` builds exactly this:
`RRF([RerankedIndex(EmbeddingIndex), RerankedIndex(BM25Index)])`.

| k | Embedding | BM25 | RRF | Reranked-RRF | Meta-RRF | **RRF(Rerank-Emb, Rerank-BM25)** |
|---|---|---|---|---|---|---|
| 5  | 38 | 44 | 43 | 46 | **47** | 44 |
| 10 | 44 | 47 | 49 | 47 | 48 | **49** |
| 15 | 47 | 48 | **51** | 50 | 50 | **51** |
| 20 | 50 | 50 | **51** | 51 | 51 | **51** |

**Rerank-then-fuse is clearly worse than fuse-then-rerank at k=5** (44 vs. Reranked-RRF's
46 and Meta-RRF's 47 — barely matching plain BM25 alone), but the two approaches converge
to the same ceiling by k=15/20. The order genuinely matters, and not just as noise.

**Why, mechanically:** reranking can only ever promote a chunk that's already present in
whatever candidate pool it's given — it never expands that pool itself. In
**fuse-then-rerank** (Reranked-RRF), the reranker sees RRF's *already-fused* pool — up to
40 unique chunks, drawn from the union of both methods' own top-20s — so it can promote a
chunk that embedding ranked low but BM25 ranked highly (or vice versa), because that
chunk is already sitting in the combined pool it's reranking. In **rerank-then-fuse**
(this document's configuration), each reranking pass only ever sees ONE method's own
top-20 in isolation — reranking BM25's candidates can't recover a chunk that BM25 alone
never found at all, even if embedding ranked it well, because that information doesn't
reach the BM25-side reranking pass until *after* reranking is already done. Fusing after
reranking loses the cross-method pool-widening benefit that fusing *before* reranking
provides for free.

See `../eval/rrf_rerank_results.md` (and `_k10`/`_k15`/`_k20`) for the complete reports.
