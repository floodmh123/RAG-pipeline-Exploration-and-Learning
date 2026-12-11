# Phase 3 — Scoring Redesign

Phase 1/2 built and compared several retrieval strategies (BM25, embeddings,
RRF, reranking, HyDE) against a hand-curated golden set. Posting those
results publicly surfaced real methodology gaps in how they were *measured*,
not in the retrieval strategies themselves. Phase 3 fixes the measurement
layer before doing anything else — see [TIMELINE.md](TIMELINE.md) for the
full list of critiques, the order they're being tackled in, and why that
order was chosen.

This README documents the rubric Phase 3 introduced and the first
full-pipeline report it produced. As later stages land, each gets its own
section below (or its own linked doc, if it grows past a few paragraphs) —
`TIMELINE.md` stays the single source of truth for what's done vs. pending.

## The rubric

Four dimensions are scored per question. Three are LLM-judged (1-5 scale,
written definition for every level — a narrower scale with explicit
per-level definitions was chosen specifically to avoid the central-tendency
bias wide scales invite); one is pure code with no LLM involved at all.

### Retrieval coverage (`eval/retrieval_coverage.py` — code, not a judge)

Replaces Phase 1/2's bug where a question counted as "found" if *any one* of
its required source quotes appeared *anywhere* in the top-k, even when the
question needed several pieces of evidence, and regardless of rank.

- `full_coverage`: True only if **every** required quote was retrieved.
- `any_coverage`: the OLD any()-based behavior, kept for side-by-side
  comparison — the gap between these two numbers is the headline number
  from the original critique ("your scoring inflates results").
- `per_quote_ranks`: the rank (1-indexed) each quote actually landed at, or
  `None` if missing — so a reranker's real effect is visible, not just a
  flat yes/no.

**`per_quote_ranks` and a claim's `cites` are NOT the same thing, and their
counts will often differ — this is expected, not a bug.** `per_quote_ranks`
checks each of `golden_set.py`'s fixed, verbatim `source_quotes` strings
against the retrieved chunks by *exact substring match* — one entry per
required quote, period. A claim's `cites` is the generator's own judgment
about which of the retrieved chunks *it* thinks back that specific claim,
and can legitimately include several chunks that restate the same fact in
different wording (duplicate or near-duplicate chunks are a real, pre-
existing property of this corpus — see `ingestion/chunking.py`'s page-
overlap deduplication note). So a question can show `per_quote_ranks: [3]`
(only one exact-wording match, at chunk 3) while its generated answer cites
`[1, 2, 3]` (the model correctly noticed chunks 1 and 2 state the same
number in their own words) — both are right, they're just answering two
different questions: "where is the ground-truth wording?" vs. "what did
the model decide to lean on?"

### Context Relevance (`eval/judge.py`)

| Score | Meaning |
|---|---|
| 1 | None of the excerpts relate to the question's topic at all. |
| 2 | Same general topic, but nothing that helps answer this specific question. |
| 3 | At least one excerpt gives related context, but not the complete or specific fact needed. |
| 4 | At least one excerpt mostly answers it, missing a minor detail. |
| 5 | At least one excerpt directly and completely contains the information needed. |

### Answer Relevance (`eval/judge.py`)

| Score | Meaning |
|---|---|
| 1 | Off-topic — answers a different question, or ignores it entirely. |
| 2 | Only tangentially related to what was asked. |
| 3 | Attempts to address the question but is incomplete, indirect, or hedges. |
| 4 | Addresses the question directly but is missing a minor part of what was asked. |
| 5 | Directly and completely addresses what was asked — including an honest, direct "I don't know," which is a relevant response, not a penalized one. |

### Claim-level Groundedness (`generation/generate.py` + `eval/groundedness.py`)

The generator no longer writes free prose — it decomposes its answer into
individual **claims**, each citing exactly which retrieved excerpt(s) it
relies on. Groundedness is then judged **per claim**, against *only* the
excerpt(s) that claim cited (not the full context) — this forces the judge
to catch a wrong citation, not just whether the claim is true *somewhere* in
the document.

| Score | Meaning |
|---|---|
| 1 | Contradicted — the cited excerpt(s) say something that conflicts with the claim. |
| 2 | Unsupported — the cited excerpt(s) don't contain this information at all. |
| 3 | Partially supported — the general idea is there, but the claim adds a specific detail the excerpt(s) don't state. |
| 4 | Supported with minor imprecision — correct, but phrased more strongly/specifically than the excerpt(s) justify. |
| 5 | Fully supported — the cited excerpt(s) directly and completely back this exact claim. |

