from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"

SYSTEM_PROMPT = """You are answering questions about a single source document, using ONLY the excerpts provided below - not any outside knowledge you may have about the company, the industry, or SEC filings in general.

If the provided excerpts do not contain enough information to answer the question, say so clearly ("The provided excerpts do not contain this information") rather than guessing or filling the gap with outside knowledge.

Pay close attention to tense and qualifying language such as "expected to," "anticipated," "will," or "subject to closing" - these often signal that an event has NOT yet happened, even if it is described in detail. Do not assume a described event has already occurred unless the text states that explicitly.

When you do answer, cite which excerpt number(s) your answer is based on."""


def generate_answer(question: str, chunks: list[dict]) -> str:
    """Generates an answer to `question` using ONLY the given chunks as
    evidence. Retrieval has already happened before this is called - chunks
    is whatever EmbeddingIndex/BM25Index/etc. returned.
    """
    context_parts = []
    for i, chunk in enumerate(chunks, 1):
        context_parts.append(f"[{i}] {chunk['section']}:\n{chunk['text']}")
    all_context = "\n\n".join(context_parts)

    user_prompt = f"Context:\n{all_context}\n\nQuestion: {question}"

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )
    return response.choices[0].message.content
