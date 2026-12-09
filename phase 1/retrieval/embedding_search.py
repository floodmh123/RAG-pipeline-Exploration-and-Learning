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
        query_vector = numpy.array(embed_text(query))

        dot_products = self.vectors @ query_vector
        chunk_norms = numpy.linalg.norm(self.vectors, axis=1)
        query_norm = numpy.linalg.norm(query_vector)
        similarities = dot_products / (chunk_norms * query_norm)

        top_k_indices = numpy.argsort(similarities)[::-1][:k]
        return [self.chunks[i] for i in top_k_indices]
