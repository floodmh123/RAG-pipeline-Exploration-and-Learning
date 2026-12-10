"""
Pipeline builder execution engine.

Validates a user-composed node graph (query / HyDE / embedding / bm25 /
rrf / rerank / generator) and executes it. Reuses every existing retrieval
class in this project UNMODIFIED (EmbeddingIndex, BM25Index, RRFIndex,
RerankedIndex) by recursively constructing them to mirror the graph's own
structure - a graph edge "A -> B" becomes "B's constructor is handed A's
constructed object." The only genuinely new piece is TransformedSearchIndex,
a thin wrapper that lets an Embedding/BM25 node search using a transformed
query string (identity for a direct Query input, or
generate_hypothetical_answer() for a HyDE input) - this is what makes "HyDE
then Embedding Search" work as two separate graph nodes, even though our
existing HydeIndex class normally does both steps combined in one class.

Node type rules (mirrors exactly what was specified when this was designed):
- query: 0 inputs, any number of query nodes allowed.
- hyde: exactly 1 input, from a query node only.
- embedding / bm25: exactly 1 input, from a query or hyde node.
- rerank: exactly 1 input, from embedding/bm25/rrf/rerank.
- rrf: 1+ inputs, each from embedding/bm25/rrf/rerank.
- generator: exactly 1 input, from embedding/bm25/rrf/rerank. Exactly ONE
  generator node is required in the whole graph.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent.parent
PHASE1 = ROOT / "phase 1"
PHASE2 = ROOT / "phase 2"

sys.path.insert(0, str(PHASE1 / "ingestion"))
sys.path.insert(0, str(PHASE1 / "retrieval"))
sys.path.insert(0, str(PHASE1 / "eval"))
sys.path.insert(0, str(PHASE2 / "retrieval"))
sys.path.insert(0, str(PHASE2 / "generation"))

from chunking import chunk_pdf
from embedding_search import EmbeddingIndex
from bm25_search import BM25Index
from rrf import RRFIndex
from rerank import RerankedIndex
from hyde import generate_hypothetical_answer
from golden_set import GOLDEN_SET
from generate import generate_answer

ALLOWED_INPUTS = {
    "query": set(),
    "hyde": {"query"},
    "embedding": {"query", "hyde"},
    "bm25": {"query", "hyde"},
    "rerank": {"embedding", "bm25", "rrf", "rerank"},
    "rrf": {"embedding", "bm25", "rrf", "rerank"},
    "generator": {"embedding", "bm25", "rrf", "rerank"},
}

MIN_INPUTS = {"query": 0, "hyde": 1, "embedding": 1, "bm25": 1, "rerank": 1, "rrf": 1, "generator": 1}
MAX_INPUTS = {"query": 0, "hyde": 1, "embedding": 1, "bm25": 1, "rerank": 1, "rrf": None, "generator": 1}


def validate_graph(nodes: list[dict], edges: list[dict]) -> list[str]:
    errors = []
    node_by_id = {n["id"]: n for n in nodes}

    incoming = {n["id"]: [] for n in nodes}
    outgoing = {n["id"]: [] for n in nodes}
    for e in edges:
        if e["source"] not in node_by_id or e["target"] not in node_by_id:
            errors.append(f"Edge references an unknown node: {e}")
            continue
        incoming[e["target"]].append(e["source"])
        outgoing[e["source"]].append(e["target"])

    generator_ids = [n["id"] for n in nodes if n["type"] == "generator"]
    if len(generator_ids) != 1:
        errors.append(f"Exactly one Generator node is required - found {len(generator_ids)}.")

    for n in nodes:
        t = n["type"]
        ins = incoming[n["id"]]
        min_in, max_in = MIN_INPUTS[t], MAX_INPUTS[t]
        if len(ins) < min_in:
            errors.append(f"{t} node {n['id']} needs at least {min_in} input(s), has {len(ins)}.")
        if max_in is not None and len(ins) > max_in:
            errors.append(f"{t} node {n['id']} allows at most {max_in} input(s), has {len(ins)}.")
        allowed = ALLOWED_INPUTS[t]
        for src_id in ins:
            src_type = node_by_id[src_id]["type"]
            if src_type not in allowed:
                errors.append(f"{t} node {n['id']} cannot take input from a {src_type} node ({src_id}).")

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {n["id"]: WHITE for n in nodes}

    def dfs(node_id):
        color[node_id] = GRAY
        for nxt in outgoing[node_id]:
            if color[nxt] == GRAY:
                errors.append("Graph contains a cycle.")
                return
            if color[nxt] == WHITE:
                dfs(nxt)
        color[node_id] = BLACK

    for n in nodes:
        if color[n["id"]] == WHITE:
            dfs(n["id"])

    return errors


class TransformedSearchIndex:
    """Wraps an EmbeddingIndex or BM25Index so the text it searches with is
    transformed first - identity for a plain Query upstream, or
    generate_hypothetical_answer() for a HyDE upstream.
    """

    def __init__(self, base_index, transform):
        self.base_index = base_index
        self.transform = transform

    def search(self, query: str, k: int = 5) -> list[dict]:
        return self.base_index.search(self.transform(query), k)


def _build_node_object(node_id, node_by_id, incoming, resources):
    node = node_by_id[node_id]
    t = node["type"]

    if t in ("embedding", "bm25"):
        upstream_id = incoming[node_id][0]
        upstream_type = node_by_id[upstream_id]["type"]
        transform = (lambda q: q) if upstream_type == "query" else generate_hypothetical_answer
        base = resources["embedding"] if t == "embedding" else resources["bm25"]
        return TransformedSearchIndex(base, transform)

    if t == "rerank":
        upstream_id = incoming[node_id][0]
        upstream_obj = _build_node_object(upstream_id, node_by_id, incoming, resources)
        return RerankedIndex(upstream_obj)

    if t == "rrf":
        upstream_objs = [_build_node_object(i, node_by_id, incoming, resources) for i in incoming[node_id]]
        return RRFIndex(upstream_objs)

    raise ValueError(f"Cannot build a retrieval object for node type {t!r}")


def run_pipeline(nodes: list[dict], edges: list[dict], mode: str) -> dict:
    """mode: "retrieval_only" (cheap - no OpenAI generation calls unless a
    HyDE node is present) or "llm_generation" (calls generate_answer() for
    every question at every k - 228 OpenAI calls total). Runs at
    k=5,10,15,20 against every GOLDEN_SET question.
    """
    node_by_id = {n["id"]: n for n in nodes}
    incoming = {n["id"]: [] for n in nodes}
    for e in edges:
        incoming[e["target"]].append(e["source"])

    generator_node = next(n for n in nodes if n["type"] == "generator")
    generator_input_id = incoming[generator_node["id"]][0]

    chunks = chunk_pdf(
        PHASE1 / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=PHASE1 / "data/processed/ensg_chunks.json",
    )
    resources = {
        "embedding": EmbeddingIndex(chunks),
        "bm25": BM25Index(chunks),
    }

    final_index = _build_node_object(generator_input_id, node_by_id, incoming, resources)

    results = {}
    for k in (5, 10, 15, 20):
        hits = 0
        per_question = []
        for item in GOLDEN_SET:
            retrieved = final_index.search(item["question"], k=k)
            hit = any(quote in chunk["text"] for quote in item["source_quotes"] for chunk in retrieved)
            entry = {"question": item["question"], "hit": hit}
            if mode == "llm_generation":
                entry["answer"] = generate_answer(item["question"], retrieved)
            per_question.append(entry)
            if hit:
                hits += 1
        results[k] = {"hits": hits, "total": len(GOLDEN_SET), "questions": per_question}

    return results
