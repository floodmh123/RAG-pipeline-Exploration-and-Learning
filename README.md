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