A question's overall groundedness is reported as **both `min` and `mean`**
across its claims, not one number — `min` surfaces "one bad claim ruins the
answer" (the exact failure mode a single holistic score was hiding); `mean`
rewards an answer that's mostly right. The OLD holistic 0-3 groundedness
judge (`judge_groundedness`) is kept, unchanged, purely so every report can
show the old number next to the new one.

**Abstained questions are tracked separately, not scored 0 or 5.** An honest
"the excerpts don't contain this information" makes zero claims, so there's
nothing for groundedness to verify — min/mean come back as `None` and are
excluded from any average, rather than silently coerced into a number that
would misrepresent the result either way. Whether the abstention was
*justified* is answered separately, by cross-referencing against that same
question's `full_coverage`: abstaining when `full_coverage` was True is
flagged in the report as a **MISS** — the evidence was retrievable and the
system just didn't use it, a generation failure distinct from an honest,
correct non-answer.

## Stage 1 report

The first full run of this pipeline — retrieval coverage → claim-level
generation → per-claim groundedness → context/answer relevance — against
BM25 retrieval over the same 57-question golden set Phase 1/2 used:

**[eval/full_report_bm25.md](eval/full_report_bm25.md)**

Headline numbers:

| Metric | Result |
|---|---|
| Retrieval coverage (full, all evidence) | 39/57 |
| Retrieval coverage (any, OLD metric) | 44/57 |
| Average Context Relevance | 3.63/5 |
| Average Answer Relevance | 4.72/5 |
| Average Groundedness (OLD, holistic, all 57 questions) | 2.89/3 |
| Average Groundedness (NEW, per-claim min, 40 answered questions) | 4.80/5 |
| Average Groundedness (NEW, per-claim mean, 40 answered questions) | 4.86/5 |
| Abstained | 17/57 |
| Of those, MISSES (full evidence retrieved, system abstained anyway) | 7/17 |

Two things this run already confirms were worth fixing:

- **The coverage gap is real, not theoretical.** 5 questions (44 vs. 39) would
  have been counted as retrieval "hits" under Phase 1/2's old `any()` logic,
  despite missing at least one piece of evidence the question actually
  needed — exactly the inflation the original critique described.
- **17 questions abstained, and 7 of those were genuine misses** — the
  evidence needed to answer was fully retrieved (`full_coverage: True`), but
  generation didn't use it. That's a real, previously-invisible generation
  failure: Phase 1/2's old scoring had no way to distinguish this from an
  honest, justified "I don't know," since neither coverage nor a per-claim
  citation trail existed yet to tell the two apart.

## Stage 2 report — does this generalize past one SEC filing?

The original critique's first point was that every Phase 1/2 conclusion (BM25
beating hybrid retrieval, reranking's behavior, etc.) was measured on a single
8-K filing, so any ranking between methods could just be an artifact of that
one document's vocabulary. To actually test this, the same BM25 pipeline was
run against a second, deliberately very different document: "The Adventure
of the Speckled Band" (Arthur Conan Doyle, public domain), with a new
57-question golden set — matching the SEC set's size and question_type
distribution exactly, so the two are directly comparable and the result
isn't vulnerable to a small-sample-size objection — built and
verbatim-verified against it the same way. Dialogue-heavy narrative prose
is about as far from a legal/financial filing's register as this project
could reasonably test next.

**[eval/literature/golden_set_speckled_band.py](eval/literature/golden_set_speckled_band.py)**
· **[eval/literature/full_report_speckled_band_bm25.md](eval/literature/full_report_speckled_band_bm25.md)**

| Metric | SEC filing (57 Q) | Speckled Band (57 Q) |
|---|---|---|
| Retrieval coverage (full, all evidence) | 39/57 (68.4%) | 12/57 (21.1%) |
| Average Context Relevance | 3.63/5 | 2.37/5 |
| Average Answer Relevance | 4.72/5 | 4.89/5 |
| Abstained | 17/57 (29.8%) | 47/57 (82.5%) |

**BM25's retrieval quality does not generalize to narrative text — and the
gap is large, not marginal.** Full retrieval coverage drops by more than
two-thirds (68.4% → 21.1%), and the abstention rate nearly triples (29.8% →
82.5%), on a document where BM25's core assumption — that a question's
important words will reappear verbatim in the chunk containing its answer —
holds much less often. A likely cause, visible directly in the report: this
corpus chunked into 501 short, often single-sentence chunks (vs. 122 for the
SEC filing, from a similarly-sized source text), and narrative prose leans
heavily on pronouns and indirect reference ("her sister," "he," "it") rather
than repeating a named entity in every sentence that's actually about it —
exactly the kind of query/chunk vocabulary mismatch BM25's exact-term
matching cannot bridge, and dense embedding search was built to handle. This
is a concrete, measured answer to the "single-corpus confound" critique: at
least one of Phase 1/2's retrieval conclusions (BM25 as a strong baseline)
is specific to this project's SEC filing, not a general result.

