# RRF (hybrid BM25 + embedding) — a counterintuitive regression

`../retrieval/rrf.py` fuses BM25's and embedding's rankings via Reciprocal Rank Fusion
(RRF): each chunk's score is the sum, across every method's ranked list it appears in,
of `1 / (rrf_k + rank)` — using each method's *rank position*, not its raw score, since
BM25 scores and cosine similarities aren't on comparable scales. `RRFIndex` wraps both
underlying indices, requests a wider `candidate_k=20` from each (not just the final
k=5), fuses, then returns the top-k. `main.py` provides `--embedding`/`--bm25`/`--rrf`
as one unified CLI for all three modes.

Result: **43/57 — worse than BM25 alone (44/57)**, not the "best of both worlds" hybrid
search is often assumed to be. Diagnosed exactly why on the clearest case, the
CEO-name question BM25 was specifically built to fix:

- BM25 ranked the correct chunk **#1 of 20** — its strongest possible signal
  (RRF contribution: `1/(60+1) ≈ 0.0164`).
- Embedding didn't surface that chunk anywhere in its own top-20 at all (contribution: `0`).
- Several *other* chunks that happened to appear somewhere in **both** methods' top-20
  lists (even at mediocre individual ranks in each) accumulated **combined** scores
  that outweighed BM25's single, maximally-confident vote — so a chunk neither method
  was truly confident about outranked the chunk one method was completely sure of.

**Why this happens, structurally:** RRF rewards cross-method *agreement*, which is a
reasonable prior when each method's candidate pool is a small slice of a huge corpus
(the pool each method returns from large-scale search), making "both methods happened to
surface this" genuinely informative. But this document has only ~122 chunks total, and
`candidate_k=20` already covers roughly a sixth of the entire corpus — at that scale,
"appearing in both top-20 lists" is close to coincidental, not a meaningful signal, so
RRF ends up discounting a method's single strongest, correct vote in favor of two
mediocre-but-overlapping ones. This is a real, measured limitation of RRF specifically
at small-corpus scale, not a bug in the fusion math itself — it's the wrong tool's
assumptions for this corpus size, and worth remembering rather than assuming "hybrid
search" is a strict upgrade by default.

RRF *did* fix 3 of BM25's 13 misses (a Delaware-incorporation lookup, a temporal
question, and one false-premise question) while introducing 4 new regressions on
questions BM25 alone got right — net negative on this corpus. See
`../eval/rrf_search_results.md` for the full breakdown.

## Does RRF's regression hold at wider k? No — it reverses

The k=5 result above raised an obvious follow-up: was RRF's loss specific to a narrow
final k, given `candidate_k=20` is 4x wider than that? Ran all three modes
(`main.py --embedding/--bm25/--rrf --k N`) at k=10, 15, and 20 to check — 9 additional
trials:

| k | Embedding | BM25 | RRF |
|---|---|---|---|
| 5  | 38/57 | 44/57 | 43/57 |
| 10 | 44/57 | 47/57 | **49/57** |
| 15 | 47/57 | 48/57 | **51/57** |
| 20 | 50/57 | 50/57 | **51/57** |

**Unoverlapped**, here, is computed *pairwise* between exactly two methods A and B: the
number of questions A gets right that B doesn't, plus the number B gets right that A
doesn't, as a percentage of 57 (symmetric difference / 57) — no third method is
considered at all:

| k | Emb vs BM25 | Emb vs RRF | BM25 vs RRF |
|---|---|---|---|
| 5  | 28.1% | 15.8% | 12.3% |
| 10 | 19.3% | 12.3% | 10.5% |
| 15 | 15.8% | 10.5% | 5.3% |
| 20 | 14.0% | 12.3% | 5.3% |

Embedding and BM25 disagree on over a quarter of all 57 questions at k=5 (28.1%) — the
two methods are finding quite different things, which is exactly the raw material RRF
has to work with. That disagreement shrinks steadily as k widens (28.1% → 14.0%),
tracking both methods' hit rates converging upward toward the same ceiling. BM25 vs RRF
disagrees the least of the three pairs at every k (5.3-12.3%) — unsurprising, since RRF
is built partly from BM25's own ranking.

**RRF's disadvantage at k=5 completely reverses by k=10 and stays reversed.** At k=5,
RRF trailed BM25-alone by **-1.8%** (43 vs 44, i.e. -1 of 57 questions). At every wider k
tested, RRF matches or beats *both* individual methods — and its margin over the better
individual method actually grows (k=10: **+3.5%** over BM25, 49 vs 47; k=15: **+5.3%**
over BM25, 51 vs 48).

**Why the reversal happens, verified precisely at k=20:** `RRFIndex` can only ever
promote a chunk into its fused top-k if that chunk was already present in at least one
underlying method's own `candidate_k=20` pool — RRF has no way to retrieve a chunk
neither method found at all. At k=20, BM25-alone and embedding-alone each miss 7
questions, but only **3 of those misses overlap** (the "hard core" neither method finds:
both trap-style closing-status questions, and the exhibit-counting aggregation question)
— meaning the *union* of what at least one method gets right covers 54 of 57 questions,
a real ceiling higher than either method's own 50. RRF reaches 51 of that 54-question
ceiling: it recovers most, not all, of "whichever method got this one right," since
fusion math can still push a chunk below the cutoff if the other method's list
contributes enough unrelated noise. See [`05_structural_ceiling.md`](05_structural_ceiling.md) for a full treatment
of this ceiling and the three specific questions that make it up.

**The practical lesson:** RRF's value depends on how wide the final k is *relative to*
how wide the candidate pool is. At k=5 with a candidate_k=20 pool, RRF was fusing a
4x-wider search than the cutoff it had to return results within, which penalized a
single strongly-correct signal in favor of weaker cross-method overlap (the mechanism
documented above). Once k approaches candidate_k, that penalty disappears and RRF's real
advantage — capturing whichever method happens to be right on a given question, since
the two methods fail on different, mostly non-overlapping questions — dominates instead.
This is also a very concrete argument for a cross-encoder reranker (see
[`03_reranking.md`](03_reranking.md)): a second-stage reranker over a *wide* first-pass candidate pool is
exactly the design pattern that lets final k stay small (cheap generation context) while
still drawing on a wide net upstream, without needing RRF's raw rank-sum math to get the
combination right.
