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
- [`phase 2/`](./phase%202) — *(in progress)* Sparse retrieval (BM25), answer generation,
  and LLM-as-judge (the RAG Triad: Context Relevance, Groundedness, Answer Relevance).
  Reuses Phase 1's chunking, golden set, and eval infrastructure rather than duplicating
  it. BM25 outperforms embedding-only retrieval (44/57 vs. 38/57 on the expanded golden
  set) and specifically fixes false-premise questions embedding search struggled with.
  HyDE and cross-encoder reranking are planned next.
