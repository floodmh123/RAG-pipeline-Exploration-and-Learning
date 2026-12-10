# Phase 2 — Sparse Retrieval, Generation, and LLM-as-Judge (Work in Progress)

**This phase is not finished**, though all three candidate directions identified at the
end of Phase 1 (BM25, HyDE, cross-encoder reranking) are now built and measured, plus
several fusion variants tried along the way (meta-RRF, rerank-then-fuse, and a 4-way
fusion of embedding/BM25/HyDE/BM25-HyDE that reached **54/57 at k=20 — the best result
in this project so far**, exactly matching the theoretical embedding+BM25 ceiling).
Remaining: full-pipeline (generation + judging) results for reranking and meta-RRF, and
a final cross-technique write-up. This README will be updated as those are added.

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
2. **RRF fusion** (`retrieval/rrf.py`) — `reciprocal_rank_fusion()` and `RRFIndex`,
   combining BM25's and embedding's rankings into one. See the dedicated section below —
   the result here is a genuine, diagnosed regression, not an improvement.
3. **Generation** (`generation/generate.py`) — given a question and retrieved chunks,
   produces a final answer using only that context, with citations, and an explicit
   instruction to decline rather than guess when the context is insufficient.
4. **LLM-as-Judge** (`eval/judge.py`, `eval/full_report.py`) — the RAG Triad (Context
   Relevance, Groundedness, Answer Relevance), carried over from Phase 1 where it was
   first built and verified, now re-run against the expanded 57-question set.
5. **Cross-encoder reranking** (`retrieval/rerank.py`) — `RerankedIndex`, a second
   stage wrapping *any* existing index (embedding, BM25, or RRF — anything exposing
   `.search(query, k)`). Pulls a wide `candidate_k=20` pool from whatever it wraps, then
   rescales with a real cross-encoder (`cross-encoder/ms-marco-MiniLM-L-6-v2` via
   `sentence-transformers`, which reads the query and each candidate chunk *jointly* in
   one forward pass, unlike the bi-encoder in `EmbeddingIndex` which never lets the two
   sides interact while being encoded) before returning the narrower final top-k.
6. **HyDE** (`retrieval/hyde.py`) — `HydeIndex`, which embeds an LLM-generated
   *hypothetical answer* instead of the real question, then searches `EmbeddingIndex`'s
   existing chunk vectors with it via `search_by_vector()` (added to Phase 1's
   `EmbeddingIndex` specifically to support this reuse). See the dedicated section below
   — regresses relative to plain embedding search, for reasons traced concretely.
   `BM25HydeIndex` (same file) applies the same hypothetical-answer idea to sparse
   retrieval instead, feeding the generated text into `BM25Index.search()` directly.
7. **Unified CLI** (`main.py`) — `--embedding` / `--bm25` / `--rrf` / `--rerank --base
   {embedding,bm25,rrf}` / `--meta` (RRF-fuses the plain-RRF and reranked-RRF rankings;
   see the dedicated section below) select which retrieval mode runs the golden-set
   eval, replacing separate single-purpose scripts with one entry point.

## How `k` and `candidate_k` actually interact

Every table below reports results at a given `k` (5, 10, 15, or 20) — but `k` doesn't
mean the same thing for every configuration, and this is worth being precise about
before reading any of the numbers:

- **Standalone `EmbeddingIndex` / `BM25Index`** (the "Embedding" and "BM25" columns):
  `k` is passed straight through. At k=10, these genuinely return 10 chunks — not 20.
- **`RRFIndex`**: regardless of what outer `k` is requested, it *always* asks each
  underlying method (embedding, BM25) for their own top **`candidate_k=20`** first —
  this is a separate, hardcoded constant, independent of the outer `k`. It fuses the
  union of those two 20-item lists (up to 40 unique chunks, fewer if they overlap) via
  RRF scoring, and only *then* truncates to the outer `k` (`return fused[:k]`). So the
  fused intermediate ranking can hold up to 40 chunks; what gets returned depends on the
  caller's `k`, not on `candidate_k`.
- **`RerankedIndex`**: similarly always pulls its own `candidate_k=20` from whatever it
  wraps (`self.base_index.search(query, k=self.candidate_k)`), reranks those with the
  cross-encoder, then truncates to the outer `k`.

