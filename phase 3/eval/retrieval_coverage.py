"""
Full-evidence retrieval coverage: fixes the Phase 1/2 scoring bug where a
question counted as "found" if ANY ONE of its source_quotes appeared ANYWHERE
in the top-k - even when the question needed several pieces of evidence, and
even if the match was at the very bottom of the ranked list.

This is pure code, not an LLM judge - the ground truth here is a verbatim
substring check against item["source_quotes"] (see golden_set.py), the same
mechanism report.py already used, just no longer collapsed into a single
any(...) across every quote and every chunk at once.
"""


def score_retrieval_coverage(results: list[dict], source_quotes: list[str]) -> dict:
    """For one question's retrieved chunks, find where (if anywhere) each
    required source_quote actually landed.

    Returns:
        {
            "per_quote_ranks": [3, None, 1],  # 1-indexed rank, or None if missing
            "full_coverage": False,  # True only if every quote was found
            "any_coverage": True,    # the OLD Phase 1/2 behavior, for comparison
        }

    any_coverage is kept deliberately alongside full_coverage - it's the OLD
    Phase 1/2 behavior, so a caller can report both side by side and show
    exactly how many questions the old any()-based metric called a hit vs.
    how many the new, stricter metric actually confirms. That gap is the
    headline number from the critique that started this redesign ("your
    scoring inflates results").
    """
    per_quote_ranks = []
    for quote in source_quotes:
        i = 0
        found = False
        for chunk in results:
            if quote in chunk["text"]:
                per_quote_ranks.append(i + 1)
                found = True
                break
            i += 1
        if not found:
            per_quote_ranks.append(None)
    full_coverage = not None in per_quote_ranks
    any_coverage = False
    for element in per_quote_ranks:
        if not element is None:
            any_coverage = True
            break
    result = {
        "per_quote_ranks": per_quote_ranks,
        "full_coverage": full_coverage,
        "any_coverage": any_coverage,
    }
    return result


def score_golden_set_coverage(index, golden_set: list[dict], k: int = 5) -> list[dict]:
    """Runs score_retrieval_coverage over every question in golden_set
    against `index.search(question, k)`.

    TODO: for each item, call index.search(item["question"], k=k), pass the
    results and item["source_quotes"] to score_retrieval_coverage, and
    attach the question/question_type alongside the result dict so a caller
    can later break this down by question_type (step #6 of the Phase 3
    plan) without re-running retrieval.
    """
    list_of_eval = []
    for item in golden_set:
        response = index.search(item["question"], k=k)
        result = score_retrieval_coverage(response, item["source_quotes"])
        result["question"] = item["question"]
        result["question_type"] = item["question_type"]
        list_of_eval.append(result)
    return list_of_eval
