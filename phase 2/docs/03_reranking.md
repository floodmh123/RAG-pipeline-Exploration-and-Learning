# Cross-encoder reranking: the best k=5 result of any configuration tested (at the time)

`RerankedIndex` wraps a first-pass retriever, pulls its own `candidate_k=20`, and
rescales with a real cross-encoder. Tested over all three existing first-pass methods,
at k=5:

| Configuration | Hits |
|---|---|
| Embedding-only (no rerank) | 38/57 |
| BM25-only (no rerank) | 44/57 |
| RRF (no rerank) | 43/57 |
| Reranked, embedding first-pass | 43/57 |
| Reranked, BM25 first-pass | 44/57 |
| **Reranked, RRF first-pass** | **46/57** |

Pairwise unoverlapped (first-pass vs its own reranked version, at k=5): Embedding vs
Reranked-Embedding **12.3%**, BM25 vs Reranked-BM25 **10.5%**, RRF vs Reranked-RRF
**12.3%**. Reranked-RRF's edge over RRF alone (**+5.3%**, 46 vs 43) is a small net gain
carved out of that larger 12.3% of genuinely disagreeing questions — reranking changes
quite a few individual answers in both directions, not just the ones that net out to an
improvement (see the CEO-question trace below for one specific case it fixed).

Reranking over RRF's output was the best k=5 result found at this point in the project
(later surpassed — see [`08_hyde_fusion.md`](08_hyde_fusion.md)).

**A complete illustrative arc, traced through one question** (`[10]`, "Who is Ensign's
CEO?") **that demonstrates exactly why reranking over a fused candidate pool works
better than any single piece alone:**

1. **BM25 alone** ranked the correct chunk **#1 of 20** — "Chief Executive Officer" is
   an exact, high-value literal term overlap, precisely what BM25 is built to catch.
   Hit at k=5.
2. **RRF (fusing BM25 + embedding)** then *broke* this exact case — embedding never
   surfaced the chunk in its own top-20 at all, so RRF's fused score for it was lower
   than two other, mediocre-but-both-methods-touched chunks that happened to accumulate
   more combined rank-based score (the mechanism diagnosed in [`02_rrf.md`](02_rrf.md)). Miss at k=5.
3. **Reranking over RRF's candidate pool** fixed it again — the correct chunk was still
   sitting somewhere in RRF's wider candidate set (just not its fused top-5), and the
   cross-encoder, reading the actual query and chunk content together rather than
   combining opaque rank numbers, correctly re-promoted it back to the top. Hit at k=5.

The lesson: RRF's rank-based fusion can discard a strong, correct signal in favor of
weak cross-method agreement (as documented in [`02_rrf.md`](02_rrf.md)) — but that discarded chunk
isn't lost, only buried. A reranker that reads actual content instead of blending rank
numbers can recover exactly this kind of loss, which is precisely why "wide recall
pool + a precise reranking step" is the standard two-stage retrieval pattern in
practice, rather than relying on fusion heuristics alone.

See `../eval/rerank_embedding_results.md`, `../eval/rerank_bm25_results.md`, and
`../eval/rerank_rrf_results.md` for the complete per-question reports.

## Reranking k-sweep: the benefit is concentrated at narrow k, and vanishes exactly where it should

Ran all 3 base methods × k=10/15/20 (9 trials), completing the sweep against the k=5
numbers above:

| k | Embedding | Emb. reranked | BM25 | BM25 reranked | RRF | RRF reranked |
|---|---|---|---|---|---|---|
| 5  | 38/57 | **43/57** | 44/57 | 44/57 | 43/57 | **46/57** |
| 10 | 44/57 | 44/57 | 47/57 | **49/57** | 49/57 | 47/57 |
| 15 | 47/57 | 46/57 | 48/57 | 49/57 | 51/57 | 50/57 |
| 20 | 50/57 | 50/57 | 50/57 | 50/57 | 51/57 | 51/57 |

Pairwise unoverlapped, each first-pass method against its own reranked version
(symmetric difference / 57):

| k | Emb vs Emb-reranked | BM25 vs BM25-reranked | RRF vs RRF-reranked |
|---|---|---|---|
| 5  | 12.3% | 10.5% | 12.3% |
| 10 | 7.0% | 3.5% | 7.0% |
| 15 | 5.3% | 1.8% | 1.8% |
| 20 | 0.0% | 0.0% | 0.0% |

All three pairs reach **exactly 0.0%** disagreement at k=20 — reranking and its own
first-pass input agree on literally every question at that k, which is the direct,
visible consequence of the mechanical guarantee below (same 20-chunk set, just
reordered, so there's no way for the two to differ on any single question's hit/miss
status). The disagreement is largest at k=5 for embedding and RRF (12.3% each) and
smaller for BM25 (10.5%) — consistent with BM25's own narrow ranking already being more
reliable, leaving the reranker less room to actually change an answer either way.

**A mechanically-guaranteed check this data confirms exactly:** at k=20, `candidate_k`
(also 20) equals the final k, so reranking can only reorder the same 20-chunk set, never
change *which* chunks are in it — and since the hit-rate check only asks "is the right
evidence present," not "what rank is it at," the un-reranked and reranked numbers at
k=20 are **identical in all three cases** (50=50, 50=50, 51=51). This isn't a coincidence
or a null result; it's the implementation behaving exactly as the algorithm requires,
and a useful sanity check that nothing is broken.

**Reranking's real benefit is concentrated at narrow k, and actually reverses at k=10-15
for RRF specifically.** At k=5, reranking helps or ties in every configuration
(embedding **+8.8%**, BM25 **+0.0%**, RRF **+5.3%**, all /57) — this is where it matters
most, since a narrow cutoff is exactly when a bad ordering costs you a hit. But reranking
over RRF's candidates is *worse* than RRF alone at k=10 (**-3.5%**, 47 vs 49) and k=15
(**-1.8%**, 50 vs 51) — the cross-encoder's own imperfect judgment can occasionally
*demote* a chunk RRF's fusion had already ranked correctly, trading one source of
ranking error for a different one. Reranking is not a strict upgrade at every k; it's
specifically valuable when the first-pass ranking within a narrow cutoff is unreliable,
and can add noise when the first-pass ranking (at a wider, more forgiving cutoff) was
already good enough.

**BM25 reranked shows no k=5 benefit (44→44, +0.0%) while embedding and RRF do (+8.8%,
+5.3%)** — consistent with BM25's own narrow top-5 already being quite reliable when an
exact term match exists (less "slack" in a narrow cutoff for reranking to recover),
versus embedding's and RRF's noisier narrow rankings having more room for a
content-aware reranker to fix.
