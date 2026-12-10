# The structural ceiling: RRF, reranking, and meta-RRF can never escape embedding+BM25's own candidate pools

Every technique in [`02_rrf.md`](02_rrf.md), [`03_reranking.md`](03_reranking.md), and [`04_meta_rrf.md`](04_meta_rrf.md) shares one
property worth naming explicitly: **all of them only reorder or recombine chunks that
embedding-alone or BM25-alone already put somewhere in their own candidate pool.** None
of them generates a genuinely new way of querying the corpus. If a question's correct
chunk never appears in embedding's or BM25's own ranked list at all (at any
candidate_k), no amount of fusion or reranking downstream can recover it — they're
mathematically bounded by the union of what those two first-pass methods find.

This isn't hypothetical — we already measured the exact ceiling. At k=20, embedding-alone
and BM25-alone together cover 54 of 57 questions; **3 questions ([31], [40], [47]) are
outside *both* methods' own top-20, for three genuinely different reasons** (traced by
checking each correct chunk's true rank across the *entire* 122-chunk corpus, not just
the top-20):

| # | Question | Embedding rank | BM25 rank | Root cause |
|---|---|---|---|---|
| 31 | Has the transaction closed as of filing date? | 61st / 122 | 65th / 122 | Genuine ranking failure — correct chunk exists intact, but both methods rank it far down. A wider `candidate_k` (65+) would technically work, but that's no longer "narrow efficient retrieval," it's "return most of the corpus." |
| 40 | The filing states it's already closed — when? | 23rd / 122 | 31st / 122 | Milder ranking failure, actually recoverable — just outside our tested `candidate_k=20`. A moderately wider pool (candidate_k≈30-35) would likely fix this one specifically. |
| 47 | How many exhibits are listed in Item 9.01? | not found at any rank | not found at any rank | **Not a ranking problem at all.** The pinned golden-set quote (a combined "99.1 ... 99.2 ... 104 ..." exhibit list) doesn't exist intact in *any single chunk* under the current chunking — this run's non-deterministic LLM segmentation split the exhibit table into two separate chunks ("Exhibit 99.1" and "Exhibit 99.2"). No retrieval or reranking technique can find evidence that isn't contained in one chunk to begin with; this is the exact chunking-fragmentation risk documented in Phase 1's README resurfacing concretely, in a different specific spot than the golden set was built against. |

**Why this matters for HyDE specifically:** HyDE ([`06_hyde.md`](06_hyde.md)) is structurally different
from everything above in exactly this respect. `HydeIndex` doesn't fuse or reorder
embedding's or BM25's existing candidates — it generates an entirely different QUERY
VECTOR (the hypothetical answer's embedding, not the real question's) and searches the
*same* chunk vectors with it. That means HyDE's own candidate pool can genuinely differ
from plain embedding's — giving it an actual chance (not a guarantee - the anchoring risk
cuts the other way too) to surface a chunk plain embedding never ranked highly at all,
something no amount of RRF or reranking built from the existing pools could ever do by
construction. Whether it actually does so on questions 31/40 is a concrete, testable
question addressed in [`06_hyde.md`](06_hyde.md), not something to assume either way.

(Later, [`08_hyde_fusion.md`](08_hyde_fusion.md) shows a 4-way fusion that includes HyDE actually reaching
**exactly 54/57 at k=20** — saturating this ceiling completely, with the same [31],
[40], [47] as its only remaining misses.)
