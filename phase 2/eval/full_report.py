"""
Full-pipeline eval report: retrieval -> generation -> RAG-Triad judging, for
every GOLDEN_SET question. Unlike report.py's generate_report() (retrieval
only, cheap substring check), this runs 4 LLM calls per question (1
generation + 3 judges) - heavier, but gives a complete picture of where a
failure actually lives: retrieval, generation, or both.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "generation"))
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "phase 1" / "eval"))

from golden_set import GOLDEN_SET
from generate import generate_answer
from judge import judge_context_relevance, judge_groundedness, judge_answer_relevance


def generate_full_report(index, index_name: str, output_path: Path, k: int = 5) -> None:
    lines = [f"# {index_name} - Full Pipeline Report (Retrieval + Generation + Judging)", ""]

    totals = {"context_relevance": 0, "groundedness": 0, "answer_relevance": 0}

    for i, item in enumerate(GOLDEN_SET, 1):
        results = index.search(item["question"], k=k)
        answer = generate_answer(item["question"], results)

        ctx = judge_context_relevance(item["question"], results)
        ground = judge_groundedness(answer, results)
        rel = judge_answer_relevance(item["question"], answer)

        totals["context_relevance"] += ctx["score"]
        totals["groundedness"] += ground["score"]
        totals["answer_relevance"] += rel["score"]

        lines.append(f"## [{i}] {item['question']}")
        lines.append("")
        lines.append(f"**Expected answer:** {item['expected_answer']}")
        lines.append("")
        lines.append(f"*Type: {item['question_type']}*")
        lines.append("")

        lines.append("### Retrieved chunks")
        lines.append("")
        for j, chunk in enumerate(results, 1):
            lines.append(f"**[{j}] {chunk['section']}**")
            lines.append("")
            lines.append(chunk["text"])
            lines.append("")

        lines.append("### Generated answer")
        lines.append("")
        lines.append(answer)
        lines.append("")

        lines.append("### Judge scores")
        lines.append("")
        lines.append(f"- **Context Relevance:** {ctx['score']}/3 — {ctx['reasoning']}")
        lines.append(f"- **Groundedness:** {ground['score']}/3 — {ground['reasoning']}")
        lines.append(f"- **Answer Relevance:** {rel['score']}/3 — {rel['reasoning']}")
        lines.append("")
        lines.append("---")
        lines.append("")

    n = len(GOLDEN_SET)
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Average Context Relevance: {totals['context_relevance'] / n:.2f}/3")
    lines.append(f"- Average Groundedness: {totals['groundedness'] / n:.2f}/3")
    lines.append(f"- Average Answer Relevance: {totals['answer_relevance'] / n:.2f}/3")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Saved to {output_path}.")
    print(f"Averages - Context Relevance: {totals['context_relevance'] / n:.2f}, "
          f"Groundedness: {totals['groundedness'] / n:.2f}, "
          f"Answer Relevance: {totals['answer_relevance'] / n:.2f}")
