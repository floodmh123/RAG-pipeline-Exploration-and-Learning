"""
Phase 3 item #5: manually verify the LLM judge against your own reading,
before trusting it on anything downstream (per-type breakdown, new
corpora, etc. all rely on these scores actually meaning something).

This writes TWO files from a stratified sample of GOLDEN_SET questions:
- verification_blind.md: question, expected_answer, retrieved chunks, and
  the generated answer - NO scores, NO judge reasoning. Read this first and
  form your own 1-5 opinion per dimension before looking at the other file.
- verification_answers.md: the same questions, same order, WITH every
  judge's score and reasoning (the "answer key"). Only open this after
  you've written down your own scores.

Sampling is stratified by question_type (2 per type, or all of them for a
type with fewer than 2 - synthesis only has 1 example in this golden set)
rather than proportional to the corpus's natural distribution (25 lookup
questions vs. 1 synthesis question) - the goal here is to catch judge
errors across different FAILURE MODES, not to mirror how common each type
happens to be.
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "generation"))
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "phase 1" / "eval"))

from golden_set import GOLDEN_SET
from generate import generate_answer
from judge import judge_context_relevance, judge_groundedness, judge_answer_relevance
from groundedness import score_answer_groundedness
from retrieval_coverage import score_retrieval_coverage
from full_report import _render_answer


def stratified_sample(golden_set: list[dict], n_per_type: int = 2, seed: int = 0) -> list[dict]:
    """Picks up to n_per_type questions from EACH question_type, so every
    failure mode in the golden set is represented in the verification
    sample - not just whichever type happens to be most common.
    """
    by_type: dict[str, list[dict]] = {}
    for item in golden_set:
        by_type.setdefault(item["question_type"], []).append(item)

    rng = random.Random(seed)
    sample = []
    for question_type, items in by_type.items():
        sample.extend(rng.sample(items, k=min(n_per_type, len(items))))
    return sample


def generate_verification_sample(
    index,
    index_name: str,
    blind_path: Path,
    answers_path: Path,
    k: int = 5,
    n_per_type: int = 2,
    seed: int = 0,
) -> None:
    sample = stratified_sample(GOLDEN_SET, n_per_type=n_per_type, seed=seed)

    blind_lines = [
        f"# Judge Verification Sample - {index_name} (BLIND - no scores)",
        "",
        "Read each question's chunks and generated answer, and write down your "
        "own 1-5 opinion for Context Relevance, Groundedness, and Answer "
        "Relevance BEFORE opening verification_answers.md.",
        "",
    ]
    answer_lines = [
        f"# Judge Verification Sample - {index_name} (ANSWER KEY - judge scores)",
        "",
    ]

    for i, item in enumerate(sample, 1):
        results = index.search(item["question"], k=k)
        coverage = score_retrieval_coverage(results, item["source_quotes"])
        answer = generate_answer(item["question"], results)
        rendered = _render_answer(answer)

        ctx = judge_context_relevance(item["question"], results)
        ground_new = score_answer_groundedness(answer, results)
        ground_old = judge_groundedness(rendered, results)
        rel = judge_answer_relevance(item["question"], rendered)

        blind_lines.append(f"## [{i}] {item['question']}")
        blind_lines.append("")
        blind_lines.append(f"**Expected answer:** {item['expected_answer']}")
        blind_lines.append("")
        blind_lines.append(f"*Type: {item['question_type']}*")
        blind_lines.append("")
        blind_lines.append("### Retrieved chunks")
        blind_lines.append("")
        for j, chunk in enumerate(results, 1):
            blind_lines.append(f"**[{j}] {chunk['section']}**")
            blind_lines.append("")
            blind_lines.append(chunk["text"])
            blind_lines.append("")
        blind_lines.append("### Generated answer")
        blind_lines.append("")
        blind_lines.append(rendered)
        blind_lines.append("")
        blind_lines.append("**Your scores:** Context Relevance ___/5  Groundedness ___/5  Answer Relevance ___/5")
        blind_lines.append("")
        blind_lines.append("---")
        blind_lines.append("")

        answer_lines.append(f"## [{i}] {item['question']}")
        answer_lines.append("")
        answer_lines.append(f"- Full coverage: {'YES' if coverage['full_coverage'] else 'NO'} (per_quote_ranks: {coverage['per_quote_ranks']})")
        answer_lines.append(f"- **Context Relevance:** {ctx['score']}/5 — {ctx['reasoning']}")
        if answer["abstained"]:
            answer_lines.append("- **Groundedness (NEW):** N/A (abstained)")
        else:
            answer_lines.append(f"- **Groundedness (NEW, min/mean):** {ground_new['min']}/5 / {ground_new['mean']:.2f}/5")
            for c in ground_new["per_claim"]:
                answer_lines.append(f"  - {c['score']}/5 — {c['text']} — {c['reasoning']}")
        answer_lines.append(f"- **Groundedness (OLD, holistic):** {ground_old['score']}/3 — {ground_old['reasoning']}")
        answer_lines.append(f"- **Answer Relevance:** {rel['score']}/5 — {rel['reasoning']}")
        answer_lines.append("")
        answer_lines.append("---")
        answer_lines.append("")

    blind_path.parent.mkdir(parents=True, exist_ok=True)
    blind_path.write_text("\n".join(blind_lines), encoding="utf-8")
    answers_path.write_text("\n".join(answer_lines), encoding="utf-8")

    print(f"Sampled {len(sample)} questions across {len(set(i['question_type'] for i in sample))} question types.")
    print(f"Blind file: {blind_path}")
    print(f"Answer key: {answers_path}")


if __name__ == "__main__":
    import json
    sys.path.insert(0, str(Path(__file__).parent.parent / "retrieval"))
    from bm25_search import BM25Index

    chunks_path = Path(__file__).parent.parent.parent / "phase 1" / "data" / "processed" / "ensg_chunks.json"
    with chunks_path.open(encoding="utf-8") as f:
        chunks = json.load(f)
    index = BM25Index(chunks)

    generate_verification_sample(
        index,
        "BM25",
        Path(__file__).parent / "verification_blind.md",
        Path(__file__).parent / "verification_answers.md",
    )
