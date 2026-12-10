"""
Reciprocal Rank Fusion (RRF): combines several already-ranked result lists
into one fused ranking, using only each item's RANK in each list - not the
underlying retrievers' raw scores, which aren't comparable across methods
(BM25's scores and cosine similarity live on completely different scales,
so averaging them directly would be meaningless; rank position is the one
thing every ranked list has in common).

score(chunk) = sum over every list that contains it of 1 / (rrf_k + rank)

A chunk that ranks highly in several lists accumulates a high score even if
no single list ranked it #1; a chunk only one method found at all still
contributes something, but far less than one multiple methods agree on.
rrf_k (default 60, the constant used in the original RRF paper) softens the
difference between e.g. rank 1 and rank 2 - without it, rank 1 vs. rank 2
would look like a 2x score difference (1/1 vs 1/2), which overstates how
much more confident "first" really is than "second."
"""


def reciprocal_rank_fusion(
    ranked_lists: list[list[dict]], rrf_k: int = 60
) -> list[dict]:
    """Each ranked_list is a list of chunk dicts, already sorted best-first
    (e.g. what EmbeddingIndex.search() or BM25Index.search() returns).
    Returns one fused list, every chunk that appeared in at least one input
    list, sorted best-first by its combined RRF score.
    """
    lookup_chunks = {}
    chunk_score = {}
    for lst in ranked_lists:
        rank = 1
        for chunk in lst:
            key = chunk["text"]
            lookup_chunks[key] = chunk
            chunk_score[key] = chunk_score.get(key, 0) + 1 / (rrf_k + rank)
            rank += 1
    final_rank = sorted(
        chunk_score.keys(), key=lambda key: chunk_score[key], reverse=True
    )
    return [lookup_chunks[key] for key in final_rank]


class RRFIndex:
    """Wraps two (or more) existing retrieval indices - anything exposing
    .search(query, k) - and fuses their rankings via RRF. Implements the
    same .search(query, k) interface itself, so it drops into
    generate_report()/generate_full_report() exactly like EmbeddingIndex or
    BM25Index alone.
    """

    def __init__(self, indices: list, candidate_k: int = 20, rrf_k: int = 60):
        self.indices = indices
        self.candidate_k = candidate_k
        self.rrf_k = rrf_k

    def search(self, query: str, k: int = 5) -> list[dict]:
        ranked_lists = [
            index.search(query, k=self.candidate_k) for index in self.indices
        ]
        fused = reciprocal_rank_fusion(ranked_lists, rrf_k=self.rrf_k)
        return fused[:k]