**The "Reranked, RRF first-pass" configuration stacks both of the above**, and it's
worth tracing through explicitly, because there are two *separate* `candidate_k=20`
values involved, not one:

```
RerankedIndex.search(query, k=10)
  -> self.base_index.search(query, k=self.candidate_k=20)      # RerankedIndex's own candidate_k
       where self.base_index = RRFIndex
       -> RRFIndex.search(query, k=20) internally does:
            embedding.search(query, k=20)   # RRF's own, separate candidate_k
            bm25.search(query, k=20)        # same
            fuse -> up to 40 unique chunks, ranked by RRF score
            return fused[:20]               # RRFIndex truncates to the k it was asked for (20)
  -> RerankedIndex now has exactly 20 candidates (RRF's own top-20, itself drawn from a
     40-chunk fusion) to rerank
  -> cross-encoder scores those 20
  -> return reranked[:10]                   # finally truncated to the real outer k=10
```

Both `candidate_k` values default to 20 in this project's code, which is why the whole
pipeline can look like "everything is just 20" at a glance — but they're independent
parameters (`RRFIndex.__init__`'s `candidate_k` and `RerankedIndex.__init__`'s
`candidate_k`) that happen to share a default, not the same number by necessity. This
distinction matters directly for interpreting the k=20 rows in the sweep tables below:
at k=20, `RerankedIndex`'s requested pool size *equals* its final cutoff, which is
exactly why reranking can only reorder — never change the membership of — the returned
set at that specific k (see the mechanically-guaranteed check in the reranking k-sweep
section).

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

## RRF (hybrid BM25 + embedding) — a counterintuitive regression

`retrieval/rrf.py` fuses BM25's and embedding's rankings via Reciprocal Rank Fusion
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
`eval/rrf_search_results.md` for the full breakdown.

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
contributes enough unrelated noise.

**The practical lesson:** RRF's value depends on how wide the final k is *relative to*
how wide the candidate pool is. At k=5 with a candidate_k=20 pool, RRF was fusing a
4x-wider search than the cutoff it had to return results within, which penalized a
single strongly-correct signal in favor of weaker cross-method overlap (the mechanism
documented in the section above). Once k approaches candidate_k, that penalty
disappears and RRF's real advantage — capturing whichever method happens to be right
on a given question, since the two methods fail on different, mostly non-overlapping
questions — dominates instead. This is also a very concrete argument for a cross-encoder
reranker (see the next section): a second-stage reranker over a *wide* first-pass
candidate pool is exactly the design pattern that lets final k stay small (cheap
generation context) while still drawing on a wide net upstream, without needing RRF's
raw rank-sum math to get the combination right.

## Cross-encoder reranking: the best k=5 result of any configuration tested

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

Reranking over RRF's output is the best k=5 result found anywhere in this project so
far — beating every single-stage method and every un-reranked configuration.

