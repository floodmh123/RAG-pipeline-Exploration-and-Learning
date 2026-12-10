"""
HyDE (Hypothetical Document Embeddings): instead of embedding the bare
question, first ask an LLM to write a plausible, HYPOTHETICAL ANSWER to the
question, then embed that fabricated answer and search with it - not the
real question's embedding.

Why this might help: a question ("Who is the CEO?") and its real answer
("Barry Port is Ensign's CEO.") have very different surface form and
register, but a fabricated answer-shaped piece of text and the chunk that
actually contains the real answer are much more likely to land close
together in embedding space than a question and an answer-bearing chunk
do - closing the question/answer style mismatch that makes plain embedding
search miss cases like the CEO question (see Phase 1's README).

The documented risk (Phase 1's README, "Candidate directions for Phase 2"):
the hypothetical answer reflects the LLM's zero-shot PRIOR about what this
kind of answer usually looks like. For a question whose real answer
contradicts the common pattern - every trap and false_premise question in
this golden set, by construction - the hypothetical answer is likely to
reproduce the WRONG, more-common narrative (e.g. assuming a described
acquisition has already closed, when it hasn't) and anchor retrieval to
that wrong narrative. This is a real, specific risk to test empirically on
THIS golden set, not a hypothetical concern to wave away - which is
exactly why we're building and measuring it, not just discussing it again.

Reuses EmbeddingIndex's precomputed chunk vectors via search_by_vector() -
HyDE only changes how the QUERY side gets embedded, never the chunk side,
so there is no reason to re-embed the corpus.
"""

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"


def generate_hypothetical_answer(question: str) -> str:
    """Asks an LLM to write a plausible, hypothetical answer to `question` -
    NOT the real answer (it hasn't read the document), just a reasonable
    best guess at what an answer to this kind of question would look like,
    phrased the way an answer (not a question) would be phrased.

    TODO: write the prompt. Think about:
    - This should NOT look up or guess at actual facts from the real
      document - it has no access to it. It's writing what a plausible
      SEC-filing-style answer would read like, in general, for this
      question - style/form, not specific correct facts.
    - Should it be instructed to hedge, or to commit confidently to a
      specific-sounding claim? (Think about which produces a vector
      closer to how a real, confident SEC filing clause reads - and also
      which one is more likely to anchor to the "common pattern" risk
      described above.)
    - Call client.chat.completions.create(model=MODEL, messages=[...]),
      return response.choices[0].message.content.
    """
    raise NotImplementedError


class HydeIndex:
    def __init__(self, embedding_index):
        """embedding_index is an existing EmbeddingIndex (already built -
        its chunk vectors are precomputed and reused as-is here).

        TODO: store embedding_index on self.
        """
        raise NotImplementedError

    def search(self, query: str, k: int = 5) -> list[dict]:
        """
        TODO:
        1. hypothetical = generate_hypothetical_answer(query)
        2. Embed the HYPOTHETICAL ANSWER (not query) - you'll need
           embed_text() from embedding/embedding.py; check how
           embedding_search.py imports it (relative to ITS OWN file
           location, via sys.path) for the pattern to follow here.
        3. Call self.embedding_index.search_by_vector(that_vector, k) and
           return its result directly.
        """
        raise NotImplementedError
