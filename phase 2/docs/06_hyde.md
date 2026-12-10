# HyDE: the anchoring risk materializes, and it's worse than theorized

`../retrieval/hyde.py` implements HyDE per the original paper (Gao et al. 2022, "Precise
Zero-Shot Dense Retrieval without Relevance Labels") and LangChain's practical
adaptation of it: `generate_hypothetical_answer()` asks an LLM to write a short,
confident, SEC-filing-register passage that answers the question — explicitly *not*
the real answer (it never sees the real document), just a plausible-sounding fabrication
written in the corpus's actual register, since the paper is clear the hypothetical
document is never shown to anyone or trusted, only embedded. `HydeIndex` embeds that
fabricated passage (not the real question) and searches `EmbeddingIndex`'s existing
chunk vectors with it via `search_by_vector()`.

**Result: 37/57 at k=5 — worse than plain embedding-alone (38/57), the worst single-stage
method measured in this entire project.** The theorized risk from Phase 1's README
(anchoring to the LLM's wrong zero-shot prior) didn't help overall — it net regressed
performance relative to the method it was meant to improve.

**A genuinely new finding, specific to HyDE: this result is itself non-deterministic.**
Every other retrieval method in this project (embedding, BM25, RRF, reranking, meta-RRF)
returns the exact same result on every run, given the same input — HyDE is the first
exception, because `generate_hypothetical_answer()` samples fresh text from an LLM on
every call. Two independent runs gave **36/57 and 37/57** — close, but not identical —
and critically, it's not just the aggregate count that shifts: question [40] (a
false-premise question about the closing date) *missed* in one run and *hit* in the
other, purely because the fabricated hypothetical answer happened to be phrased
differently. This matters practically: unlike every other technique here, "HyDE's
score on this golden set" is a distribution, not a fixed number — a single run's figure
should be read as one draw from that distribution, not an exact, reproducible result.

Per-question-type breakdown against embedding-alone, for the run now committed in
`../eval/hyde_results.md` (37/57):

| Type | Total | Embedding hits | HyDE hits |
|---|---|---|---|
| lookup | 25 | 22 | 21 |
| temporal | 7 | 5 | **4** |
| multi_hop | 4 | 3 | **2** |
| comparison | 4 | 3 | **4** |
| false_premise | 10 | 2 | **3** |
| aggregation | 4 | 2 | 2 |
| trap | 2 | 0 | 0 |
| synthesis | 1 | 1 | 1 |

Questions embedding got right that this run of HyDE lost: [5], [15], [32], [55].
Questions this run of HyDE got right that embedding missed: [27], [40], [53]. Net: -1.

**The anchoring mechanism itself, confirmed directly, not just theorized** — the actual
generated hypothetical text for question [31] ("has the transaction closed?") reads:

> *"As of the date of filing this Form 8-K, the transaction involving Cantex has
> successfully closed, resulting in the finalization of the associated agreements..."*

and for [40] (closing-date false premise), a separate generation read:

> *"On October 15, 2023, the closing of the Transaction was successfully completed..."*

Both confidently assert the transaction **has already closed** — the exact wrong,
more-common narrative the risk predicted — directly contradicting the real document
(which states closing is expected in the future and had not occurred). In the runs these
specific passages came from, both searches missed the correct chunk entirely. But as the
non-determinism finding above shows, [40] is *not* a reliable miss — a different sampled
passage on another run recovered it. [31] appears to be the more stubborn case: it stays
a miss (for both embedding and HyDE) across every run checked so far.

**This also speaks to the question posed in [`05_structural_ceiling.md`](05_structural_ceiling.md):** does HyDE's
genuinely different query vector escape the embedding+BM25 ceiling on [31]/[40], where
plain embedding ranked the correct chunk 61st and 23rd respectively? **Inconsistently —
[40] got recovered in one run, [31] did not in any run checked.** Having a structurally
different query *mechanism* than RRF/rerank/meta is necessary but not sufficient to
escape the ceiling; the mechanism also has to reliably produce something useful, and here
it only does so unreliably, question-by-question, rather than as a dependable fix.

See `../eval/hyde_results.md` for the complete per-question report (reflecting whichever
run is currently committed — rerun `main.py --hyde` yourself to see this non-determinism
firsthand; don't expect to reproduce these exact numbers).

## HyDE's own k-sweep

| k | Embedding | HyDE |
|---|---|---|
| 5  | 38/57 | 37/57 |
| 10 | 44/57 | **45/57** |
| 15 | 47/57 | 45/57 |
| 20 | 50/57 | 49/57 |

HyDE trails embedding-alone at k=5, k=15, and k=20, but *beats* it at k=10 (45 vs 44) —
a non-monotonic pattern, unlike every other technique's k-sweep in this project (RRF,
reranking, and the fusion variants all show a clean, consistent trend across k). Given
HyDE's confirmed non-determinism, this specific pattern shouldn't be over-interpreted as
"HyDE has a sweet spot at k=10" — each of these four numbers is one draw from its own
distribution, sampled once, not an average over repeated runs. The honest takeaway is
narrower: widening k does not reliably fix HyDE's regression the way it reliably fixed
RRF's ([`02_rrf.md`](02_rrf.md)) — consistent with the mechanism being about wrong semantic
*direction* (the anchoring risk), not insufficient candidate-pool width, so there was
never a strong reason to expect wider k to help here the way it helped RRF.

See `../eval/hyde_results_k10.md`, `_k15.md`, `_k20.md` for the complete per-question
reports at each k.

## Quantifying the non-determinism: 5 runs at k=5

The single-run numbers above (and everywhere else HyDE appears in this project) are
each one draw from a distribution, not a verified-stable result. Ran plain HyDE at k=5
five independent times total (the original committed run plus 4 more):

| Run | Hits |
|---|---|
| 1 (committed) | 37/57 |
| 2 | 36/57 |
| 3 | 36/57 |
| 4 | 36/57 |
| 5 | 33/57 |

**Mean 35.6/57, range 33-37 (a spread of 4 questions, ~7% of the set)** — wider than the
36-37 spread the first two runs alone suggested. Every one of these 5 runs is below
embedding-alone's deterministic 38/57, so "HyDE regresses relative to embedding" holds
up as a robust finding across the full sample, not an artifact of one unlucky run - but
the exact margin of that regression varies meaningfully (anywhere from -1 to -5 relative
to embedding's 38), which matters if anyone were deciding whether to ship this
configuration based on a single measured number.
