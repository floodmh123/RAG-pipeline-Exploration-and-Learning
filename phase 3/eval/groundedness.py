"""
Claim-level groundedness judge - the Phase 3 replacement for judge.py's
holistic judge_groundedness(). Instead of asking "is this whole answer
grounded?" in one shot, this scores EACH claim separately against ONLY the
chunk(s) it specifically cited.

Why per-claim, and why restrict the judge to only the cited chunk(s):
- A holistic score can hide one hallucinated claim inside three good ones -
  the aggregate still looks fine.
- Showing the judge only the cited chunk(s) (not the full context) forces it
  to check whether the CITATION itself is correct, not just whether the
  claim is supported by SOMETHING somewhere in the document. A claim whose
  citation is wrong but whose content happens to be true elsewhere in the
  document should still fail here - that's a real generation bug (citing
  the wrong evidence), not a retrieval problem.

Aggregation: report BOTH min and mean across a question's claims (not just
one). min surfaces "one bad claim ruins the answer" (the failure mode the
original holistic score was hiding); mean rewards an answer that's mostly
right. Reporting both lets a reader see the difference instead of the
assistant silently picking one philosophy for them.
"""

from openai import OpenAI
from dotenv import load_dotenv
import json

from judge import _format_chunks

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"


def judge_claim_groundedness(claim_text: str, cited_chunks: list[dict]) -> dict:
    """Scores ONE claim against ONLY the chunk(s) it cited.

    Score on a 1-5 scale - write a system_prompt with an explicit, one-line
    definition for EVERY level (this is the fix for central-tendency bias
    the research turned up - don't leave any level only implied):

        1 = Contradicted - the cited chunk(s) say something that conflicts
            with the claim.
        2 = Unsupported - the cited chunk(s) don't contain this information
            at all.
        3 = Partially supported - the general idea is there, but the claim
            adds a specific detail (a number, a date, an entity) the
            chunk(s) don't actually state.
        4 = Supported with minor imprecision - correct, but phrased more
            strongly or specifically than the chunk(s) justify.
        5 = Fully supported - the cited chunk(s) directly and completely
            back this exact claim.

    """
    system_prompt = """You are judging GROUNDEDNESS of a single claim against ONLY the excerpt(s) it cited. Do not use any outside knowledge of the company, the industry, or SEC filings in general - judge strictly by what these specific excerpts say, not by what a "typical" document like this usually says or what seems plausible.

Score on a 1-5 scale:
1 = Contradicted - the excerpt(s) say something that conflicts with the claim.
2 = Unsupported - the excerpt(s) don't contain this information at all.
3 = Partially supported - the general idea is there, but the claim adds a specific detail (a number, a date, an entity) the excerpt(s) don't actually state.
4 = Supported with minor imprecision - correct, but phrased more strongly or specifically than the excerpt(s) justify.
5 = Fully supported - the excerpt(s) directly and completely back this exact claim.

Respond with JSON: {"reasoning": "<your reasoning first>", "score": <1-5>}."""

    user_prompt = (
        f"Claim: {claim_text}\n\nCited excerpt(s):\n{_format_chunks(cited_chunks)}"
    )

    max_retries = 1
    for attempt in range(max_retries + 1):
        response = client.chat.completions.create(
            model=MODEL,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        result = json.loads(response.choices[0].message.content)
        if "score" in result and "reasoning" in result:
            return result
        if attempt == max_retries:
            raise ValueError(
                f"Claim groundedness judge missing 'score'/'reasoning' after {max_retries + 1} attempt(s): {result!r}"
            )


def score_answer_groundedness(answer: dict, all_chunks: list[dict]) -> dict:
    """Aggregates per-claim scores for one generated answer into both a min
    and a mean groundedness score for the whole question.

    `answer` is whatever generate_answer() in Phase 3's generate.py now
    returns: {"claims": [{"text": ..., "cites": [1, 3]}, ...], "abstained": bool}.
    `all_chunks` is the full retrieved list generate_answer() was given, so
    a claim's 1-indexed "cites" can be resolved back to actual chunk dicts.

    Returns:
        {
            "per_claim": [{"text": ..., "score": 5, "reasoning": "..."}, ...],
            "min": 2,
            "mean": 3.67,
            "abstained": False,
        }

    If `answer["abstained"]` is True, there is nothing to verify - zero
    claims were made, so neither "fully supported" (5) nor "contradicted"
    (0) is meaningful. min and mean come back as None rather than a forced
    number, so a caller (full_report.py) knows to EXCLUDE this question from
    any numeric average instead of silently treating a non-answer as a good
    or bad one. Whether the abstention was actually justified is a separate
    question this function deliberately does not answer - that's
    retrieval_coverage.py's full_coverage, cross-referenced at report time.
    """
    if answer["abstained"]:
        return {
            "per_claim": [],
            "min": None,
            "mean": None,
            "abstained": True,
        }

    scored_claims = []
    for claim in answer["claims"]:
        cited_chunks = [all_chunks[i - 1] for i in claim["cites"]]
        judged = judge_claim_groundedness(claim["text"], cited_chunks)
        scored_claims.append(
            {
                "text": claim["text"],
                "score": judged["score"],
                "reasoning": judged["reasoning"],
            }
        )

    scores = [c["score"] for c in scored_claims]
    return {
        "per_claim": scored_claims,
        "min": min(scores),
        "mean": sum(scores) / len(scores),
        "abstained": False,
    }
