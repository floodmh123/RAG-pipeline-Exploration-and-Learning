"""
Phase 1 full-pipeline eval runner: embedding-only retrieval -> generation ->
RAG-Triad judging, against every GOLDEN_SET question.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "ingestion"))
sys.path.insert(0, str(ROOT / "retrieval"))
sys.path.insert(0, str(Path(__file__).parent))

from chunking import chunk_pdf
from embedding_search import EmbeddingIndex
from full_report import generate_full_report

if __name__ == "__main__":
    chunks = chunk_pdf(
        ROOT / "sample_data/sec_filings/ensg_8k.pdf",
        cache_path=ROOT / "data/processed/ensg_chunks.json",
    )
    index = EmbeddingIndex(chunks)
    generate_full_report(index, "Embedding-only", Path(__file__).parent / "full_pipeline_results.md")
