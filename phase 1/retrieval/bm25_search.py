import numpy
from rank_bm25 import BM25Okapi


def _tokenize(text: str) -> list[str]:
    """Lowercases, splits on whitespace, and strips leading/trailing
    punctuation from each token (not internal characters - so "4,538" and
    "78.7%" keep their internal digits/decimal point, and "Ensign's" stays
    one token distinct from "Ensign"). Uses isalnum(), not isalpha() - a
    digit is not "punctuation to strip," and this document is full of
    numeric tokens ("$600", "4,538", "78.7%") that isalpha() would
    misclassify as needing to be stripped away entirely.
    """
    tokens = []
    for raw_word in text.split(" "):
        word = raw_word.strip().lower()
        if not word:
            continue
        while word and not word[0].isalnum():
            word = word[1:]
        while word and not word[-1].isalnum():
            word = word[:-1]
        if word:
            tokens.append(word)
    return tokens


class BM25Index:
    def __init__(self, chunks: list[dict]):
        self.chunks = chunks
        tokenized_corpus = [_tokenize(chunk["text"]) for chunk in chunks]
        self.bm25 = BM25Okapi(tokenized_corpus)

    def search(self, query: str, k: int = 5) -> list[dict]:
        tokenized_query = _tokenize(query)
        scores = self.bm25.get_scores(tokenized_query)
        top_k_indices = numpy.argsort(scores)[::-1][:k]
        return [self.chunks[i] for i in top_k_indices]
