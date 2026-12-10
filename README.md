# RAG Pipeline — Exploration and Learning

A from-scratch, phase-by-phase build of a Retrieval-Augmented Generation (RAG) pipeline.
Each phase adds one real technique, motivated by a concrete, measured failure of the
previous phase — not by assumption. See each phase's own README for what it covers and
what it found.

**[Live eval results](https://floodmh123.github.io/RAG-pipeline-Exploration-and-Learning/)**
— a static page with the ranked k=5 bar chart, the k=20 structural-ceiling result, and
the full-pipeline judge table. (Static only — it has no backend and makes no API calls;
see [`docs/index.html`](./docs/index.html).)

## Phases

- [`phase 1/`](./phase%201) — Embedding-only (dense) retrieval. Baseline pipeline:
  LLM-driven PDF chunking, OpenAI embeddings, cosine-similarity search, and a hand-curated
  golden evaluation set. Measures and explains embedding search's specific blind spot
  (exact names/facts vs. topical similarity) — the motivation for Phase 2.
- [`phase 2/`](./phase%202) — Sparse retrieval (BM25), fusion (RRF, meta-RRF),
  cross-encoder reranking, HyDE, answer generation, and LLM-as-judge (the RAG Triad:
  Context Relevance, Groundedness, Answer Relevance). Reuses Phase 1's chunking, golden
  set, and eval infrastructure rather than duplicating it. Measured a hard, mechanical
  ceiling on how far pure fusion/reranking can go without a genuinely different query
  mechanism; a 4-way fusion including HyDE saturates that ceiling in most (not all) runs
  — 54/57 vs. embedding-only's 38/57 on the expanded 57-question golden set. See
  [`phase 2/docs/10_conclusion.md`](./phase%202/docs/10_conclusion.md) for the full
  write-up and the lessons that generalize beyond this specific corpus. Also includes the
  visual [pipeline builder](#pipeline-builder) described below.
- `phase 3/` — *(planned)* Query routing and/or decomposition, motivated by Phase 2's
  own diagnosed failures: specific question types (temporal, aggregation, multi-hop)
  have specific, already-measured weaknesses that a single fixed retrieval pipeline
  can't address, however much that pipeline's components are fused or reranked.

## Pipeline builder

A visual, drag-and-drop composer for Phase 2's retrieval techniques — instead of picking
a configuration via `main.py`'s CLI flags, build one on a canvas by connecting Query,
HyDE, Embedding/BM25 Search, Rerank, RRF, and Generator nodes, then run it across
k=5/10/15/20 against the full 57-question golden set. The backend doesn't reinterpret
the graph with new logic — it recursively constructs this project's existing classes, so
a graph edge becomes a real constructor call. This was verified directly: a
Query→Embedding/BM25→RRF→Generator graph reproduces an already-committed CLI result
exactly. The engine itself is verified correct; the drag-and-drop UI has not yet been
tested in a real browser. See
[`phase 2/PIPELINE_BUILDER.md`](./phase%202/PIPELINE_BUILDER.md) for the full node
rules, how to run it, and that caveat in detail.
