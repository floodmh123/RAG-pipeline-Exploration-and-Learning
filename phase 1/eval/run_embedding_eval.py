"""
Phase 1 eval runner: builds the embedding-only index and reports its
performance against GOLDEN_SET, with full (non-truncated) chunk text.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "ingestion"))
sys.path.insert(0, str(ROOT / "retrieval"))
sys.path.insert(0, str(Path(__file__).parent))

from chunking import chunk_pdf
from embedding_search import EmbeddingIndex
from report import generate_report

if __name__ == "__main__":
    chunks = chunk_pdf(
        ROOT / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=ROOT / "data/processed/ensg_chunks.json",
    )
    index = EmbeddingIndex(chunks)
    generate_report(index, "Embedding-only", Path(__file__).parent / "embedding_search_results.md")
