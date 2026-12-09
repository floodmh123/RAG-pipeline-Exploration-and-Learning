"""
Phase 2 eval runner: builds the BM25 index and reports its performance
against GOLDEN_SET, same format as Phase 1's run_embedding_eval.py, for
direct comparison. Imports chunking, golden_set, and the shared report
generator from Phase 1 - Phase 2 doesn't duplicate that infrastructure,
only adds its own new retrieval/generation/judging code on top of it.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
PHASE1 = ROOT / "phase 1"
sys.path.insert(0, str(PHASE1 / "ingestion"))
sys.path.insert(0, str(PHASE1 / "eval"))
sys.path.insert(0, str(Path(__file__).parent.parent / "retrieval"))

from chunking import chunk_pdf
from bm25_search import BM25Index
from report import generate_report

if __name__ == "__main__":
    chunks = chunk_pdf(
        PHASE1 / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=PHASE1 / "data/processed/ensg_chunks.json",
    )
    index = BM25Index(chunks)
    generate_report(index, "BM25-only", Path(__file__).parent / "bm25_search_results.md")
