"""
Full-pipeline eval report, Phase 3 version: retrieval coverage -> generation
(claims + citations) -> per-claim groundedness -> RAG-triad judging, for
every question in a golden set (any golden set - see generate_full_report's
golden_set parameter, defaults to the SEC filing's GOLDEN_SET). This
supersedes Phase 1/2's generate_full_report, which used the old any()-based
coverage check, plain-string answers, and a single holistic 0-3 groundedness
judgment.

Per question, this now runs:
- score_retrieval_coverage(): pure code, no LLM call - full_coverage/
  any_coverage/per_quote_ranks against item["source_quotes"].
- generate_answer(): 1 LLM call, returns {"claims": [...], "abstained": bool}.
- score_answer_groundedness(): 1 LLM call PER CLAIM, not one flat call per
  question - this is the most expensive part of the whole report, and scales
  with how many claims an answer has.
- judge_context_relevance(): 1 LLM call, now 1-5.
- judge_answer_relevance(): 1 LLM call, now 1-5. Its signature is still
  `answer: str` - but generate_answer() now returns a claims dict, so it
  needs a RENDERED STRING version of the answer first (see _render_answer).
- judge_groundedness() (the OLD holistic 0-3 judge, from judge.py): kept
  purely so this report can print the old number next to the new per-claim
  min/mean, and let a reader see how much the redesign actually moves it.
  Also needs the rendered string version of the answer.
"""

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "generation"))
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "phase 1" / "eval"))

from golden_set import GOLDEN_SET
from generate import generate_answer
from judge import judge_context_relevance, judge_groundedness, judge_answer_relevance
from groundedness import score_answer_groundedness
from retrieval_coverage import score_retrieval_coverage


def _render_answer(answer: dict) -> str:
    """Turns the claims+cites dict into one readable string, for the two
    judges that still take a plain answer string (judge_answer_relevance,
    and the OLD judge_groundedness kept for comparison).

    The abstained case renders as actual natural language ("The provided
    excerpts do not contain..."), not a system-style label - a label like
    "ABSTAINED" reads as off-topic to judge_answer_relevance (confirmed:
    scored 1/5), while natural phrasing correctly scores 5/5 as an honest,
    relevant non-answer.
    """
    if answer["abstained"]:
        return "The provided excerpts do not contain the information needed to answer this question."

    final_answer = ""
    for claim in answer["claims"]:
        text = claim["text"]
        cites = claim["cites"]
        final_answer += f"{text} {cites}\n"
    return final_answer


