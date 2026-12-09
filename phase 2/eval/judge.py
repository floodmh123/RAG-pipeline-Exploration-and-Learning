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
"""

from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"


def _call_judge(system_prompt: str, user_prompt: str) -> dict:
    """Shared helper for the three judge functions below - all three need
    the same thing: call the model, get back {"reasoning": ..., "score": ...}
    as JSON.

    TODO:
    1. Write the messages list (system + user), call
       client.chat.completions.create(...). Pass
       response_format={"type": "json_object"} so the model is constrained
       to return valid JSON (you don't need to do your own ```json fence
       stripping like chunking.py does - this is a cleaner, newer mechanism
       for the same problem you already hit once there).
    2. Your system_prompt needs to actually ask for JSON with specific keys
       ("reasoning" and "score") - response_format alone doesn't tell the
       model WHAT shape of JSON to produce, only that it must be valid JSON.
    3. Parse response.choices[0].message.content with json.loads() and
       return the resulting dict.
    """
    mes = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
    response = client.chat.completions.create(
        model=MODEL,
        response_format={"type": "json_object"},
        messages=mes,
    )
    result_dic = json.loads(response.choices[0].message.content)
    return result_dic


def _format_chunks(chunks: list[dict]) -> str:
    parts = [f"[{i}] {chunk['section']}:\n{chunk['text']}" for i, chunk in enumerate(chunks, 1)]
    return "\n\n".join(parts)


def judge_context_relevance(question: str, chunks: list[dict]) -> dict:
    """Are the retrieved chunks relevant to the question? Does NOT look at
    any generated answer - this judges retrieval alone.

    TODO: write a system_prompt that:
    - Explains the task: given a question and a set of retrieved excerpts,
      judge how relevant the excerpts are to answering the question.
    - Gives a concrete 0-3 scale with a one-line definition for each score
      (e.g. 0 = none of the excerpts relate to the question at all; 3 = the
      excerpts directly and completely contain the information needed).
      Think about where 1 and 2 should fall - what's the difference between
      "somewhat related but doesn't answer it" and "partially answers it"?
    - Asks for "reasoning" before "score" in the output JSON.
    Build the user_prompt from `question` and `chunks` (reuse the same
    excerpt-numbering idea from generate.py's context_parts, since a judge
    needs to see the chunks laid out just as clearly as the generator did).
    Call _call_judge(system_prompt, user_prompt) and return its result.
    """
    system_prompt = """You are judging CONTEXT RELEVANCE for a retrieval system: given a question and a set of retrieved excerpts, how relevant are the excerpts to answering that question? Do not judge any generated answer - only whether the excerpts themselves contain useful information for this question.

Score on a 0-3 scale:
0 = None of the excerpts relate to the question's topic at all.
1 = The excerpts are on the same general topic, but none of them contain information that helps answer the specific question asked.
2 = At least one excerpt contains information that partially addresses the question (e.g. related context, but not the complete or specific fact needed).
3 = At least one excerpt directly and completely contains the information needed to answer the question.

Respond with JSON: {"reasoning": "<your reasoning first>", "score": <0-3>}."""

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

    TODO: write a system_prompt whose 0-3 scale is about on-topic-ness, not
    correctness or grounding - e.g. an answer that's wrong but clearly
    attempting to address the actual question scores differently than an
    answer that's technically true but non-responsive/evasive. Build the
    user_prompt from `question` and `answer`. Call _call_judge(...) and
    return its result.
    """
    system_prompt = """You are judging ANSWER RELEVANCE: given a question and a generated answer, does the answer address what was actually asked? Do not judge factual correctness or whether claims are supported by any source document - only whether the answer is on-topic and responsive to this specific question.

An honest statement that the answer cannot be determined from the available context (e.g. "The provided excerpts do not contain this information") is a DIRECTLY RELEVANT response - it truthfully addresses the question by reporting that the information is unavailable, and should NOT be penalized here for failing to supply the fact itself. Reserve low scores for answers that ignore the question, change the subject, or address a different question than the one asked.

Score on a 0-3 scale:
0 = The answer does not address the question at all - off-topic or answering a different question.
1 = The answer is only tangentially related to what was asked.
2 = The answer attempts to address the question but is incomplete, indirect, or hedges without clearly engaging the actual question.
3 = The answer directly and clearly addresses what was asked (including an honest, direct "I don't know" / "not found in context" response).

Respond with JSON: {"reasoning": "<your reasoning first>", "score": <0-3>}."""

    user_prompt = f"Question: {question}\n\nAnswer: {answer}"
    return _call_judge(system_prompt, user_prompt)
