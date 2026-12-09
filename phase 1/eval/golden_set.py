"""
Golden eval set for the Ensign Group / Cantex 8-K filing (+ press release
exhibit), hand-curated and grounded in verbatim quotes from the real fetched
source text (scratch/ensg_combined.txt) - every source_quote below was
verified to exist character-for-character in that file before being used
here, not reconstructed from memory.

Each item:
- question: the natural-language question
- expected_answer: the correct answer (a short reference string)
- source_quotes: list of verbatim substrings from the source document that
  contain the evidence for this answer. A list, not a single string, because
  a synthesis question may need evidence from more than one place. At eval
  time, check `quote in chunk["text"]` for each quote across the retrieved
  chunks - this works regardless of how the document was chunked, since it's
  checking for literal text, not a chunk ID or section label (which aren't
  stable across chunking runs - we proved this empirically with the PDF
  adapter's non-deterministic segmentation).
- question_type: "lookup" (one direct fact) | "synthesis" (combines facts
  from multiple places) | "trap" (tempts an overconfident wrong answer
  unless read carefully)
"""

GOLDEN_SET = [
    {
        "question": "What is the aggregate purchase price Ensign agreed to pay for the Cantex facilities?",
        "expected_answer": "Approximately $1.06 billion",
        "source_quotes": ["for an aggregate purchase price of approximately $1.06 billion"],
        "question_type": "lookup",
    },
    {
        "question": "How many licensed beds do the 38 acquired facilities comprise in total?",
        "expected_answer": "4,538 licensed beds",
        "source_quotes": ["The Facilities comprise an aggregate of 4,538 licensed beds"],
        "question_type": "lookup",
    },
    {
        "question": "How much is the Bridge Facility Ensign secured from Truist Bank to help fund the transaction?",
        "expected_answer": "Up to $600 million",
        "source_quotes": ["in an aggregate principal amount of up to $600 million"],
        "question_type": "lookup",
    },
    {
        "question": "Has the Cantex acquisition already closed?",
        # Trap: the deal is signed but NOT closed as of this filing (dated
        # Dec 2026) - closing is expected in the future (March 2027). A
        # system that conflates "agreement signed" with "deal closed" fails
        # this one.
        "expected_answer": "No - the agreement has been signed, but closing is expected on or about March 1, 2027, which had not occurred as of this filing.",
        "source_quotes": ["The Closing of the Transaction is expected to occur on or about March 1, 2027"],
        "question_type": "trap",
    },
    {
        "question": "Which firms are serving as financial advisors on this transaction?",
        "expected_answer": "Truist Securities and Citi Global Markets Inc.",
        "source_quotes": ["Truist Securities and Citi Global Markets Inc. are serving as financial advisors."],
        "question_type": "lookup",
    },
    {
        "question": "What net debt to adjusted EBITDA ratio does Ensign expect to have at closing?",
        "expected_answer": "Approximately 1.2x",
        "source_quotes": ["approximately 1.2x at closing"],
        "question_type": "lookup",
    },
    {
        "question": "What occupancy rate and skilled mix do the acquired facilities currently have?",
        "expected_answer": "78.7% occupancy and a 28.5% skilled mix",
        "source_quotes": ["With 78.7% occupancy and a 28.5% skilled mix"],
        "question_type": "lookup",
    },
    {
        "question": "How many real estate properties does Ensign currently own, and how many will it own once the Cantex deal closes?",
        # Synthesis: the "before" figure and "after" figure come from two
        # different parts of the press release - a system retrieving only
        # one of the two would give an incomplete or misleading answer.
        "expected_answer": "189 properties currently; 227 properties after closing.",
        "source_quotes": [
            "Ensign subsidiaries, including Standard Bearer, own 189 real estate assets.",
            "Ensign's owned real estate portfolio will increase to 227 properties nationwide",
        ],
        "question_type": "synthesis",
    },
    {
        "question": "Will Ensign retain ownership of the ancillary businesses included in this acquisition?",
        # Trap: surface reading of "acquiring ancillary businesses" implies
        # keeping them, but the filing explicitly says otherwise.
        "expected_answer": "No - Ensign expects to assign/sell these ancillary businesses to third parties and does not expect to retain any ownership interest in them.",
        "source_quotes": ["the Company and its affiliates do not expect to retain any ownership interest in such Ancillary Businesses."],
        "question_type": "trap",
    },
    {
        "question": "Who is Ensign's Chief Executive Officer, according to the press release?",
        "expected_answer": "Barry Port",
        "source_quotes": ["Barry Port, Ensign’s Chief Executive Officer"],
        "question_type": "lookup",
    },
]
