# Phase 3 timeline

Phase 3 exists to fix the methodology gaps a public post about Phase 1/2's
results surfaced — see the Reddit thread discussion for the original comments.
Nine distinct critiques came out of that thread; this is the order we're
tackling them in and why, plus a running status per step.

## Why this order

Steps 1-4 all change *what counts as a correct answer*. Everything after that
(manual verification, per-type reporting, new corpora, external benchmarks,
latency) either consumes that scoring method or runs on top of it. Doing the
scoring redesign first means every later step only has to be built once,
instead of being built against the old `any(quote in chunk)` method and then
redone.

1. Re-score retrieval on full-evidence coverage, not "any one quote."
2. Make the generator cite which retrieved chunk backs each claim.
3. Score retrieval by rank, not just top-k membership.
4. Expand the LLM judge to a detailed 1-5 rubric per dimension.
5. Manually verify the judge's scores against your own reading, before
   trusting it on anything downstream.
6. Report scores broken down by question type, not one aggregate number.
7. Build golden sets over new document types (finance, literature, an
   operations manual, etc.) to test whether Phase 1/2's conclusions hold
   outside one SEC 8-K.
8. Run against a standard public RAG benchmark (e.g. FinanceBench).
9. Measure latency (p50/p95/p99) per method, not just accuracy.

## Status

| # | Item | Status |
|---|------|--------|
| 1 | Full-evidence retrieval scoring | **Done** — `eval/retrieval_coverage.py` |
| 2 | Generator cites supporting chunk per claim | **Done** — `generation/generate.py` |
| 3 | Rank-aware retrieval scoring | **Done** — `eval/retrieval_coverage.py` (`per_quote_ranks`) |
| 4 | 1-5 judge rubric (expanded from 0-3) | **Done** — `eval/judge.py`, `eval/groundedness.py`; see [README.md](README.md) for the rubric itself |
| 5 | Manual verification of judge scores | **Done** — `eval/verify_judge.py`, `eval/verification_blind.md` / `verification_answers.md` |
| 6 | Per-question-type score breakdown | **Done** — `eval/full_report.py` (`per_type` table, see README.md) |
| 7 | New document types (finance / literature / manual) | **Done** — `eval/literature/` (Sherlock Holmes golden set) + `eval/run_retrieval_sweep.py` (all 9 retrieval modes x k=5/10/15/20, both corpora); confirms no Phase 1/2 retrieval conclusion generalizes to narrative text, see README.md |
| 8 | Standard public benchmark | Not started |
| 9 | Latency measurement (p50/p95/p99) | Not started |

Items 1-4 are wired together end to end in `eval/full_report.py` — see
[README.md](README.md) for the first full-pipeline report this produced.

**Follow-up to item 7**: inspecting a real failing question showed the
retrieval gap was partly a chunking artifact (a fact and its subject's name
split across two sentence-level chunks), not purely an inherent property of
narrative text. `ingestion/chunking_v2.py` redoes chunking for both corpora
with paragraph-level granularity (~3-5 sentences) and an Anthropic-style
contextual heading prepended to each chunk - this closed roughly two-thirds
of the ceiling gap between the two corpora. See README.md's "Stage 3"
section.

**Second follow-up**: a sharper version of critique #3 (reranking at
k=candidate-pool-size is a no-op) applied to this project's own sweep -
`RerankedIndex`'s `candidate_k` defaulted to 20, exactly matching this
sweep's own max k=20, so reranking could only ever reorder a fixed set of
20, never cull one. Bumped to `candidate_k=30` (`retrieval/rerank.py`) so
reranking has a real margin to cull from at every k tested; all four sweep
files were re-run afterward (Stage 2b and Stage 3's numbers reflect this).

## Source critiques (for reference)

1. **Single-corpus golden set is a confound** — everything so far is measured
   on one 8-K filing with a small, overlapping question set. A ranking
   between methods (e.g. BM25 beating hybrid) may be specific to this
   document's vocabulary, not a general result.
2. **Retrieval hit-counting gives partial credit for full credit** — a
   question counts as "correct" if *any one* of its required source quotes
   appears anywhere in the top-k, even when the question needs multiple
   pieces of evidence.
3. **Retrieval scoring ignores rank** — "found in top-k" doesn't distinguish
   position 1 from position 20, so there's no evidence a reranker is actually
   promoting relevant chunks higher. Also: reranking at k = candidate-pool
   size is a trivial no-op.
4. **LLM judge can't detect wrong or missing answers** — the judge scores an
   honest "I don't know" as maximally grounded/relevant, and never compares
   the generated answer against the expected answer.
5. **No validation of the LLM judge against human judgment** — its scores are
   trusted directly, with no spot-check against manual grading.
6. **No breakdown by question type** — results are one aggregate number per
   method rather than segmented by category.
7. **No comparison to public benchmarks** — hasn't been run against
   standard RAG benchmarks like FinanceBench or EnterpriseRAG.
8. **No latency measurements** — no timing data at all, and no test at
   benchmark scale.
9. **Narrow-domain alternative exists** — a fixed ontology mapped onto a
   reasoning graph can get near-perfect precision/recall within a narrow
   scope, at higher token cost. Offered as a contrasting design point, not a
   critique of this project specifically — no action item.
