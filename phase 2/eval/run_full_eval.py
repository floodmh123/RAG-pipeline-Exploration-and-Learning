"""
Phase 2 full-pipeline eval runner: retrieval -> generation -> RAG-Triad
judging, against every GOLDEN_SET question. Mirrors Phase 1's
run_full_eval.py, but tests any of Phase 2's own retrieval methods.

Usage:
    uv run python eval/run_full_eval.py --bm25
    uv run python eval/run_full_eval.py --rerank-rrf
    uv run python eval/run_full_eval.py --meta
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
PHASE1 = ROOT / "phase 1"
PHASE2 = Path(__file__).parent.parent

sys.path.insert(0, str(PHASE1 / "ingestion"))
sys.path.insert(0, str(PHASE1 / "retrieval"))
sys.path.insert(0, str(PHASE2 / "retrieval"))
sys.path.insert(0, str(Path(__file__).parent))

from chunking import chunk_pdf
from embedding_search import EmbeddingIndex
from bm25_search import BM25Index
from rrf import RRFIndex
from rerank import RerankedIndex
from full_report import generate_full_report

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--bm25", action="store_true")
    group.add_argument("--rerank-rrf", action="store_true")
    group.add_argument("--meta", action="store_true")
    args = parser.parse_args()

    chunks = chunk_pdf(
        PHASE1 / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=PHASE1 / "data/processed/ensg_chunks.json",
    )

    if args.bm25:
        index = BM25Index(chunks)
        name = "BM25"
        output_path = Path(__file__).parent / "full_pipeline_results_bm25.md"
    elif args.rerank_rrf:
        rrf_base = RRFIndex([EmbeddingIndex(chunks), BM25Index(chunks)])
        index = RerankedIndex(rrf_base)
        name = "Reranked-RRF"
        output_path = Path(__file__).parent / "full_pipeline_results_reranked_rrf.md"
    else:
        embedding_index = EmbeddingIndex(chunks)
        bm25_index = BM25Index(chunks)
        rrf_base = RRFIndex([embedding_index, bm25_index])
        reranked = RerankedIndex(rrf_base)
        index = RRFIndex([rrf_base, reranked])
        name = "Meta-RRF"
        output_path = Path(__file__).parent / "full_pipeline_results_meta_rrf.md"

    generate_full_report(index, name, output_path)
