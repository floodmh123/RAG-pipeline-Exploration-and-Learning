# Phase 2 — Sparse Retrieval, Generation, and LLM-as-Judge (Work in Progress)

**This phase is not finished**, though all three candidate directions identified at the
end of Phase 1 (BM25, HyDE, cross-encoder reranking) are now built and measured, plus
several fusion variants tried along the way (meta-RRF, rerank-then-fuse, and a 4-way
fusion of embedding/BM25/HyDE/BM25-HyDE that reached **54/57 at k=20 in 2 of 3 runs —
exactly matching the theoretical embedding+BM25 ceiling** (the typical, not guaranteed,
outcome — see [`docs/08_hyde_fusion.md`](docs/08_hyde_fusion.md)), and a separate
pairing — RRF(Embedding,
BM25-HyDE) — that reached **48/57 at k=5, the current best at that k**). Full-pipeline
(generation + judging) results are in for embedding, BM25, reranked-RRF, and meta-RRF.
**Start with [`docs/10_conclusion.md`](docs/10_conclusion.md)** for the full
cross-technique summary and the lessons that generalize beyond this specific document;
see [`docs/`](docs/) for every individual experiment's full detail. Remaining: a deeper
trace of the new best k=5 pairing, and properly accounting for HyDE's non-determinism
across multiple runs rather than single point estimates.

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
   combining rankings from any number of underlying indices into one. See
   [`docs/02_rrf.md`](docs/02_rrf.md).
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
   sides interact while being encoded) before returning the narrower final top-k. See
   [`docs/03_reranking.md`](docs/03_reranking.md).
6. **HyDE** (`retrieval/hyde.py`) — `HydeIndex`, which embeds an LLM-generated
   *hypothetical answer* instead of the real question, then searches `EmbeddingIndex`'s
   existing chunk vectors with it via `search_by_vector()` (added to Phase 1's
   `EmbeddingIndex` specifically to support this reuse). `BM25HydeIndex` (same file)
   applies the same idea to sparse retrieval instead. See
   [`docs/06_hyde.md`](docs/06_hyde.md) and [`docs/08_hyde_fusion.md`](docs/08_hyde_fusion.md).
7. **Unified CLI** (`main.py`) — `--embedding` / `--bm25` / `--rrf` / `--rerank --base
   {embedding,bm25,rrf}` / `--meta` / `--hyde` / `--rrf-rerank` / `--rrf-hyde` /
   `--rrf-all-four` select which retrieval mode runs the golden-set eval, replacing
   separate single-purpose scripts with one entry point. `--k N` controls chunks
   returned (default 5); run `uv run python main.py --help` for the full list.
8. **Pipeline Builder** (`pipeline_builder/`) — a visual, drag-and-drop composer for
   building and running these same retrieval configurations without writing CLI flags.
   See [`PIPELINE_BUILDER.md`](PIPELINE_BUILDER.md).

## How `k` and `candidate_k` actually interact

Every table in [`docs/`](docs/) reports results at a given `k` (5, 10, 15, or 20) — but `k`
doesn't mean the same thing for every configuration, and this is worth being precise
about before reading any of the numbers:

- **Standalone `EmbeddingIndex` / `BM25Index`**: `k` is passed straight through. At
  k=10, these genuinely return 10 chunks — not 20.
- **`RRFIndex`**: regardless of what outer `k` is requested, it *always* asks each
  underlying method for its own top **`candidate_k=20`** first — a separate, hardcoded
  constant, independent of the outer `k`. It fuses the union of those candidate lists
  (up to `20 × number of underlying methods` unique chunks, fewer if they overlap) via
  RRF scoring, and only *then* truncates to the outer `k`.
- **`RerankedIndex`**: similarly always pulls its own `candidate_k=20` from whatever it
  wraps, reranks those with the cross-encoder, then truncates to the outer `k`.

**Composed configurations (e.g. "Reranked, RRF first-pass") stack multiple, genuinely
separate `candidate_k=20` values** — `RerankedIndex`'s own `candidate_k` and
`RRFIndex`'s own `candidate_k` happen to share a default, but are independent
parameters. This distinction matters directly for interpreting k=20 rows throughout
[`docs/`](docs/): at k=20, a wrapping index's requested pool size *equals* its final
cutoff, which is exactly why reranking (or a second RRF pass) can only reorder — never
change the membership of — the returned set at that specific k. See
[`docs/03_reranking.md`](docs/03_reranking.md)'s mechanically-guaranteed k=20 check for
a worked example.

## Findings (see [`docs/`](docs/) for full detail)

