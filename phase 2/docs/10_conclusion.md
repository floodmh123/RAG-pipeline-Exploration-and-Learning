# Phase 2 conclusion: what actually worked, and the lessons that generalize

This pulls together every experiment in [`docs/01`](01_bm25_vs_embedding.md) through
[`docs/09`](09_full_pipeline_reranking_meta.md) into one narrative. Read the individual
files for the full mechanism traces and tables; this is the "so what."

## The results, ranked

At k=5 (the narrowest, cheapest context to hand a generator):

| Rank | Configuration | Hits |
|---|---|---|
| 1 | RRF(Embedding, BM25-HyDE) | **48/57** |
| 2 | Meta-RRF | 47/57 |
| 3 | RRF(all four: Embedding, BM25, HyDE, BM25-HyDE) | 46/57 |
| 3 | Reranked-RRF | 46/57 |
| 5 | BM25-only | 44/57 |
| 5 | RRF(Rerank-Emb, Rerank-BM25) | 44/57 |
| 7 | RRF(HyDE, BM25) | 43/57 |
| 7 | RRF (plain, Embedding+BM25) | 43/57 |
| 9 | Embedding-only | 38/57 |
| 10 | HyDE-only | 37/57 |

At k=20 (the widest tested context): the 4-way fusion reaches **54/57 in 2 of 3
independent runs — the exact theoretical ceiling** of what embedding+BM25's own
candidate pools can support ([`docs/05`](05_structural_ceiling.md)); the third run
undershot to 52/57, since the fusion includes HyDE's non-determinism (see
[`docs/08`](08_hyde_fusion.md)). Every other (deterministic) technique tops out at
51/57.

## Five lessons that generalize beyond this specific document

**1. Simple beats clever by default — measure before assuming sophistication helps.**
Plain BM25 alone (44/57) beat naive RRF hybrid fusion (43/57) at k=5. The "obviously
better" hybrid approach was worse until a specific structural condition was corrected
(see lesson 2). Every technique in this project was built and measured *before* being
assumed to help — several (RRF at k=5, rerank-then-fuse, HyDE alone) genuinely didn't,
on first measurement.

**2. The dominant lever was candidate-pool width relative to the final cutoff, not
algorithmic cleverness.** Nearly every "surprising regression" in this phase traces back
to one structural cause: RRF's k=5 loss ([`docs/02`](02_rrf.md)), reranking's k=10-15
regression for RRF specifically ([`docs/03`](03_reranking.md)), and rerank-then-fuse's
weak k=5 result ([`docs/07`](07_composition_order.md)) are all instances of the same
underlying fact — a technique that reorders or fuses a wide candidate pool (`candidate_k
=20` throughout this project) performs very differently depending on how much narrower
the final `k` is than that pool. Understanding *this one mechanic*
([`docs/` intro in the main README](../README.md#how-k-and-candidate_k-actually-interact))
explained more of this project's results than any individual algorithm's own merits did.

**3. There is a hard, measurable ceiling on what pure recombination can achieve, and
only a genuinely different query mechanism can exceed it.** RRF, reranking, and meta-RRF
all only reorder or recombine chunks embedding-alone or BM25-alone already found
somewhere in their own candidate pool — none of them can retrieve a chunk neither
first-pass method surfaces at all. That ceiling was measured precisely at 54/57
([`docs/05`](05_structural_ceiling.md)). HyDE was the one technique built specifically
because it generates a genuinely different query representation (a fabricated answer's
embedding, not the question's) rather than reordering existing candidates.

**4. A structurally different mechanism is necessary but not sufficient — its own
output quality still has to be good.** HyDE had the right *structural* property to
escape the ceiling, but on its own it regressed performance (37/57, worst single
method) — the anchoring risk ([`docs/06`](06_hyde.md)) meant its fabricated passages were
often actively counterproductive, not just unhelpful. Only in combination, diluted
alongside three more reliable signals (the 4-way fusion), did HyDE's occasional correct
contributions outweigh its frequent wrong ones, fully saturating the ceiling
([`docs/08`](08_hyde_fusion.md)). A separate pairing — Embedding with BM25-HyDE instead
of HyDE with BM25 — did even better (48/57), for reasons not yet fully understood.

**5. Disagreement between methods is necessary raw material for fusion, but not
sufficient — and retrieval quality doesn't automatically track generation quality.**
HyDE and BM25 disagreed the most of any pair measured (36.8%) yet fusing them barely
matched plain RRF, because much of that disagreement was HyDE being *confidently wrong*,
which RRF cannot distinguish from genuine complementary insight
([`docs/08`](08_hyde_fusion.md)). And Meta-RRF's stronger retrieval (Context Relevance
2.14/3, ahead of BM25's 2.09) didn't produce better-grounded generated answers
(Groundedness 2.91/3, behind BM25's perfect 3.00) — a reminder that the full pipeline
needs to be measured end to end, not inferred from a retrieval-only benchmark
([`docs/09`](09_full_pipeline_reranking_meta.md)).

## What this phase would recommend, practically

- **For the cheapest, narrowest context (k=5):** RRF(Embedding, BM25-HyDE) — the best
  result found, though under-investigated; worth a deeper trace before trusting it in
  production.
- **For the widest, most complete recall (k=20):** the 4-way fusion — it reaches the
  maximum achievable from this document's chunking in most (2 of 3 measured) runs, at
  the cost of 2 extra LLM calls per query (both hypothetical-answer generations) and
  accepting that part of its result is non-deterministic, occasionally undershooting by
  a couple of questions.
- **If only one technique, keep it simple:** BM25 alone remains a strong, deterministic,
  zero-API-cost baseline that beats embedding-only outright and is never far behind the
  more elaborate fusions.
- **Don't reach for RRF or reranking reflexively** without checking the candidate-pool
  vs. final-k ratio first — on this corpus, the "obviously better" hybrid approach was
  worse than the simple baseline until that specific condition held.