## Stage 2b — full retrieval-method sweep, both corpora

Stage 2 only checked BM25. To see whether the single-corpus confound
affects Phase 2's *other* conclusions too (hybrid retrieval, reranking,
HyDE), all 9 of Phase 2's retrieval arrangements were run against both
corpora at k=5/10/15/20 each - same golden sets, same k values, built from
a single `.search(query, k=FETCH_K)` call per question per mode (confirmed
by reading `rerank.py`/`rrf.py` directly: every composed index fetches a
fixed candidate pool internally and only truncates at the very end, so
slicing one top-FETCH_K result locally for k=5/10/15/20 is identical to
querying each k separately - not an approximation, and it cuts HyDE's
LLM-call cost 4x). `FETCH_K=30`, not 20: `RerankedIndex`'s own
`candidate_k` is 30 (see `retrieval/hyde.py`/`retrieval/rerank.py` - fixed
after a critique that reranking a candidate_k=20 pool down to k=20 can
never actually cull anything, only reorder a set that was already fully
kept; candidate_k=30 keeps a real 10-chunk margin to cull from at every k
this sweep tests). HyDE was run with a corpus-matched prompt for each
corpus (a detective-fiction-register prompt for Speckled Band, not the
SEC-filing prompt reused verbatim), since using the wrong register would
confound "does HyDE work on narrative text" with "was the prompt wrong."
HyDE's own non-determinism means its numbers (and anything fusing it)
shift slightly between runs - expected and already documented in
`main.py`, not a sign of a bug.

**[eval/retrieval_sweep_sec.md](eval/retrieval_sweep_sec.md)**
· **[eval/retrieval_sweep_literature.md](eval/retrieval_sweep_literature.md)**

Full retrieval coverage at k=5 and k=20, selected modes:

| Mode | SEC k=5 | SEC k=20 | Speckled Band k=5 | Speckled Band k=20 |
|---|---|---|---|---|
| Embedding-only | 54.4% | 82.5% | 29.8% | 50.9% |
| BM25-only | 68.4% | 86.0% | 21.1% | 47.4% |
| RRF(BM25+Embedding) | 64.9% | 87.7% | 33.3% | 50.9% |
| RRF(HyDE, BM25) | 66.7% | 89.5% | 38.6% | 57.9% |
| RRF(all four) | 73.7% | 91.2% | 36.8% | 57.9% |

Two findings beyond Stage 2's single-method result:

