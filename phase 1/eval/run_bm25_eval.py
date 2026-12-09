"""
Phase 2 eval runner: builds the BM25 index and reports its performance
against GOLDEN_SET, same format as run_embedding_eval.py, for direct
comparison.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "ingestion"))
sys.path.insert(0, str(ROOT / "retrieval"))
sys.path.insert(0, str(Path(__file__).parent))

from chunking import chunk_pdf
from bm25_search import BM25Index
from report import generate_report

if __name__ == "__main__":
    chunks = chunk_pdf(
        ROOT / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=ROOT / "data/processed/ensg_chunks.json",
    )
    index = BM25Index(chunks)
    generate_report(index, "BM25-only", Path(__file__).parent / "bm25_search_results.md")
