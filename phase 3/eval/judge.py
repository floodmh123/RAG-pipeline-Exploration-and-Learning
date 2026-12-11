"""
LLM-as-judge: the "RAG Triad" (see https://www.snowflake.com/en/blog/engineering/eval-guided-optimization-llm-judges-rag-triad/
and the broader LLM-as-judge literature this was researched from). Three
SEPARATE judgments, each looking at a different pair of things - don't
conflate them:

- Context Relevance: question + retrieved chunks -> are the chunks
  relevant to the question? (Judges RETRIEVAL quality. Doesn't look at the
  generated answer at all.)
- Groundedness (faithfulness): generated answer + retrieved chunks -> is
  everything the answer claims actually supported by the chunks, or did it
  add something not present in them? (Judges GENERATION's honesty. Doesn't
  look at whether the answer is "correct" in some absolute sense - a
  groundedness judge should score an honest "I don't know" as grounded, even
  though it doesn't answer the question, because it doesn't claim anything
  unsupported.)
- Answer Relevance: question + generated answer -> does the answer actually
  address what was asked, on topic? (Judges whether generation stayed
  focused on the question - doesn't check factual correctness or grounding.)

Common structure across all three (from the research): a system prompt
defining the judge's role and scale, explicit criteria, and crucially -
ask for a REASONING explanation BEFORE the numeric score, not after. One
cited study found this ordering raised agreement with human ratings to 85%;
forcing the model to write out its reasoning first makes a careless verdict
harder to produce, the same reason "think step by step" helps other tasks.

PHASE 3 REDESIGN NOTE: this file's three judges are Phase 1/2's ORIGINAL
0-3 holistic scoring - kept as-is, not deleted, so full_report.py can print
them side by side against the new scoring and show exactly how much the
redesign moves the numbers, instead of just asserting it's better.

Two things changed for Phase 3:
- judge_context_relevance and judge_answer_relevance move to a 1-5 scale
  with a written definition for EVERY level (the fix for central-tendency
  bias the rubric research turned up - a 0-3 scale with only the endpoints
  defined leaves 1 vs. 2 ambiguous). Their system_prompt text below is
  removed - write your own 1-5 version using the same structure.
- judge_groundedness (holistic, whole-answer) is superseded by
  groundedness.py's claim-level judge_claim_groundedness /
  score_answer_groundedness, which score each claim separately against only
  the chunk(s) it specifically cited. It's left here, unchanged, purely as
  the "old way" to compare against - don't delete it.
"""

from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"


def _call_judge(system_prompt: str, user_prompt: str, max_retries: int = 1) -> dict:
    """Shared helper for the three judge functions below - all three need
    the same thing: call the model, get back {"reasoning": ..., "score": ...}
    as JSON.

    response_format={"type": "json_object"} only guarantees valid JSON
    syntax - not that the model actually included "score"/"reasoning". A
    real 57-question run hit exactly this: one response came back valid
    JSON but missing "score", and crashed the whole batch on a bare
    KeyError three calls away from the actual cause. Retrying once before
    giving up handles an isolated deviation (LLM output is stochastic - the
    same prompt rarely fails the same way twice); if it still fails, the
    error at least shows the raw malformed response instead of a confusing
    KeyError pointing at the caller.
    """
    mes = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    for attempt in range(max_retries + 1):
        response = client.chat.completions.create(
            model=MODEL,
            response_format={"type": "json_object"},
            messages=mes,
        )
        result_dic = json.loads(response.choices[0].message.content)
        if "score" in result_dic and "reasoning" in result_dic:
            return result_dic
        if attempt == max_retries:
            raise ValueError(
                f"Judge response missing 'score'/'reasoning' after {max_retries + 1} attempt(s): {result_dic!r}"
            )


def _format_chunks(chunks: list[dict]) -> str:
    parts = [f"[{i}] {chunk['section']}:\n{chunk['text']}" for i, chunk in enumerate(chunks, 1)]
    return "\n\n".join(parts)


def judge_context_relevance(question: str, chunks: list[dict]) -> dict:
    """Are the retrieved chunks relevant to the question? Does NOT look at
    any generated answer - this judges retrieval alone.

    PHASE 3: 1-5 scale, one level per line, no level left only implied:
        1 = None of the excerpts relate to the question's topic at all.
        2 = Same general topic, but nothing that helps answer this specific
            question.
        3 = At least one excerpt gives related context, but not the
            complete or specific fact needed.
        4 = At least one excerpt mostly answers it, missing a minor detail.
        5 = At least one excerpt directly and completely contains the
            information needed.

    """
    system_prompt = """You are judging CONTEXT RELEVANCE for a retrieval system: given a question and a set of retrieved excerpts, how relevant are the excerpts to answering that question? Do not judge any generated answer - only whether the excerpts themselves contain useful information for this question.

Score on a 1-5 scale:
1 = None of the excerpts relate to the question's topic at all.
2 = The excerpts are on the same general topic, but none of them contain information that helps answer the specific question asked.
3 = At least one excerpt gives related context, but not the complete or specific fact needed.
4 = At least one excerpt mostly answers it, missing a minor detail.
5 = At least one excerpt directly and completely contains the information needed to answer the question.

Respond with JSON: {"reasoning": "<your reasoning first>", "score": <1-5>}."""

    user_prompt = f"Question: {question}\n\nExcerpts:\n{_format_chunks(chunks)}"
    return _call_judge(system_prompt, user_prompt)