- **BM25 doesn't just get weaker on narrative text - it flips from best to
  worst.** On the SEC filing, BM25-only is the single best *plain* method at
  k=5 (68.4%, beating Embedding-only's 54.4%) - the result Phase 1/2
  reported. On Speckled Band, that ordering reverses: Embedding-only
  (29.8%) beats BM25-only (21.1%) at the same k. The exact-keyword-match
  advantage BM25 had on dense, entity-repeating SEC prose becomes a
  liability on narrative prose's pronouns and paraphrase - not a smaller
  advantage, an actual disadvantage. This finding is unaffected by HyDE's
  non-determinism or the rerank fix (BM25/Embedding are both fully
  deterministic), so it's the most robust result in this sweep.
- **Every method's ceiling is dramatically lower on narrative text, not
  just BM25's.** The best-performing combination on Speckled Band at the
  most generous setting tested (k=20) reaches 57.9%, while the SEC filing's
  best combination at k=20 reaches 91.2% - a ~33 point gap between the two
  corpora's *ceilings*, not just their baselines. This means the
  generalization problem isn't "BM25 specifically underperforms" - it's
  that narrative text is structurally harder for every retrieval method
  this project has tried, including the more advanced hybrid/rerank/HyDE
  combinations that were built specifically to compensate for a single
  method's weaknesses.

## Stage 3 — redoing the chunking strategy itself

Stage 2b's gap wasn't just measured, it was diagnosed: pulling the actual
chunk behind a real failing question ("What was the name of Helen Stoner's
mother?") showed the fact and the name live in two *different* sentence-
level chunks - `"...my mother died—she was killed eight years ago in a
railway accident near Crewe."` never says the mother's name, which only
appears in a separate chunk ("...he married my mother, Mrs. Stoner...").
First-person narration refers to itself as "I"/"my," never by name, so a
retrieval method scoring either chunk alone against a question phrased
with the real name has nothing to match - no amount of extra k closes this,
since the fact that the correct chunk is missing information, not merely
hard to rank.

Two changes to the chunking pipeline follow directly from that diagnosis,
both implemented in **[ingestion/chunking_v2.py](ingestion/chunking_v2.py)**
and run against both corpora (not just the literature one - comparing
old-vs-new chunking needs the SEC side re-chunked too, for the same reason
the retrieval sweep needed both corpora run under identical conditions):

1. **Paragraph-level granularity (~3-5 sentences) instead of
   sentence-level.** The original chunking produced 501 literature chunks
   (median 95 chars, 71% single-sentence); the new pass produces 286,
   grouping enough surrounding sentences that a pronoun's antecedent is
   more often still in the same chunk as the fact about it. SEC went from
   122 chunks to 79 under the same new prompt, for the same old-vs-new
   comparability reason.
2. **Contextual headings (Anthropic's "Contextual Retrieval," Sept 2024).**
   A second LLM call is given the chunk plus the *entire* source document
   (both are small enough - 30K/55K chars - that no truncation is needed)
   and asked for a short passage situating the chunk: who/what it's about,
   which part of the document it's from. This is prepended to the chunk
   before indexing - e.g. the mother's-death chunk above now starts with
   something like *"This chunk is from Helen Stoner recounting the death
   of her mother..."*, putting the missing name back in the same unit a
   keyword or embedding method can actually match.

HyDE's prompt had to be fixed as part of this too: it was hardcoded to the
SEC filing's register, which would have confounded any result on the
literature corpus with "wrong prompt style" rather than a genuine finding -
see `retrieval/hyde.py`'s `LITERATURE_HYDE_SYSTEM_PROMPT`.

Both golden sets' `source_quotes` were re-verified against the new chunks
(one combined SEC quote had to be split into its three constituent facts,
and two literature quotes shortened to the phrasing that survived
re-chunking) - confirmed to still match the *original* chunking too, so
nothing about the already-published Stage 1/Stage 2/Stage 2b results was
invalidated by these fixes.

**[data/processed/ensg_chunks_contextual.json](data/processed/ensg_chunks_contextual.json)**
· **[data/processed/speckled_band_chunks_contextual.json](data/processed/speckled_band_chunks_contextual.json)**
· **[eval/retrieval_sweep_sec_contextual.md](eval/retrieval_sweep_sec_contextual.md)**
· **[eval/retrieval_sweep_literature_contextual.md](eval/retrieval_sweep_literature_contextual.md)**

Full coverage, old chunking vs. new contextual chunking, same 9-mode sweep:

| Mode | Lit k=5 (old→new) | Lit k=20 (old→new) |
|---|---|---|
| Embedding-only | 29.8%→56.1% | 50.9%→80.7% |
| BM25-only | 21.1%→42.1% | 47.4%→68.4% |
| RRF(BM25+Embedding) | 33.3%→59.6% | 50.9%→80.7% |
| RRF(HyDE,BM25) | 38.6%→64.9% | 57.9%→78.9% |
| RRF(all four) | 36.8%→64.9% | 57.9%→80.7% |

**The new chunking closes roughly two-thirds of Stage 2b's ceiling gap.**
At k=20, the best combination's full coverage went from 57.9% to 84.2%
(`Reranked(RRF base)`) on Speckled Band - and the SEC filing improved too
(best k=20 coverage: 91.2% → 96.5%), since the same diagnosis (chunking
fragments the fact away from its subject) applies there too, just less
severely. The gap between the two corpora's *ceilings* shrinks from ~33
points (91.2% vs. 57.9%) to ~12.3 points (96.5% vs. 84.2%). This is strong
evidence that most of Stage 2b's "narrative text is inherently harder to
retrieve" finding was actually "narrative text was chunked in a way that
discarded the context retrieval needs" - a fixable pipeline problem, not an
unavoidable property of the document type. (These specific percentages
shift a point or two between reruns, since HyDE-involving modes are
non-deterministic by design - the ~20 point gap closure is the robust part
of this finding, not the exact decimal.)

One Stage 2b finding survives unchanged under the new chunking, though:
**BM25 is still the single worst method on Speckled Band** (42.1% at k=5,
last place at every k), while it remained competitive on the SEC filing.
The earlier "BM25 flips from best to worst" result wasn't an artifact of
bad chunking - keyword-exact-match retrieval is genuinely weaker on
narrative prose than dense embedding search, independent of chunk
granularity or added context.
