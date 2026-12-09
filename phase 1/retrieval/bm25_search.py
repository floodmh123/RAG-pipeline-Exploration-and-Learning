from rank_bm25 import BM25Okapi


class BM25Index:
    def __init__(self, chunks: list[dict]):
        """chunks is the list chunk_pdf() returned - each a dict with at
        least a 'text' key.

        TODO:
        1. Store chunks (self.chunks = chunks), same as EmbeddingIndex does.
        2. BM25Okapi needs each document as a list of tokens, not a raw
           string - e.g. BM25Okapi([["the", "cat", "sat"], ["a", "dog", "ran"]]),
           not BM25Okapi(["the cat sat", "a dog ran"]). Figure out how to turn
           each chunk's text into a list of tokens, and build the tokenized
           corpus (one token list per chunk, same order as self.chunks).

           Think about this before just calling .split(): should "Transaction,"
           (with the comma) and "Transaction" count as the same token? Should
           "Ensign's" and "Ensign" be treated as related? A naive .split() on
           whitespace will NOT strip punctuation - decide whether that
           matters here and why.
        3. Build the index: self.bm25 = BM25Okapi(tokenized_corpus)
        """
        self.chunks = chunks
        # TODO: build tokenized_corpus from chunks, then self.bm25 = BM25Okapi(...)

    def search(self, query: str, k: int = 5) -> list[dict]:
        """Tokenizes the query the SAME WAY chunks were tokenized in
        __init__ (whatever tokenization choice you made there, mirror it
        here - BM25 can't match a token it's never seen spelled that way),
        scores every chunk via self.bm25.get_scores(...), and returns the
        top-k chunks (same dicts from self.chunks), best first.

        TODO:
        1. Tokenize query the same way as in __init__.
        2. scores = self.bm25.get_scores(tokenized_query)
        3. Get the indices of the top-k highest scores (numpy.argsort is one
           way - you already used this pattern in EmbeddingIndex).
        4. Return [self.chunks[i] for i in top_k_indices].
        """
        raise NotImplementedError