**A complete illustrative arc, traced through one question** (`[10]`, "Who is Ensign's
CEO?") **that demonstrates exactly why reranking over a fused candidate pool works
better than any single piece alone:**

1. **BM25 alone** ranked the correct chunk **#1 of 20** — "Chief Executive Officer" is
   an exact, high-value literal term overlap, precisely what BM25 is built to catch.
   Hit at k=5.
2. **RRF (fusing BM25 + embedding)** then *broke* this exact case — embedding never
   surfaced the chunk in its own top-20 at all, so RRF's fused score for it was lower
   than two other, mediocre-but-both-methods-touched chunks that happened to accumulate
   more combined rank-based score (the mechanism diagnosed in the RRF section above).
   Miss at k=5.
3. **Reranking over RRF's candidate pool** fixed it again — the correct chunk was still
   sitting somewhere in RRF's wider candidate set (just not its fused top-5), and the
   cross-encoder, reading the actual query and chunk content together rather than
   combining opaque rank numbers, correctly re-promoted it back to the top. Hit at k=5.

The lesson: RRF's rank-based fusion can discard a strong, correct signal in favor of
weak cross-method agreement (as documented above) — but that discarded chunk isn't
lost, only buried. A reranker that reads actual content instead of blending rank
numbers can recover exactly this kind of loss, which is precisely why "wide recall
pool + a precise reranking step" is the standard two-stage retrieval pattern in
practice, rather than relying on fusion heuristics alone.

See `eval/rerank_embedding_results.md`, `eval/rerank_bm25_results.md`, and
`eval/rerank_rrf_results.md` for the complete per-question reports.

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

## Meta-RRF: fusing the plain-RRF ranking with the reranked-RRF ranking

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

**47/57 at k=5 is a new overall best for this project** — beating reranked-RRF's 46/57
by **+1.8%** (1/57). But at every wider k, meta-RRF does **not** exceed plain RRF's own
ceiling: **-1.8%** at k=10 (48 vs 49), **-1.8%** at k=15 (50 vs 51), and exactly tied
(**+0.0%**) at k=20 (51 vs 51) — the same narrow-k-only pattern reranking alone showed,
now one level further composed.

**The k=20 tie is mechanically guaranteed, not a coincidence, for a reason specific to
this configuration:** at k=20, `RerankedIndex`'s own `candidate_k=20` means
`reranked.search(query, k=20)` reorders *exactly* the same 20-chunk set
`rrf_base.search(query, k=20)` already returned — verified directly: both report
51/57 at k=20, identically. Since "reranked" and "rrf_base" are then two different
*orderings of the identical set* at k=20, RRF-fusing them can only ever reproduce that
same 20-chunk set (fusing two permutations of one set can't introduce or remove a
member) — so meta-RRF's k=20 result is forced to equal plain RRF's, by construction,
the same way reranking-alone's k=20 result was forced to match its own first-pass input.

See `eval/meta_rrf_results.md` (and the `_k10`/`_k15`/`_k20` variants) for the complete
per-question reports.

## The structural ceiling: RRF, reranking, and meta-RRF can never escape embedding+BM25's own candidate pools

Every technique built so far — RRF, reranking, meta-RRF — shares one property worth
naming explicitly: **all of them only reorder or recombine chunks that embedding-alone
or BM25-alone already put somewhere in their own candidate pool.** None of them generates
a genuinely new way of querying the corpus. If a question's correct chunk never appears
in embedding's or BM25's own ranked list at all (at any candidate_k), no amount of
fusion or reranking downstream can recover it — they're mathematically bounded by the
union of what those two first-pass methods find.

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

**Why this matters for HyDE specifically:** HyDE (built next) is structurally different
from everything above in exactly this respect. `HydeIndex` doesn't fuse or reorder
embedding's or BM25's existing candidates — it generates an entirely different QUERY
VECTOR (the hypothetical answer's embedding, not the real question's) and searches the
*same* chunk vectors with it. That means HyDE's own candidate pool can genuinely differ
from plain embedding's — giving it an actual chance (not a guarantee - the anchoring risk
cuts the other way too) to surface a chunk plain embedding never ranked highly at all,
something no amount of RRF or reranking built from the existing pools could ever do by
construction. Whether it actually does so on questions 31/40 is a concrete, testable
question for the next section, not something to assume either way.

## HyDE: the anchoring risk materializes, and it's worse than theorized

