"""
Cross-encoder reranking - a second stage over an existing retriever's wide
candidate pool, not a retrieval method on its own.

Recall the bi-encoder vs. cross-encoder distinction from Phase 1's README:
EmbeddingIndex encodes the query and each chunk INDEPENDENTLY into vectors,
then compares them by cosine similarity - which is why it learns "topic
match" rather than "answer match" (neither side ever sees the other while
being encoded). A cross-encoder instead takes the query and a candidate
chunk TOGETHER, as one input, and lets the model attend across both at
once - so it can directly judge "does this specific chunk answer this
specific question," the exact distinction a bi-encoder structurally can't
make.

The cost of that is why this can only be a SECOND stage: a cross-encoder
has to run one full forward pass per (query, chunk) pair, so scoring every
chunk in the corpus for every query is far too slow. The standard pattern
(and the one used here) is: let a cheap first-pass retriever (embedding,
BM25, RRF - literally anything exposing .search(query, k)) return a WIDE
candidate pool, then only run the expensive cross-encoder over that much
smaller set, then keep the final, narrower top-k after reranking.

Model: cross-encoder/ms-marco-MiniLM-L-6-v2 (via sentence-transformers'
CrossEncoder) - a real cross-encoder, not an LLM prompted to rate
relevance, so it's doing the same architectural thing described above
rather than a different (also defensible, but different) approach.

candidate_k defaults to 30, not 20: this project's own sweeps only ever
test k up to 20 (see eval/retrieval_sweep.py's K_VALUES), so a candidate
pool of exactly 20 meant reranking at k=20 could never actually CULL a
candidate - every one of the 20 fetched chunks was kept regardless of its
cross-encoder score, making that row of every k=20 comparison measure
"does reordering the same fixed set change which ones are in it" (never,
by construction) instead of "does reranking surface better chunks than the
first-pass retriever would have kept." candidate_k=30 keeps a real 10-chunk
margin to cull from at every k this project measures.
"""

from sentence_transformers import CrossEncoder

MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"


class RerankedIndex:
    """Wraps any existing index - anything exposing .search(query, k) - and
    reranks its results with a cross-encoder. Implements .search(query, k)
    itself, so it drops into generate_report()/generate_full_report() just
    like EmbeddingIndex, BM25Index, or RRFIndex alone - and since it wraps
    ANY underlying index, you could even rerank RRFIndex's output, not just
    a single first-pass method.
    """

    def __init__(self, base_index, candidate_k: int = 30, model_name: str = MODEL_NAME):
        self.base_index = base_index
        self.candidate_k = candidate_k
        self.model = CrossEncoder(model_name)

    def search(self, query: str, k: int = 5) -> list[dict]:
        """
        TODO:
        1. Get a WIDE candidate pool from the wrapped retriever:
           candidates = self.base_index.search(query, k=self.candidate_k)
        2. Build the (query, chunk_text) pairs CrossEncoder.predict() wants
           - look at its docstring/signature: what shape of input does it
           expect (a list of what), and what does it return (one score per
           pair? higher = more or less relevant)?
        3. Score all candidates in ONE predict() call (not one call per
           candidate - same batching principle as embed_texts() earlier in
           this project: one call over a list beats a loop of single calls).
        4. Sort candidates by their cross-encoder score, descending - NOT
           by whatever order base_index.search() originally returned them
           in; that ordering is exactly what you're replacing.
        5. Return only the first k chunks of the reranked order.
        """
        candidates = self.base_index.search(query, k=self.candidate_k)
        pairs = []
        for chunk in candidates:
            pairs.append((query, chunk["text"]))
        final_scores = self.model.predict(pairs)
        final_rank = sorted(
            range(0, len(final_scores)), key=lambda i: final_scores[i], reverse=True
        )
        final_result = []
        for i in final_rank:
            final_result.append(candidates[i])
        return final_result[:k]
