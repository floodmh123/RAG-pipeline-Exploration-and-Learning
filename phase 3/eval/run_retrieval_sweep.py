"""
Runs all 9 of main.py's retrieval arrangements, at k=5/10/15/20 each,
against a chosen corpus (--corpus {sec,literature}), using retrieval_sweep's
single-top-20-call-then-slice approach instead of 9 x 4 = 36 separate
retrieval passes. Writes one consolidated markdown comparison table instead
of 36 separate per-question report files - this is a retrieval-METRICS
sweep (full_coverage/any_coverage % per mode per k), not a full per-question
dump like full_report.py/generate_report(); run those separately if you
need to read actual retrieved chunks for a specific failing question.

--chunking {original,contextual} selects which chunk cache to load:
"original" is the sentence-level chunking this project started with;
"contextual" is ingestion/chunking_v2.py's paragraph-level (~3-5 sentence)
chunks with an Anthropic-style contextual heading prepended to each one -
see that module's docstring for why both changes were made together.
Output filename gets a _contextual suffix so it never overwrites the
original-chunking sweep.

Usage:
    uv run python eval/run_retrieval_sweep.py --corpus sec
    uv run python eval/run_retrieval_sweep.py --corpus literature
    uv run python eval/run_retrieval_sweep.py --corpus sec --chunking contextual
    uv run python eval/run_retrieval_sweep.py --corpus literature --chunking contextual
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
PHASE1 = ROOT / "phase 1"
PHASE3 = ROOT / "phase 3"

sys.path.insert(0, str(PHASE1 / "ingestion"))
sys.path.insert(0, str(PHASE1 / "retrieval"))
sys.path.insert(0, str(PHASE1 / "eval"))
sys.path.insert(0, str(PHASE3 / "retrieval"))
sys.path.insert(0, str(PHASE3 / "eval"))
sys.path.insert(0, str(PHASE3 / "eval" / "literature"))

from embedding_search import EmbeddingIndex
from bm25_search import BM25Index
from rrf import RRFIndex
from rerank import RerankedIndex
from hyde import HydeIndex, BM25HydeIndex, HYDE_SYSTEM_PROMPT, LITERATURE_HYDE_SYSTEM_PROMPT
from retrieval_sweep import sweep_coverage, K_VALUES


def _load_corpus(name: str, chunking: str):
    """chunking: "original" (sentence-level, no contextual heading - the
    chunking this project started with) or "contextual" (paragraph-level,
    ~3-5 sentences, with an Anthropic-style contextual heading prepended -
    see ingestion/chunking_v2.py for why both changes were made together)."""
    if name == "sec":
        from golden_set import GOLDEN_SET

        filename = "ensg_chunks_contextual.json" if chunking == "contextual" else "ensg_chunks.json"
        cache_dir = PHASE3 if chunking == "contextual" else PHASE1
        with open(cache_dir / "data" / "processed" / filename, encoding="utf-8") as f:
            chunks = json.load(f)
        return chunks, GOLDEN_SET, HYDE_SYSTEM_PROMPT

    from golden_set_speckled_band import GOLDEN_SET

    filename = "speckled_band_chunks_contextual.json" if chunking == "contextual" else "speckled_band_chunks.json"
    with open(PHASE3 / "data" / "processed" / filename, encoding="utf-8") as f:
        chunks = json.load(f)
    return chunks, GOLDEN_SET, LITERATURE_HYDE_SYSTEM_PROMPT


def _build_modes(chunks: list[dict], hyde_prompt: str) -> dict:
    """Returns {mode_name: index}, mirroring main.py's 9 modes exactly -
    built once per corpus so every mode shares the same underlying
    EmbeddingIndex/BM25Index instances (no redundant chunk re-embedding)."""
    embedding_index = EmbeddingIndex(chunks)
    bm25_index = BM25Index(chunks)
    rrf_index = RRFIndex([embedding_index, bm25_index])

    reranked_embedding = RerankedIndex(embedding_index)
    reranked_bm25 = RerankedIndex(bm25_index)
    reranked_rrf = RerankedIndex(rrf_index)

    hyde_index = HydeIndex(embedding_index, system_prompt=hyde_prompt)
    bm25_hyde_index = BM25HydeIndex(bm25_index, system_prompt=hyde_prompt)

    meta_index = RRFIndex([rrf_index, reranked_rrf])
    rrf_rerank_index = RRFIndex([reranked_embedding, reranked_bm25])
    rrf_hyde_index = RRFIndex([hyde_index, bm25_index])
    rrf_all_four_index = RRFIndex([embedding_index, bm25_index, hyde_index, bm25_hyde_index])

    return {
        "Embedding-only": embedding_index,
        "BM25-only": bm25_index,
        "RRF(BM25+Embedding)": rrf_index,
        "Reranked(RRF base)": reranked_rrf,
        "HyDE": hyde_index,
        "Meta-RRF(RRF+Reranked-RRF)": meta_index,
        "RRF(Reranked-Embedding,Reranked-BM25)": rrf_rerank_index,
        "RRF(HyDE,BM25)": rrf_hyde_index,
        "RRF(Embedding,BM25,HyDE,BM25-HyDE)": rrf_all_four_index,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run all 9 retrieval modes x k=5/10/15/20 for one corpus.")
    parser.add_argument("--corpus", choices=["sec", "literature"], required=True)
    parser.add_argument("--chunking", choices=["original", "contextual"], default="original")
    args = parser.parse_args()

    chunks, golden_set, hyde_prompt = _load_corpus(args.corpus, args.chunking)
    modes = _build_modes(chunks, hyde_prompt)

    lines = [
        f"# Retrieval sweep - {args.corpus} corpus, {args.chunking} chunking "
        f"({len(golden_set)} questions, {len(chunks)} chunks)",
        "",
    ]
    lines.append("| Mode | " + " | ".join(f"k={k} full / any" for k in K_VALUES) + " |")
    lines.append("|---|" + "---|" * len(K_VALUES))

    all_results = {}
    for mode_name, index in modes.items():
        print(f"Running {mode_name}...", flush=True)
        result = sweep_coverage(index, golden_set, K_VALUES)
        all_results[mode_name] = result
        row = [mode_name]
        for k in K_VALUES:
            r = result[k]
            row.append(f"{r['full_coverage_count']}/{r['n']} / {r['any_coverage_count']}/{r['n']}")
        lines.append("| " + " | ".join(row) + " |")

    suffix = "" if args.chunking == "original" else f"_{args.chunking}"
    output_path = PHASE3 / "eval" / f"retrieval_sweep_{args.corpus}{suffix}.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"\nSaved to {output_path}")


if __name__ == "__main__":
    main()