def generate_full_report(
    index, index_name: str, output_path: Path, k: int = 5, golden_set: list[dict] | None = None
) -> None:
    """Runs the full Phase 3 pipeline (coverage -> generation -> per-claim
    groundedness -> RAG-triad judging) over every golden_set question and
    writes one markdown report. golden_set defaults to the module-level
    SEC-filing GOLDEN_SET import (phase 1/eval/golden_set.py) if not given,
    so existing callers are unaffected - pass a different golden set (e.g.
    eval/literature/golden_set_speckled_band.py's GOLDEN_SET) to run this
    same pipeline over a different document/corpus instead.

    Groundedness's NEW (per-claim) average deliberately excludes abstained
    questions rather than treating their None min/mean as 0 - abstained
    count and the subset of those that were actual MISSES (full_coverage
    was True, so the evidence was there and the system just didn't use it)
    are reported separately instead. The OLD holistic judge_groundedness
    still averages over every question (its original 0-3 scale, including
    its honest-abstain-scores-3 convention), so the summary shows the old
    and new numbers side by side.

    Also reports every metric broken down by question_type (lookup, trap,
    false_premise, multi_hop, ...), not just one number for the whole golden
    set - a single aggregate hides exactly the kind of failure a manual
    verification pass surfaced: the generator abstains on false_premise and
    multi_hop questions even when every fact it needs was retrieved, while
    it is essentially perfect on lookup questions. One overall average
    blends these into something that describes neither case correctly.
    """
    if golden_set is None:
        golden_set = GOLDEN_SET

    lines = [
        f"# {index_name} - Full Pipeline Report (Phase 3: Coverage + Claims + Judging)",
        "",
        "> **Note:** a question's `Per-quote ranks` and its generated answer's inline `[cites]` "
        "are NOT the same thing, and their counts will often differ - this is expected. "
        "`Per-quote ranks` checks the golden set's fixed, verbatim `source_quotes` against the "
        "retrieved chunks by exact substring match. A claim's `[cites]` is the generator's own "
        "judgment about which retrieved chunks support it, and can reasonably include several "
        "chunks that restate the same fact in different wording. See README.md's Retrieval "
        "coverage section for a worked example.",
        "",
    ]

    ctx_total = 0
    rel_total = 0
    ground_old_total = 0
    ground_new_mins = []
    ground_new_means = []
    abstained_count = 0
    miss_count = 0  # abstained, but full_coverage was True

    per_type = defaultdict(lambda: {
        "n": 0,
        "ctx_total": 0,
        "rel_total": 0,
        "ground_old_total": 0,
        "ground_new_mins": [],
        "ground_new_means": [],
        "abstained_count": 0,
        "miss_count": 0,
    })

    for i, item in enumerate(golden_set, 1):
        results = index.search(item["question"], k=k)
        coverage = score_retrieval_coverage(results, item["source_quotes"])
        answer = generate_answer(item["question"], results)
        rendered = _render_answer(answer)

        ctx = judge_context_relevance(item["question"], results)
        ground_new = score_answer_groundedness(answer, results)
        ground_old = judge_groundedness(rendered, results)
        rel = judge_answer_relevance(item["question"], rendered)

        ctx_total += ctx["score"]
        rel_total += rel["score"]
        ground_old_total += ground_old["score"]

        type_stats = per_type[item["question_type"]]
        type_stats["n"] += 1
        type_stats["ctx_total"] += ctx["score"]
        type_stats["rel_total"] += rel["score"]
        type_stats["ground_old_total"] += ground_old["score"]

        if answer["abstained"]:
            abstained_count += 1
            type_stats["abstained_count"] += 1
            if coverage["full_coverage"]:
                miss_count += 1
                type_stats["miss_count"] += 1
        else:
            ground_new_mins.append(ground_new["min"])
            ground_new_means.append(ground_new["mean"])
            type_stats["ground_new_mins"].append(ground_new["min"])
            type_stats["ground_new_means"].append(ground_new["mean"])

        lines.append(f"## [{i}] {item['question']}")
        lines.append("")
        lines.append(f"**Expected answer:** {item['expected_answer']}")
        lines.append("")
        lines.append(f"*Type: {item['question_type']}*")
        lines.append("")

        lines.append("### Retrieval coverage")
        lines.append("")
        lines.append(f"- Full coverage (ALL evidence found): {'YES' if coverage['full_coverage'] else 'NO'}")
        lines.append(f"- Any coverage (OLD any()-based check): {'YES' if coverage['any_coverage'] else 'NO'}")
        lines.append(f"- Per-quote ranks: {coverage['per_quote_ranks']}")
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
        lines.append(rendered)
        lines.append("")

        if answer["abstained"] and coverage["full_coverage"]:
            lines.append("**MISS: the system abstained even though full evidence was retrieved.**")
            lines.append("")

        lines.append("### Groundedness")
        lines.append("")
        if answer["abstained"]:
            lines.append("- New (per-claim min/mean): N/A (abstained)")
        else:
            lines.append(f"- New (per-claim min/mean): {ground_new['min']}/5 min, {ground_new['mean']:.2f}/5 mean")
            for c in ground_new["per_claim"]:
                lines.append(f"  - {c['score']}/5 — {c['text']} — {c['reasoning']}")
        lines.append(f"- Old (holistic, superseded): {ground_old['score']}/3 — {ground_old['reasoning']}")
        lines.append("")

        lines.append("### Other judge scores")
        lines.append("")
        lines.append(f"- **Context Relevance:** {ctx['score']}/5 — {ctx['reasoning']}")
        lines.append(f"- **Answer Relevance:** {rel['score']}/5 — {rel['reasoning']}")
        lines.append("")
        lines.append("---")
        lines.append("")

    n = len(golden_set)
    answered_n = n - abstained_count

    lines.append("## Breakdown by question type")
    lines.append("")
    lines.append(
        "| Type | N | Avg CR | Avg AR | Avg Ground (OLD) | Avg Ground NEW (min) | "
        "Avg Ground NEW (mean) | Abstained | Misses |"
    )
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for question_type in sorted(per_type):
        s = per_type[question_type]
        answered = s["n"] - s["abstained_count"]
        ground_new_min_str = (
            f"{sum(s['ground_new_mins']) / answered:.2f}" if answered > 0 else "N/A"
        )
        ground_new_mean_str = (
            f"{sum(s['ground_new_means']) / answered:.2f}" if answered > 0 else "N/A"
        )
        lines.append(
            f"| {question_type} | {s['n']} | {s['ctx_total'] / s['n']:.2f} | "
            f"{s['rel_total'] / s['n']:.2f} | {s['ground_old_total'] / s['n']:.2f} | "
            f"{ground_new_min_str} | {ground_new_mean_str} | "
            f"{s['abstained_count']}/{s['n']} | {s['miss_count']}/{s['abstained_count']} |"
        )
    lines.append("")

    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Average Context Relevance: {ctx_total / n:.2f}/5")
    lines.append(f"- Average Answer Relevance: {rel_total / n:.2f}/5")
    lines.append(f"- Average Groundedness (OLD, holistic, all {n} questions): {ground_old_total / n:.2f}/3")
    if answered_n > 0:
        lines.append(
            f"- Average Groundedness (NEW, per-claim min, {answered_n} answered questions): "
            f"{sum(ground_new_mins) / answered_n:.2f}/5"
        )
        lines.append(
            f"- Average Groundedness (NEW, per-claim mean, {answered_n} answered questions): "
            f"{sum(ground_new_means) / answered_n:.2f}/5"
        )
    else:
        lines.append("- Average Groundedness (NEW): N/A, every question abstained")
    lines.append(f"- Abstained: {abstained_count}/{n}")
    lines.append(f"- Of those, MISSES (full evidence retrieved but the system abstained anyway): {miss_count}/{abstained_count}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Saved to {output_path}.")
    print(f"Abstained: {abstained_count}/{n} (misses: {miss_count})")
