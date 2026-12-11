"""
Phase 2 retrieval comparison CLI. Builds the chunked document once, then
runs the golden-set eval report (retrieval only - no generation/judging)
for whichever retrieval mode was requested, so all three modes can be
produced from one entry point instead of three separate scripts.

Usage:
    uv run python main.py --embedding [--k N]
    uv run python main.py --bm25 [--k N]
    uv run python main.py --rrf [--k N]
    uv run python main.py --rerank --base {embedding,bm25,rrf} [--k N]
    uv run python main.py --meta [--k N]
    uv run python main.py --hyde [--k N]
    uv run python main.py --rrf-rerank [--k N]
    uv run python main.py --rrf-hyde [--k N]
    uv run python main.py --rrf-all-four [--k N]

--rrf-hyde fuses HydeIndex with BM25Index via RRF - HyDE and BM25 are the
most-disagreeing pair measured in this project (36.8% pairwise unoverlap
at k=5, vs. 28.1% for plain Embedding-vs-BM25), so this tests whether
that high disagreement translates into a bigger RRF gain. NOTE: HyDE is
non-deterministic, so this configuration's result will vary between runs
too - see the HyDE section below.

--rrf-all-four fuses FOUR lists via RRF: plain EmbeddingIndex, plain
BM25Index, HydeIndex (hypothetical answer embedded, searched densely),
and BM25HydeIndex (a SEPARATELY generated hypothetical answer, searched
via BM25 instead of embedding). Each HyDE-based list generates its own
independent hypothetical answer (two separate LLM calls, two different
fabricated passages for the same question) rather than sharing one - also
non-deterministic for the same reason plain HyDE is.

--meta fuses (via a second RRF pass) the plain RRF ranking with the
reranked-RRF ranking - i.e. RRF([RRFIndex(...), RerankedIndex(RRFIndex(...))]) -
testing whether combining "raw fusion" and "fusion + cross-encoder" helps
beyond either one alone.

--rrf-rerank reranks embedding and BM25 SEPARATELY first, then RRF-fuses
the two reranked rankings - i.e.
RRF([RerankedIndex(EmbeddingIndex(...)), RerankedIndex(BM25Index(...))]) -
a different composition order than --meta: rerank each narrow candidate
pool individually, then fuse, instead of fusing first and reranking the
wider fused pool.

--k sets how many chunks are returned per question (default 5). Output
files are suffixed with the k value when it's non-default (e.g.
bm25_search_results_k10.md), so a k-sweep doesn't overwrite the k=5
baseline reports. --rerank always reranks over a candidate_k=20 pool from
--base, regardless of --k; --k only controls the final cutoff kept after
reranking.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
PHASE1 = ROOT / "phase 1"
PHASE2 = Path(__file__).parent

sys.path.insert(0, str(PHASE1 / "ingestion"))
sys.path.insert(0, str(PHASE1 / "retrieval"))
sys.path.insert(0, str(PHASE1 / "eval"))
sys.path.insert(0, str(PHASE2 / "retrieval"))

from chunking import chunk_pdf
from embedding_search import EmbeddingIndex
from bm25_search import BM25Index
from rrf import RRFIndex
from rerank import RerankedIndex
from hyde import HydeIndex, BM25HydeIndex
from report import generate_report


def _build_base_index(name: str, chunks: list[dict]):
    if name == "embedding":
        return EmbeddingIndex(chunks)
    if name == "bm25":
        return BM25Index(chunks)
    return RRFIndex([EmbeddingIndex(chunks), BM25Index(chunks)])


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Phase 2's golden-set eval in one retrieval mode.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--embedding", action="store_true", help="Embedding-only (dense) retrieval")
    group.add_argument("--bm25", action="store_true", help="BM25-only (sparse) retrieval")
    group.add_argument("--rrf", action="store_true", help="Hybrid: BM25 + embedding fused via Reciprocal Rank Fusion")
    group.add_argument("--rerank", action="store_true", help="Cross-encoder reranking over --base's candidate pool")
    group.add_argument("--meta", action="store_true", help="RRF-fuse the plain RRF ranking with the reranked-RRF ranking")
    group.add_argument("--hyde", action="store_true", help="HyDE: embed an LLM-generated hypothetical answer instead of the question")
    group.add_argument("--rrf-rerank", action="store_true", help="RRF-fuse Reranked-Embedding and Reranked-BM25 (rerank each first, then fuse)")
    group.add_argument("--rrf-hyde", action="store_true", help="RRF-fuse HyDE and BM25 (the most-disagreeing pair measured)")
    group.add_argument("--rrf-all-four", action="store_true", help="RRF-fuse Embedding, BM25, HyDE, and BM25-HyDE all at once")
    parser.add_argument("--base", choices=["embedding", "bm25", "rrf"], default="rrf", help="First-pass retriever for --rerank (default rrf)")
    parser.add_argument("--k", type=int, default=5, help="Chunks returned per question (default 5)")
    args = parser.parse_args()

    chunks = chunk_pdf(
        PHASE1 / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=PHASE1 / "data/processed/ensg_chunks.json",
    )
    suffix = "" if args.k == 5 else f"_k{args.k}"

    if args.embedding:
        index = EmbeddingIndex(chunks)
        name = "Embedding-only"
        output_path = PHASE2 / "eval" / f"embedding_search_results{suffix}.md"
    elif args.bm25:
        index = BM25Index(chunks)
        name = "BM25-only"
        output_path = PHASE2 / "eval" / f"bm25_search_results{suffix}.md"
    elif args.rrf:
        index = RRFIndex([EmbeddingIndex(chunks), BM25Index(chunks)])
        name = "RRF (BM25 + Embedding)"
        output_path = PHASE2 / "eval" / f"rrf_search_results{suffix}.md"
    elif args.rerank:
        index = RerankedIndex(_build_base_index(args.base, chunks))
        name = f"Reranked ({args.base} first-pass)"
        output_path = PHASE2 / "eval" / f"rerank_{args.base}_results{suffix}.md"
    elif args.meta:
        embedding_index = EmbeddingIndex(chunks)
        bm25_index = BM25Index(chunks)
        rrf_base = RRFIndex([embedding_index, bm25_index])
        reranked = RerankedIndex(rrf_base)
        index = RRFIndex([rrf_base, reranked])
        name = "Meta-RRF (RRF + Reranked-RRF)"
        output_path = PHASE2 / "eval" / f"meta_rrf_results{suffix}.md"
    elif args.hyde:
        index = HydeIndex(EmbeddingIndex(chunks))
        name = "HyDE"
        output_path = PHASE2 / "eval" / f"hyde_results{suffix}.md"
    elif args.rrf_rerank:
        reranked_emb = RerankedIndex(EmbeddingIndex(chunks))
        reranked_bm25 = RerankedIndex(BM25Index(chunks))
        index = RRFIndex([reranked_emb, reranked_bm25])
        name = "RRF(Reranked-Embedding, Reranked-BM25)"
        output_path = PHASE2 / "eval" / f"rrf_rerank_results{suffix}.md"
    elif args.rrf_hyde:
        index = RRFIndex([HydeIndex(EmbeddingIndex(chunks)), BM25Index(chunks)])
        name = "RRF(HyDE, BM25)"
        output_path = PHASE2 / "eval" / f"rrf_hyde_results{suffix}.md"
    else:
        embedding_index = EmbeddingIndex(chunks)
        bm25_index = BM25Index(chunks)
        index = RRFIndex([
            embedding_index,
            bm25_index,
            HydeIndex(embedding_index),
            BM25HydeIndex(bm25_index),
        ])
        name = "RRF(Embedding, BM25, HyDE, BM25-HyDE)"
        output_path = PHASE2 / "eval" / f"rrf_all_four_results{suffix}.md"

    generate_report(index, name, output_path, k=args.k)


if __name__ == "__main__":
    main()
