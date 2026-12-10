"""
Phase 2 retrieval comparison CLI. Builds the chunked document once, then
runs the golden-set eval report (retrieval only - no generation/judging)
for whichever retrieval mode was requested, so all three modes can be
produced from one entry point instead of three separate scripts.

Usage:
    uv run python main.py --embedding
    uv run python main.py --bm25
    uv run python main.py --rrf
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
from report import generate_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Phase 2's golden-set eval in one retrieval mode.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--embedding", action="store_true", help="Embedding-only (dense) retrieval")
    group.add_argument("--bm25", action="store_true", help="BM25-only (sparse) retrieval")
    group.add_argument("--rrf", action="store_true", help="Hybrid: BM25 + embedding fused via Reciprocal Rank Fusion")
    args = parser.parse_args()

    chunks = chunk_pdf(
        PHASE1 / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=PHASE1 / "data/processed/ensg_chunks.json",
    )

    if args.embedding:
        index = EmbeddingIndex(chunks)
        name = "Embedding-only"
        output_path = PHASE2 / "eval" / "embedding_search_results.md"
    elif args.bm25:
        index = BM25Index(chunks)
        name = "BM25-only"
        output_path = PHASE2 / "eval" / "bm25_search_results.md"
    else:
        index = RRFIndex([EmbeddingIndex(chunks), BM25Index(chunks)])
        name = "RRF (BM25 + Embedding)"
        output_path = PHASE2 / "eval" / "rrf_search_results.md"

    generate_report(index, name, output_path)


if __name__ == "__main__":
    main()