`retrieval/hyde.py` implements HyDE per the original paper (Gao et al. 2022, "Precise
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
`eval/hyde_results.md` (37/57):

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

**This also speaks to the question posed in the structural-ceiling section above:** does
HyDE's genuinely different query vector escape the embedding+BM25 ceiling on [31]/[40],
where plain embedding ranked the correct chunk 61st and 23rd respectively? **Inconsistently
— [40] got recovered in one run, [31] did not in any run checked.** Having a structurally
different query *mechanism* than RRF/rerank/meta is necessary but not sufficient to
escape the ceiling; the mechanism also has to reliably produce something useful, and here
it only does so unreliably, question-by-question, rather than as a dependable fix.

See `eval/hyde_results.md` for the complete per-question report (reflecting whichever run
is currently committed — rerun `main.py --hyde` yourself to see this non-determinism
firsthand; don't expect to reproduce these exact numbers).

## Composition order matters: rerank-then-fuse vs. fuse-then-rerank

One more composition worth isolating directly: instead of fusing embedding and BM25
first and reranking the fused result (Reranked-RRF), or fusing RRF with Reranked-RRF
(Meta-RRF), what if each method is reranked *separately* first, and only *then* fused?
`main.py --rrf-rerank` builds exactly this: `RRF([RerankedIndex(EmbeddingIndex), 
RerankedIndex(BM25Index)])`.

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
(this section's configuration), each reranking pass only ever sees ONE method's own
top-20 in isolation — reranking BM25's candidates can't recover a chunk that BM25 alone
never found at all, even if embedding ranked it well, because that information doesn't
reach the BM25-side reranking pass until *after* reranking is already done. Fusing after
reranking loses the cross-method pool-widening benefit that fusing *before* reranking
provides for free.

See `eval/rrf_rerank_results.md` (and `_k10`/`_k15`/`_k20`) for the complete reports.

## Fusing HyDE with BM25: does maximum disagreement translate into maximum gain?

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
higher than plain Embedding-vs-BM25's 28.1%) — the two most different approaches in this
project compounding on top of an already-large embedding/BM25 gap.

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
wrong* (the anchoring risk), which RRF cannot distinguish from genuine complementary
insight. Disagreement is necessary for fusion to have anything to combine, but it isn't
sufficient; the disagreement also has to be the useful kind.

## RRF(Embedding, BM25, HyDE, BM25-HyDE): a new overall project best at k=20

A natural extension: rather than choosing one pairing, fuse **four** lists at once via
`main.py --rrf-all-four` — plain `EmbeddingIndex`, plain `BM25Index`, `HydeIndex`
(hypothetical answer embedded densely), and a new `BM25HydeIndex` (`retrieval/hyde.py`'s
`generate_hypothetical_answer()` reused, but its text fed into BM25 instead of embedded —
a *separately* generated hypothetical passage, not the same one `HydeIndex` uses).

| k | RRF(HyDE, BM25) | **RRF(all four)** |
|---|---|---|
| 5  | 43/57 | 46/57 |
| 10 | 50/57 | 51/57 |
| 15 | 52/57 | 52/57 |
| 20 | 52/57 | **54/57** |

**54/57 at k=20 is the best result found anywhere in this entire project** — beating
every previous k=20 result (plain RRF, Reranked-RRF, Meta-RRF, and `--rrf-rerank` were all
tied at 51/57). This number is worth being precise about, not just celebrating: it is
**exactly** the theoretical ceiling identified earlier in the structural-ceiling section —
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

See `eval/rrf_hyde_results.md` and `eval/rrf_all_four_results.md` (plus their `_k10`/
`_k15`/`_k20` variants) for the complete per-question reports.

## Still to come

- Full-pipeline (generation + RAG-Triad judging) results for reranking and meta-RRF,
  mirroring the BM25 vs. embedding full-pipeline comparison above.
- A k-sweep for HyDE, to check whether its regression (like RRF's at k=5) is
  narrow-k-specific or holds at wider k — though given the anchoring mechanism is about
  wrong semantic *direction*, not insufficient candidate-pool width, there's no strong
  prior that widening k would help the way it did for RRF.
- A final comparison write-up once HyDE has also been built and measured against the
  same 57-question set.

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

uv run python main.py --bm25
```

Expected output: `Saved to .../phase 2/eval/bm25_search_results.md. 44/57 hits.` — and
that file's content should be identical to the one already committed in this repo.

**Correction to an earlier version of this section:** `main.py --embedding` and
`main.py --rrf` do **not** share this zero-cost property — both construct an
`EmbeddingIndex`, which makes a real, billed OpenAI embeddings call for every chunk and
every query. Only `--bm25` is genuinely free of any API dependency.

`main.py --rerank --base bm25` **is** also zero-OpenAI-cost (same reasoning: `BM25Index`
needs no API key, and `RerankedIndex` runs the cross-encoder entirely locally via
`sentence-transformers`) — but it does need a one-time download of the
`cross-encoder/ms-marco-MiniLM-L-6-v2` model weights from Hugging Face Hub on first run
(a few hundred MB, cached locally afterward, no account or token required for this
particular public model).

```bash
uv run python main.py --rerank --base bm25   # also $0 in OpenAI calls, needs no key
```

### Running the rest of Phase 2 (costs real OpenAI API calls)

```bash
# with a real OPENAI_API_KEY in .env this time:
uv run python main.py --embedding            # or --rrf, or --rerank --base embedding/rrf
uv run python eval/run_full_eval.py          # BM25 + generation + RAG-Triad judging, 4 LLM calls/question (228 total)
```

For the embedding-only baseline's own commands, see `../phase 1/README.md`.
