# Fusing HyDE with other methods

## Does maximum disagreement translate into maximum gain?

HyDE's pairwise unoverlap against every other method, at k=5 (symmetric difference / 57):

| Pair | Unoverlapped |
|---|---|
| HyDE vs Embedding | **12.3%** — lowest of any pair measured |
| HyDE vs RRF | 24.6% |
| HyDE vs RRF-rerank | 26.3% |
| HyDE vs Reranked-RRF | 26.3% |
| HyDE vs Meta-RRF | 28.1% |
| HyDE vs BM25 | **36.8%** — highest of any pair measured |

HyDE disagrees least with plain Embedding (12.3%) — unsurprising, since `HydeIndex` searches
the *exact same* chunk vectors `EmbeddingIndex` does via `search_by_vector()`, just with a
different query vector; the underlying dense-retrieval mechanics stay close to its own
"parent" method despite the conceptual change. HyDE disagrees *most* with BM25 (36.8%,
higher than plain Embedding-vs-BM25's 28.1%, see [`02_rrf.md`](02_rrf.md)) — the two most different
approaches in this project compounding on top of an already-large embedding/BM25 gap.

**`main.py --rrf-hyde` tests whether that maximum disagreement translates into a maximum
RRF gain** by fusing `HydeIndex` with `BM25Index`:

| k | RRF(HyDE, BM25) |
|---|---|
| 5  | 43/57 |
| 10 | 50/57 |
| 15 | 52/57 |
| 20 | 52/57 |

**Answer: no, not especially** — at k=5 this ties plain RRF(Embedding, BM25)'s 43/57,
not an improvement. High disagreement between two methods isn't automatically useful
material for RRF — some of HyDE's divergence from BM25 is simply HyDE being *confidently
wrong* (the anchoring risk, [`06_hyde.md`](06_hyde.md)), which RRF cannot distinguish from genuine
complementary insight. Disagreement is necessary for fusion to have anything to combine,
but it isn't sufficient; the disagreement also has to be the useful kind.

## RRF(Embedding, BM25-HyDE): a different pairing, and a better one

A natural sibling experiment to `--rrf-hyde`: instead of fusing HyDE (dense) with plain
BM25, fuse plain Embedding with `BM25HydeIndex` (the same hypothetical-answer idea
applied to sparse retrieval — `generate_hypothetical_answer()`'s text fed into
`BM25Index.search()` instead of embedded). At k=5:

| Configuration | Hits |
|---|---|
| RRF(HyDE, BM25) | 43/57 |
| **RRF(Embedding, BM25-HyDE)** | **48/57** |

**48/57 beats every other k=5 configuration in this project**, including the 4-way
fusion below (46/57) and meta-RRF (47/57) — the best k=5 result found. Pairing each
method's *own* retrieval paradigm with the *other* method's hypothetical-answer variant
(dense Embedding + sparse BM25-HyDE) outperforms pairing two things that both lean on
the same fabricated-answer mechanism (HyDE dense + plain BM25). Worth a deeper look in
a future phase — this result is noted here rather than fully investigated, since it was
found late and a full k-sweep + mechanism trace hasn't been run for it yet.

## RRF(Embedding, BM25, HyDE, BM25-HyDE): saturating the structural ceiling at k=20

A broader extension: rather than choosing one pairing, fuse **four** lists at once via
`main.py --rrf-all-four` — plain `EmbeddingIndex`, plain `BM25Index`, `HydeIndex`
(hypothetical answer embedded densely), and `BM25HydeIndex` (a *separately* generated
hypothetical passage, fed into BM25 instead of embedded).

| k | RRF(HyDE, BM25) | **RRF(all four)** |
|---|---|---|
| 5  | 43/57 | 46/57 |
| 10 | 50/57 | 51/57 |
| 15 | 52/57 | 52/57 |
| 20 | 52/57 | **54/57** |

**54/57 at k=20 was the best result found in this project at the time** — beating
every previous k=20 result (plain RRF, Reranked-RRF, Meta-RRF, and `--rrf-rerank` were all
tied at 51/57). This number is worth being precise about, not just celebrating: it is
**exactly** the theoretical ceiling identified in [`05_structural_ceiling.md`](05_structural_ceiling.md) —
embedding-alone and BM25-alone together cover 54 of 57 questions, with [31] and [47]
permanently outside both methods' reach (one ranks too far down the full corpus to recover
at any practical `candidate_k`; the other's evidence doesn't exist intact in any single
chunk under the current chunking). Checking exactly which 3 questions this configuration
still misses at k=20 confirms it hit that ceiling precisely: **[31], [40], and [47]** — the
same hard core, no more, no less. Adding a weak individual method (HyDE, ~37/57 alone) and
its BM25 counterpart into the fusion didn't invent a way past the ceiling on this run, but
it did fully saturate everything *within* that ceiling — a meaningfully different, stronger
claim than any single pairwise fusion had achieved on its own. [40] remains a miss in this
specific run, consistent with HyDE's documented non-determinism — it's the one member of
the hard core that has been recovered before, on a different sampled hypothetical answer.

**Is "exactly 54/57" a stable result, or one lucky run?** Re-ran this exact configuration
(k=20) two more times independently:

| Run | Hits | Questions lost vs. the 54-hit runs |
|---|---|---|
| Original | 54/57 | — |
| Rerun 1 | 54/57 | — |
| Rerun 2 | 52/57 | [46], [54] |

**2 of 3 independent runs hit the ceiling exactly; one undershot by 2.** The two
questions that dropped out in the weaker run were [46] (an aggregation question — "how
many named individuals are quoted, and who are they?") and [54] (a multi-hop question —
"is Ensign entering a brand-new market, or deepening an existing presence?"). Neither
question is in the permanent hard core ([31]/[40]/[47]) — both are recoverable in
principle, and were recovered in 2 of the 3 runs — but their recovery depends on this
run's two HyDE-generated hypothetical answers (`HydeIndex` and `BM25HydeIndex` each
generate independently) landing favorably for these specific questions. **The honest
version of the earlier headline claim: saturating the structural ceiling is the typical,
most-likely outcome of this configuration, not a guaranteed one** — consistent with
every other HyDE-involving number in this project, and the same caveat
[`06_hyde.md`](06_hyde.md) already applies to HyDE used alone.

See `../eval/rrf_hyde_results.md`, `../eval/rrf_emb_bm25hyde_results.md`, and
`../eval/rrf_all_four_results.md` (plus their `_k10`/`_k15`/`_k20` variants where
available) for the complete per-question reports.
