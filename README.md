# RAG Pipeline — Exploration and Learning

A from-scratch, phase-by-phase build of a Retrieval-Augmented Generation (RAG) pipeline.
Each phase adds one real technique, motivated by a concrete, measured failure of the
previous phase — not by assumption. See each phase's own README for what it covers and
what it found.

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
  — 54/57 vs. embedding-only's 38/57 on the expanded 57-question golden set. Also
  includes a drag-and-drop pipeline builder for composing and running these techniques
  visually. See [`phase 2/docs/10_conclusion.md`](./phase%202/docs/10_conclusion.md) for
  the full write-up and the lessons that generalize beyond this specific corpus.
- `phase 3/` — *(planned)* Query routing and/or decomposition, motivated by Phase 2's
  own diagnosed failures: specific question types (temporal, aggregation, multi-hop)
  have specific, already-measured weaknesses that a single fixed retrieval pipeline
  can't address, however much that pipeline's components are fused or reranked.
