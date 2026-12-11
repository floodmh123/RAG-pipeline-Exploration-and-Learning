"""
Retrieval-only comparison sweep: measures score_retrieval_coverage() (both
full_coverage and any_coverage, from retrieval_coverage.py) at k=5/10/15/20
for a given index, WITHOUT re-querying per k value.

Every index class in this project (EmbeddingIndex, BM25Index, RRFIndex,
RerankedIndex, HydeIndex, BM25HydeIndex, and every composition of them)
internally fetches a FIXED candidate pool and only truncates to the
requested k at the very last step - confirmed by reading rerank.py and
rrf.py directly, not assumed. So one .search(query, k=FETCH_K) call per
question already contains the exact ranking that search(query, k=5)/k=10/
k=15/k=20 would return; slicing locally is identical, not an approximation.
This matters most for HyDE-based modes, where each .search() call is also
an LLM call: re-querying separately per k value would be 4x the API cost
for zero additional signal, since the fabricated passage never depended on
k at all.

FETCH_K must stay >= every candidate_k used anywhere in the composed
indices, or this slicing shortcut silently breaks: RerankedIndex's
candidate_k is 30 (see rerank.py - deliberately larger than any k this
sweep tests, so reranking can actually cull a candidate instead of just
reordering a fixed set), so fetching only 20 here would truncate a
RerankedIndex-wrapped mode's result BEFORE reranking saw its full
candidate pool, silently returning something different from calling
search(k=20) directly. Keeping FETCH_K >= 30 avoids that trap.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from retrieval_coverage import score_retrieval_coverage

K_VALUES = [5, 10, 15, 20]
FETCH_K = 30  # must stay >= rerank.py's RerankedIndex.candidate_k - see module docstring


def sweep_coverage(index, golden_set: list[dict], k_values: list[int] = K_VALUES) -> dict:
    """Returns {k: {"full_coverage_count": int, "any_coverage_count": int, "n": int}}
    for every k in k_values, computed from a single FETCH_K-sized retrieval
    per question (FETCH_K, not max(k_values) - see module docstring for
    why those can differ)."""
    counts = {k: {"full_coverage_count": 0, "any_coverage_count": 0} for k in k_values}

    for item in golden_set:
        top_results = index.search(item["question"], k=FETCH_K)
        for k in k_values:
            coverage = score_retrieval_coverage(top_results[:k], item["source_quotes"])
            if coverage["full_coverage"]:
                counts[k]["full_coverage_count"] += 1
            if coverage["any_coverage"]:
                counts[k]["any_coverage_count"] += 1

    n = len(golden_set)
    return {k: {**v, "n": n} for k, v in counts.items()}
