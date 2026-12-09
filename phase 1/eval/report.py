"""
Shared eval-report generator. Runs any retrieval index - anything exposing
.search(query, k) -> list[dict] with a "text" and "section" key per chunk -
against GOLDEN_SET and writes a markdown report.

Full chunk text is always printed, never truncated: a miss should be
diagnosable by actually reading what was retrieved, not guessing from an
ellipsis. This is shared by every phase's eval script, so a future BM25Index,
HybridIndex, or RerankedIndex gets the same full-content report for free as
long as it implements the same .search() interface.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from golden_set import GOLDEN_SET


def generate_report(index, index_name: str, output_path: Path, k: int = 5) -> None:
    lines = [f"# {index_name} Search Results", ""]
    hits = 0

    for i, item in enumerate(GOLDEN_SET, 1):
        results = index.search(item["question"], k=k)
        found = any(
            quote in chunk["text"]
            for quote in item["source_quotes"]
            for chunk in results
        )
        if found:
            hits += 1

        lines.append(f"## [{i}] {item['question']}")
        lines.append("")
        lines.append(f"**Expected answer:** {item['expected_answer']}")
        lines.append("")
        lines.append(f"*Type: {item['question_type']} | Source found in top-{k}: {'YES' if found else 'NO'}*")
        lines.append("")
        lines.append("Retrieved chunks:")
        lines.append("")
        for j, chunk in enumerate(results, 1):
            lines.append(f"**{j}. {chunk['section']}**")
            lines.append("")
            lines.append(chunk["text"])
            lines.append("")
        lines.append("---")
        lines.append("")

    lines.append("## Summary")
    lines.append(f"{hits}/{len(GOLDEN_SET)} questions had their source evidence in the top-{k} results.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Saved to {output_path}. {hits}/{len(GOLDEN_SET)} hits.")
