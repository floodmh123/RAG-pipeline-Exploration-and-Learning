"""
Phase 2 full-pipeline eval runner: BM25 retrieval -> generation -> RAG-Triad
judging, against every GOLDEN_SET question. Mirrors Phase 1's
run_full_eval.py, but tests Phase 2's own retrieval method (BM25) instead
of re-testing Phase 1's embedding-only baseline again.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
PHASE1 = ROOT / "phase 1"
sys.path.insert(0, str(PHASE1 / "ingestion"))
sys.path.insert(0, str(Path(__file__).parent.parent / "retrieval"))
sys.path.insert(0, str(Path(__file__).parent))

from chunking import chunk_pdf
from bm25_search import BM25Index
from full_report import generate_full_report

if __name__ == "__main__":
    chunks = chunk_pdf(
        PHASE1 / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=PHASE1 / "data/processed/ensg_chunks.json",
    )
    index = BM25Index(chunks)
    generate_full_report(index, "BM25", Path(__file__).parent / "full_pipeline_results_bm25.md")
