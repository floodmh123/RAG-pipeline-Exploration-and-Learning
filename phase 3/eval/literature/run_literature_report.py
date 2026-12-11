"""
Runs the full Phase 3 pipeline (coverage -> generation -> per-claim
groundedness -> RAG-triad judging, broken down by question_type) over the
Speckled Band golden set - Phase 3 item #7's new document type, run through
the same BM25 retrieval used as the SEC filing's baseline report, so the two
reports are a direct apples-to-apples comparison.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent.parent
PHASE3 = ROOT / "phase 3"

sys.path.insert(0, str(PHASE3 / "retrieval"))
sys.path.insert(0, str(PHASE3 / "eval"))
sys.path.insert(0, str(PHASE3 / "generation"))
sys.path.insert(0, str(Path(__file__).parent))

from bm25_search import BM25Index
from full_report import generate_full_report
from golden_set_speckled_band import GOLDEN_SET

if __name__ == "__main__":
    with open(PHASE3 / "data" / "processed" / "speckled_band_chunks.json", encoding="utf-8") as f:
        chunks = json.load(f)

    index = BM25Index(chunks)
    generate_full_report(
        index,
        "Speckled Band (BM25)",
        PHASE3 / "eval" / "literature" / "full_report_speckled_band_bm25.md",
        k=5,
        golden_set=GOLDEN_SET,
    )
