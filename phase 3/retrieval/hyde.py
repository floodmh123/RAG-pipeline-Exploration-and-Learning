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

import sys
from pathlib import Path

import numpy
from openai import OpenAI
from dotenv import load_dotenv

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "phase 1" / "embedding"))
from embedding import embed_text

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"

# Grounded in the original HyDE paper (Gao et al. 2022, "Precise Zero-Shot
# Dense Retrieval without Relevance Labels") and LangChain's practical
# adaptation of it. Two design choices come directly from that research,
# not guesswork:
# 1. The paper is explicit that the hypothetical document is NEVER meant
#    to be trusted or shown to anyone - it can and will contain fabricated
#    specifics. It exists only to be embedded. Telling the model this
#    directly removes any instinct to hedge or decline, which would
#    otherwise produce a vague passage with a weak, unhelpful embedding.
# 2. LangChain's own HyDE templates are matched to the TARGET CORPUS's
#    register (a scientific-paper-style template for a science corpus, a
#    financial-article-style template for a financial-QA corpus/FiQA) -
#    the fabricated passage needs to land near real corpus documents in
#    embedding space, which depends on matching style, not on being
#    factually correct. Our corpus is an SEC 8-K + press release, so the
#    prompt below asks specifically for that register, not a generic
#    "web search" style answer.
#
# NOT implemented here, a further refinement the paper actually
# recommends: generating several (N) hypothetical passages and averaging
# their embeddings, rather than betting on one generation's phrasing. Left
# as a documented possible improvement, not built, to keep this first
# version simple and directly testable before adding that complexity.
HYDE_SYSTEM_PROMPT = """You are drafting a short hypothetical passage in the style of a formal SEC Form 8-K filing or its accompanying press release - the kind of precise, declarative sentence a company's financial/legal disclosure would actually contain.

Given a question, write a brief passage that directly answers it, phrased as a confident statement of fact - never as a question, and never hedged with "I don't know," a disclaimer, or a request for more information.

You do not have access to the real filing, so the specific facts in your passage (names, dates, dollar amounts) may be entirely fabricated - that is expected and correct. This passage is never shown to anyone and is never treated as a real answer; it exists only to be used for a semantic search over the real document, so writing in a natural, filing-like register matters far more than any specific fact being accurate."""

# Phase 3 item #7's literature corpus needs its OWN register-matched prompt,
# not the SEC one above - the corpus-register-matching design principle
# documented above (LangChain's own templates vary by target corpus) means
# running HyDE on narrative prose with a "formal SEC filing" prompt would
# produce legal/financial-register passages that land nowhere near actual
# story prose in embedding space, confounding any HyDE-vs-narrative-text
# finding with "wrong prompt register" instead of a genuine result.
LITERATURE_HYDE_SYSTEM_PROMPT = """You are drafting a short hypothetical passage in the style of a 19th-century detective-fiction short story (Arthur Conan Doyle's prose) - first-person narration or dialogue, period-appropriate phrasing - the kind of passage that would actually appear in such a story.

Given a question, write a brief passage that directly answers it, phrased as a confident statement of fact or a line of dialogue/narration - never as a question, and never hedged with "I don't know," a disclaimer, or a request for more information.

You do not have access to the real story, so the specific facts in your passage (names, places, details) may be entirely fabricated - that is expected and correct. This passage is never shown to anyone and is never treated as a real answer; it exists only to be used for a semantic search over the real document, so writing in a natural, narrative-fiction register matters far more than any specific fact being accurate."""

_hypothetical_answer_cache: dict[tuple[str, str], str] = {}


def generate_hypothetical_answer(question: str, system_prompt: str = HYDE_SYSTEM_PROMPT) -> str:
    """Asks an LLM to write a plausible, hypothetical answer to `question` -
    NOT the real answer (it hasn't read the document), just a reasonable
    best guess at what an answer to this kind of question would look like,
    phrased in the target corpus's register (system_prompt - defaults to
    the SEC-filing prompt above; pass LITERATURE_HYDE_SYSTEM_PROMPT for the
    Speckled Band corpus, or any other corpus-matched prompt).

    Cached per (question, system_prompt) within this process - a k-value
    sweep that calls .search() at k=5/10/15/20 for the SAME question would
    otherwise regenerate an independent hypothetical answer each time, for
    no benefit: the fabricated passage doesn't depend on k at all, only the
    final truncation does. Caching turns 4 redundant generations into 1.
    """
    cache_key = (question, system_prompt)
    if cache_key in _hypothetical_answer_cache:
        return _hypothetical_answer_cache[cache_key]

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Question: {question}\n\nPassage:"},
        ],
    )
    answer = response.choices[0].message.content
    _hypothetical_answer_cache[cache_key] = answer
    return answer


class HydeIndex:
    def __init__(self, embedding_index, system_prompt: str = HYDE_SYSTEM_PROMPT):
        """embedding_index is an existing EmbeddingIndex (already built -
        its chunk vectors are precomputed and reused as-is here). Pass
        system_prompt=LITERATURE_HYDE_SYSTEM_PROMPT (or any corpus-matched
        prompt) when embedding_index wraps a different document - see
        generate_hypothetical_answer()'s docstring for why this matters.
        """
        self.embedding_index = embedding_index
        self.system_prompt = system_prompt

    def search(self, query: str, k: int = 5) -> list[dict]:
        hypothetical = generate_hypothetical_answer(query, self.system_prompt)
        query_vector = numpy.array(embed_text(hypothetical))
        return self.embedding_index.search_by_vector(query_vector, k)


class BM25HydeIndex:
    """HyDE applied to sparse retrieval instead of dense: generate the same
    kind of hypothetical answer, but feed its TEXT directly into
    BM25Index.search() (which already takes a raw string) instead of
    embedding it. Tests whether the question/answer phrasing mismatch that
    motivates HyDE for embeddings also helps - or also backfires via the
    same anchoring risk - for keyword-based retrieval.

    Each instance generates its own hypothetical answer independently of
    HydeIndex (a separate LLM call, a separate sample) rather than sharing
    one hypothetical between both - simpler to compose, at the cost of two
    LLM calls instead of one when both are fused together.
    """

    def __init__(self, bm25_index, system_prompt: str = HYDE_SYSTEM_PROMPT):
        self.bm25_index = bm25_index
        self.system_prompt = system_prompt

    def search(self, query: str, k: int = 5) -> list[dict]:
        hypothetical = generate_hypothetical_answer(query, self.system_prompt)
        return self.bm25_index.search(hypothetical, k)
