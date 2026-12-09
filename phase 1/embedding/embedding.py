from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

MODEL = "text-embedding-3-small"


def embed_text(text: str) -> list[float]:
    """Embeds a single string, returns its embedding vector."""
    response = client.embeddings.create(model=MODEL, input=text)
    return response.data[0].embedding


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Embeds a list of strings in ONE API call (not a loop over
    embed_text() - OpenAI's embeddings endpoint accepts a list as `input`
    directly and returns one embedding per item). Returns one vector per
    input string, same order as texts.
    """
    response = client.embeddings.create(model=MODEL, input=texts)
    embeddings = []
    for d in response.data:
        embeddings.append(d.embedding)
    return embeddings
