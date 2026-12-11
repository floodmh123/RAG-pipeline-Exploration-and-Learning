import json

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"

SYSTEM_PROMPT = """You are answering questions about a single source document, using ONLY the excerpts provided below - not any outside knowledge you may have about the company, the industry, or SEC filings in general.

Pay close attention to tense and qualifying language such as "expected to," "anticipated," "will," or "subject to closing" - these often signal that an event has NOT yet happened, even if it is described in detail. Do not assume a described event has already occurred unless the text states that explicitly.

Instead of writing free prose, decompose your answer into a list of CLAIMS. Each claim is one self-contained statement - it must make sense read entirely on its own, out of order, next to the others (no dangling pronouns like "it" or "this" referring back to a previous claim). A claim that bundles two separate facts together must be split into two claims instead, so each one can be checked against its own evidence independently.

Each claim has a "cites" list: the excerpt number(s) (matching the [1] [2] [3] numbering below) that THIS SPECIFIC claim relies on. Only cite an excerpt you actually used to derive this claim - never cite an excerpt out of habit, or because it seems related, if the claim's content doesn't actually come from it. A wrong or padded citation will be checked separately and counted as a failure, even if the claim's content happens to be true.

If the provided excerpts do not contain enough information to answer the question, do not guess or fill the gap with outside knowledge. Instead, set "abstained" to true and return an empty claims list. If "abstained" is false, claims must contain at least one entry - a real answer always has at least one claim behind it.

Respond with JSON in exactly this shape:
{
  "claims": [
    {"text": "The Bridge Facility is $50 million.", "cites": [2]},
    {"text": "It was arranged with Truist Bank.", "cites": [2, 5]}
  ],
  "abstained": false
}

If you must abstain:
{"claims": [], "abstained": true}"""


def generate_answer(question: str, chunks: list[dict]) -> dict:
    """Generates an answer to `question` using ONLY the given chunks as
    evidence. Retrieval has already happened before this is called - chunks
    is whatever EmbeddingIndex/BM25Index/etc. returned.

    Returns a dict (not a plain string anymore - this is the Phase 3 format
    change):
        {
            "claims": [{"text": "...", "cites": [1, 3]}, ...],
            "abstained": False,
        }
    `cites` indices are 1-based and match the [1] [2] [3] numbering in
    context_parts below - so a caller can resolve a claim's cites straight
    back into `chunks[i - 1]` without renumbering anything.
    """
    context_parts = []
    for i, chunk in enumerate(chunks, 1):
        context_parts.append(f"[{i}] {chunk['section']}:\n{chunk['text']}")
    all_context = "\n\n".join(context_parts)

    user_prompt = f"Context:\n{all_context}\n\nQuestion: {question}"

    def _is_valid(answer: dict) -> bool:
        if "claims" not in answer or "abstained" not in answer:
            return False
        if not answer["abstained"] and len(answer["claims"]) == 0:
            return False
        for claim in answer["claims"]:
            if "text" not in claim or "cites" not in claim:
                return False
            if len(claim["cites"]) == 0:
                return False
            if not all(1 <= i <= len(chunks) for i in claim["cites"]):
                return False
        return True

    max_retries = 1
    for attempt in range(max_retries + 1):
        response = client.chat.completions.create(
            model=MODEL,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        )
        answer = json.loads(response.choices[0].message.content)
        if _is_valid(answer):
            return answer
        if attempt == max_retries:
            raise ValueError(
                f"generate_answer produced an invalid shape after {max_retries + 1} attempt(s) "
                f"(missing keys, empty non-abstained claims, a claim with no citations, "
                f"or an out-of-range cite): {answer!r}"
            )
