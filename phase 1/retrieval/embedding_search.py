import numpy

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "embedding"))
from embedding import embed_text, embed_texts


class EmbeddingIndex:
    def __init__(self, chunks: list[dict]):
        """chunks is the list chunk_pdf() returned - each a dict with at
        least a 'text' key. Embeds every chunk's text once here, so
        search() doesn't need to re-embed the corpus on every call.
        """
        self.chunks = chunks
        vectors = embed_texts([chunk["text"] for chunk in chunks])
        self.vectors = numpy.array(vectors)

    def search(self, query: str, k: int = 5) -> list[dict]:
        """Embeds the query, ranks self.chunks by cosine similarity to it,
        and returns the top-k chunks (same dicts passed into __init__),
        best first.
        """
        return self.search_by_vector(numpy.array(embed_text(query)), k)

    def search_by_vector(self, query_vector: numpy.ndarray, k: int = 5) -> list[dict]:
        """Same ranking as search(), but takes an already-computed query
        vector instead of embedding a question itself - lets a caller (e.g.
        Phase 2's HyDE) search these same precomputed chunk vectors with a
        DIFFERENT vector than this question's own embedding, without
        duplicating the cosine-similarity logic or re-embedding the corpus.
        """
        dot_products = self.vectors @ query_vector
        chunk_norms = numpy.linalg.norm(self.vectors, axis=1)
        query_norm = numpy.linalg.norm(query_vector)
        similarities = dot_products / (chunk_norms * query_norm)

        top_k_indices = numpy.argsort(similarities)[::-1][:k]
        return [self.chunks[i] for i in top_k_indices]