| # | File | Summary |
|---|---|---|
| 1 | [`docs/01_bm25_vs_embedding.md`](docs/01_bm25_vs_embedding.md) | BM25 beats embedding-only (44 vs 38/57); false-premise questions are embedding's specific blind spot. Full-pipeline: BM25 improves all 3 RAG-Triad dimensions. |
| 2 | [`docs/02_rrf.md`](docs/02_rrf.md) | RRF *loses* to BM25-alone at k=5 (43 vs 44) — diagnosed mechanism — but reverses and wins at k≥10. |
| 3 | [`docs/03_reranking.md`](docs/03_reranking.md) | Reranking over RRF's pool: 46/57 at k=5 (best at the time). Benefit is narrow-k-specific; vanishes exactly at k=candidate_k. |
| 4 | [`docs/04_meta_rrf.md`](docs/04_meta_rrf.md) | Fusing RRF with Reranked-RRF: 47/57 at k=5 (best at the time), ties RRF's own ceiling at wider k. |
| 5 | [`docs/05_structural_ceiling.md`](docs/05_structural_ceiling.md) | RRF/rerank/meta can never recover a chunk neither first-pass method finds. The exact 3-question ceiling, traced to 3 different root causes. |
| 6 | [`docs/06_hyde.md`](docs/06_hyde.md) | HyDE regresses (37/57, worst single method) — the anchoring risk confirmed directly, plus a new finding: HyDE's result is itself non-deterministic (5 runs: mean 35.6/57, range 33-37 — always below embedding's deterministic 38, but the margin varies). Its own k-sweep (37/45/45/49) doesn't reliably close the gap the way widening k did for RRF. |
| 7 | [`docs/07_composition_order.md`](docs/07_composition_order.md) | Rerank-then-fuse vs. fuse-then-rerank: order matters, especially at k=5 (44 vs 46-47). |
| 8 | [`docs/08_hyde_fusion.md`](docs/08_hyde_fusion.md) | Does max disagreement help fusion? Not automatically. A 4-way fusion saturates the structural ceiling exactly in 2 of 3 runs (54/57 at k=20, one run undershot to 52) — the typical, not guaranteed, outcome; a different pairing (Embedding + BM25-HyDE) reaches 48/57 at k=5, the current best. |
| 9 | [`docs/09_full_pipeline_reranking_meta.md`](docs/09_full_pipeline_reranking_meta.md) | Full-pipeline results for Reranked-RRF and Meta-RRF. Reranked-RRF has the best Context Relevance + perfect Groundedness of any method. Meta-RRF's retrieval is nearly as good but Groundedness drops — refines an earlier Phase 1 claim: an "I don't know" is only grounded when the excerpts genuinely lack the info. |
| 10 | [`docs/10_conclusion.md`](docs/10_conclusion.md) | **Start here.** The full ranked results table and 5 lessons that generalize beyond this specific document, pulled together across all 9 experiments above. |

## Still to come

- A full mechanism trace and k-sweep for the newly-found RRF(Embedding, BM25-HyDE)
  pairing (48/57 at k=5) — found late, not yet investigated as deeply as the others.
- Accounting properly for HyDE's non-determinism: every HyDE-involving number in
  [`docs/`](docs/) is one draw from a distribution, not a verified-stable result;
  multiple runs per configuration would give a real range instead of a point estimate
  (in progress — see [`docs/06_hyde.md`](docs/06_hyde.md) for results as they come in).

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
git clone https://github.com/floodmh123/RAG-pipeline-Exploration-and-Learning.git
cd "RAG-pipeline-Exploration-and-Learning/phase 2"

# install uv if you don't have it: https://docs.astral.sh/uv/getting-started/installation/
uv sync

echo "OPENAI_API_KEY=sk-placeholder" > .env   # no real key needed for this command

uv run python main.py --bm25
```

Expected output: `Saved to .../phase 2/eval/bm25_search_results.md. 44/57 hits.` — and
that file's content should be identical to the one already committed in this repo.

**`main.py --embedding` and `main.py --rrf` do not share this zero-cost property** —
both construct an `EmbeddingIndex`, which makes a real, billed OpenAI embeddings call
for every chunk and every query. Only `--bm25` is genuinely free of any API dependency.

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
uv run python main.py --embedding            # or --rrf, --meta, --hyde, --rrf-rerank, --rrf-hyde, --rrf-all-four
uv run python eval/run_full_eval.py --bm25   # retrieval + generation + RAG-Triad judging, 4 LLM calls/question (228 total)
```

For the embedding-only baseline's own commands, see
[`../phase 1/README.md`](../phase%201/README.md).