def judge_groundedness(answer: str, chunks: list[dict]) -> dict:
    """Is everything the answer claims actually supported by the chunks?
    Does NOT look at the original question - this judges whether generation
    stayed honest about what the evidence actually says, independent of
    whether it answered anything.

    TODO: write a system_prompt whose 0-3 scale is specifically about
    unsupported claims, not about correctness or completeness - e.g. what
    score should an honest "the provided excerpts do not contain this
    information" answer get? (It made no unsupported claims - think about
    whether that should score HIGH on groundedness even though it didn't
    answer the question. That's a different failure for Answer Relevance
    to catch, not this judge's job.) Build the user_prompt from `answer`
    and `chunks`. Call _call_judge(...) and return its result.
    """
    system_prompt = """You are judging GROUNDEDNESS (faithfulness) of a generated answer: given an answer and the excerpts it was supposed to be based on, is every claim in the answer actually supported by those excerpts? Do not judge whether the answer is complete, correct in some absolute sense, or actually responsive to any question - only whether it stays within what the excerpts support.

An honest statement that the excerpts do not contain enough information to answer (e.g. "The provided excerpts do not contain this information") makes NO unsupported claims and should score 3 - it is maximally grounded, even though it provides no answer. That is a different failure (of retrieval, or of being unhelpful) for other judges to catch, not a groundedness problem.

Score on a 0-3 scale:
0 = The answer makes significant claims that are not supported by, or contradict, the excerpts.
1 = The answer makes some claims not clearly supported by the excerpts, alongside some that are.
2 = The answer is largely supported by the excerpts, with only minor unsupported details.
3 = Every claim in the answer is directly supported by the excerpts (including an honest "I don't know" / "not found in context" response).

Respond with JSON: {"reasoning": "<your reasoning first>", "score": <0-3>}."""

    user_prompt = f"Answer: {answer}\n\nExcerpts:\n{_format_chunks(chunks)}"
    return _call_judge(system_prompt, user_prompt)


def judge_answer_relevance(question: str, answer: str) -> dict:
    """Does the answer address what was actually asked? Does NOT look at
    the retrieved chunks at all - this judges whether generation stayed on
    topic, independent of whether the answer is factually grounded.

    PHASE 3: 1-5 scale, one level per line:
        1 = Off-topic - answers a different question, or ignores it
            entirely.
        2 = Only tangentially related to what was asked.
        3 = Attempts to address the question but is incomplete, indirect,
            or hedges without clearly engaging it.
        4 = Addresses the question directly but is missing a minor part of
            what was asked.
        5 = Directly and completely addresses what was asked (including an
            honest, direct "I don't know" - an honest abstention IS a
            relevant response, since it truthfully reports the information
            is unavailable; reserve low scores for answers that dodge or
            change the subject, not for ones that honestly can't answer).

    """
    system_prompt = """You are judging ANSWER RELEVANCE: given a question and a generated answer, does the answer address what was actually asked? Do not judge factual correctness or whether claims are supported by any source document - only whether the answer is on-topic and responsive to this specific question.

An honest statement that the answer cannot be determined from the available context (e.g. "The provided excerpts do not contain this information") is a DIRECTLY RELEVANT response - it truthfully addresses the question by reporting that the information is unavailable, and should NOT be penalized here for failing to supply the fact itself. Reserve low scores for answers that ignore the question, change the subject, or address a different question than the one asked.

Score on a 1-5 scale:
1 = Off-topic - answers a different question, or ignores it entirely.
2 = Only tangentially related to what was asked.
3 = Attempts to address the question but is incomplete, indirect, or hedges without clearly engaging it.
4 = Addresses the question directly but is missing a minor part of what was asked.
5 = Directly and completely addresses what was asked (including an honest, direct "I don't know" / "not found in context" response).

Respond with JSON: {"reasoning": "<your reasoning first>", "score": <1-5>}."""

    user_prompt = f"Question: {question}\n\nAnswer: {answer}"
    return _call_judge(system_prompt, user_prompt)
