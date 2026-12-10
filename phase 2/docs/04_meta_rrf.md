# Meta-RRF: fusing the plain-RRF ranking with the reranked-RRF ranking

One more configuration worth testing directly: instead of choosing *either* RRF's own
fusion *or* reranking on top of it, RRF-fuse the two resulting rankings together —
`RRFIndex([RRFIndex([embedding, bm25]), RerankedIndex(RRFIndex([embedding, bm25]))])`,
via `main.py --meta`. This asks whether trusting both "raw fusion" and "fusion +
cross-encoder" as two independent signals, then fusing *those*, beats picking one:

| k | Embedding | BM25 | RRF | Reranked-RRF | **Meta-RRF** |
|---|---|---|---|---|---|
| 5  | 38/57 | 44/57 | 43/57 | 46/57 | **47/57** |
| 10 | 44/57 | 47/57 | **49/57** | 47/57 | 48/57 |
| 15 | 47/57 | 48/57 | **51/57** | 50/57 | 50/57 |
| 20 | 50/57 | 50/57 | **51/57** | 51/57 | 51/57 |

Pairwise unoverlapped, Meta-RRF against each of its two direct inputs (symmetric
difference / 57):

| k | Meta vs RRF | Meta vs Reranked-RRF |
|---|---|---|
| 5  | 10.5% | 1.8% |
| 10 | 5.3% | 1.8% |
| 15 | 1.8% | 3.5% |
| 20 | 0.0% | 0.0% |

Meta disagrees with plain RRF considerably more than it disagrees with Reranked-RRF at
k=5 (10.5% vs 1.8%) — meta-RRF's own answers track the reranked ranking far more closely
than the un-reranked one, even though it's built by fusing both as equal inputs.

**47/57 at k=5 was a new overall best at this point in the project** (later surpassed —
see [`08_hyde_fusion.md`](08_hyde_fusion.md)) — beating reranked-RRF's 46/57 by **+1.8%** (1/57). But at every
wider k, meta-RRF does **not** exceed plain RRF's own ceiling: **-1.8%** at k=10 (48 vs
49), **-1.8%** at k=15 (50 vs 51), and exactly tied (**+0.0%**) at k=20 (51 vs 51) — the
same narrow-k-only pattern reranking alone showed ([`03_reranking.md`](03_reranking.md)), now one level
further composed.

**The k=20 tie is mechanically guaranteed, not a coincidence, for a reason specific to
this configuration:** at k=20, `RerankedIndex`'s own `candidate_k=20` means
`reranked.search(query, k=20)` reorders *exactly* the same 20-chunk set
`rrf_base.search(query, k=20)` already returned — verified directly: both report
51/57 at k=20, identically. Since "reranked" and "rrf_base" are then two different
*orderings of the identical set* at k=20, RRF-fusing them can only ever reproduce that
same 20-chunk set (fusing two permutations of one set can't introduce or remove a
member) — so meta-RRF's k=20 result is forced to equal plain RRF's, by construction,
the same way reranking-alone's k=20 result was forced to match its own first-pass input.

See `../eval/meta_rrf_results.md` (and the `_k10`/`_k15`/`_k20` variants) for the complete
per-question reports.
