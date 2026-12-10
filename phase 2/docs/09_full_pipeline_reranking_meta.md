# Full-pipeline results: Reranked-RRF and Meta-RRF

Both methods run through the complete pipeline (retrieval → generation → all 3 judges)
on the same 57 questions, alongside the embedding-only and BM25 baselines from
[`01_bm25_vs_embedding.md`](01_bm25_vs_embedding.md):

| Method | Context Relevance | Groundedness | Answer Relevance |
|---|---|---|---|
| Embedding-only | 1.86 / 3 | 2.91 / 3 | 3.00 / 3 |
| BM25 | 2.09 / 3 | **3.00 / 3** | 3.00 / 3 |
| **Reranked-RRF** | **2.18 / 3** | **3.00 / 3** | 3.00 / 3 |
| Meta-RRF | 2.14 / 3 | 2.91 / 3 | 3.00 / 3 |

Reranked-RRF has the best Context Relevance of any method measured through the full
pipeline, with perfect Groundedness — consistent with it being the strongest
retrieval-only configuration before the HyDE-fusion experiments in
[`08_hyde_fusion.md`](08_hyde_fusion.md) surpassed it. Meta-RRF's retrieval is nearly as
good (2.14, ahead of BM25's 2.09) but its Groundedness drops back to 2.91 — matching
embedding-only's weakest score, worse than both BM25 and Reranked-RRF.

**This is a genuinely new finding, not just noise: retrieval quality and generation
honesty don't automatically track together.** Meta-RRF's better context didn't translate
into better-grounded answers. Checking exactly which questions caused the drop:

**Case 1 (Groundedness 0/3):** for a question asking whether Ensign's cash availability
alone is sufficient to cover the purchase price without the Bridge Facility, the
generated answer said *"the provided excerpts do not contain the information
requested."* The judge scored this **0**, not the expected "honest abstention = grounded"
pattern — because the retrieved excerpts actually *did* contain substantial relevant
information (cash availability figures, and that the deal is being funded via a
combination of cash, credit, and new debt, implying the cash alone isn't sufficient).
The judge's own reasoning: *"the answer is misleading. It doesn't accurately reflect
that the excerpts do provide information on funding sources and related financial
details."*

**Case 2 (Groundedness 1/3):** for a question about the "retain" ambiguity (Phase 1's
multi_hop question about two different uses of the word "retain" in the filing), the
generated answer correctly identified one supported usage but then made an *inference*
about a second usage's meaning that wasn't directly stated in any excerpt — a partial,
genuine hallucination beyond what the retrieved text actually supports.

**This refines a claim made earlier in Phase 1's README** ("a groundedness judge should
score an honest 'I don't know' as grounded, even though it doesn't answer the question
— it makes no unsupported claims"). That claim implicitly assumed the excerpts genuinely
lack the needed information. Case 1 shows the more precise version: **an abstention is
grounded only when the excerpts genuinely lack the information** — if the excerpts
contain substantial relevant material and the model claims "not enough information"
anyway, that claim about the *state of the evidence* is itself inaccurate, and a careful
judge (reasoning before scoring, as this project's `judge.py` does) will catch it rather
than reflexively rewarding every abstention.

See `../eval/full_pipeline_results_reranked_rrf.md` and
`../eval/full_pipeline_results_meta_rrf.md` for the complete per-question reports.
