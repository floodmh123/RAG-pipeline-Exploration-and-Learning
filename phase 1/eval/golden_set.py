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
- question_type: one of the types below. The first three are this set's
  original vocabulary; the rest were added later, grounded in published RAG
  evaluation benchmarks (CRAG, MultiHop-RAG, TRIAD) rather than invented
  ad hoc - see phase 1/README.md for the taxonomy and sourcing.
    "lookup" - one direct, explicitly stated fact.
    "synthesis" - combines facts stated in more than one place.
    "trap" - tempts an overconfident wrong answer unless read carefully
      (kept as the original catch-all for the first 2 trap questions below;
      newer trap-like questions use the more specific types below instead).
    "comparison" - requires comparing two or more retrieved facts/values.
    "aggregation" - requires counting or listing every instance of
      something scattered across the document, not just finding one fact.
    "multi_hop" - requires chaining two or more facts from different parts
      of the document to reach a conclusion that is not itself stated
      anywhere as a single sentence.
    "temporal" - requires reasoning about dates, sequence, or whether an
      event has or hasn't happened yet by a given point in time.
    "false_premise" - the question's premise contradicts the document; the
      correct answer corrects the premise, not just answers "I don't know."

NOTE ON COVERAGE: this document is short (~30,000 characters), and not
every category has 10 genuinely distinct, non-contrived instances available
in it without forcing repetition. lookup, temporal, and false_premise scale
well here (the document has many discrete facts, several date relationships,
and nearly any true fact can be inverted into a false premise). comparison
and multi_hop are structurally scarce in a single short filing - there are
only a handful of genuinely meaningful numeric pairs to compare, and only a
few places where two separate facts combine into a conclusion neither
states alone. Rather than pad those two categories with near-duplicate or
trivial questions to hit a target count, fewer high-quality questions were
written for them - see phase 1/README.md for this tradeoff.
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

    # --- lookup (additional, scaled up per the question-type taxonomy) ---
    {
        "question": "What is Ensign's SEC Commission File Number?",
        "expected_answer": "001-33757",
        "source_quotes": ["001-33757"],
        "question_type": "lookup",
    },
    {
        "question": "In what state is Ensign incorporated?",
        "expected_answer": "Delaware",
        "source_quotes": ["Delaware 001-33757"],
        "question_type": "lookup",
    },
    {
        "question": "What is Ensign's stock ticker symbol and which exchange does it trade on?",
        "expected_answer": "ENSG, on the Nasdaq Global Select Market",
        "source_quotes": ["Common Stock, par value $0.001 per share ENSG Nasdaq Global Select Market"],
        "question_type": "lookup",
    },
    {
        "question": "What date is listed as the Form 8-K's date of earliest reported event?",
        "expected_answer": "December 8, 2026",
        "source_quotes": ["Date of earliest event reported): December 8, 2026"],
        "question_type": "lookup",
    },
    {
        "question": "Who is Ensign's Chief Investment Officer and President of Standard Bearer?",
        "expected_answer": "Chad Keetch",
        "source_quotes": ["Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer"],
        "question_type": "lookup",
    },
    {
        "question": "Who is the Managing Partner of Cantex?",
        "expected_answer": "Peter A. Longo",
        "source_quotes": ["Peter A. Longo, Managing Partner of Cantex"],
        "question_type": "lookup",
    },
    {
        "question": "Who is the President of Keystone Care LLC?",
        "expected_answer": "Andy Ashton",
        "source_quotes": ["Andy Ashton, President of Keystone Care LLC"],
        "question_type": "lookup",
    },
    {
        "question": "In what year was Cantex founded?",
        "expected_answer": "1978",
        "source_quotes": ["a privately owned Texas operator founded in 1978"],
        "question_type": "lookup",
    },
    {
        "question": "Across how many states does Ensign's overall healthcare portfolio operate?",
        "expected_answer": "18 states",
        "source_quotes": ["across 18 states"],
        "question_type": "lookup",
    },
    {
        "question": "How many real estate assets do Ensign and its subsidiaries (including Standard Bearer) currently own?",
        "expected_answer": "189 real estate assets",
        "source_quotes": ["Ensign subsidiaries, including Standard Bearer, own 189 real estate assets."],
        "question_type": "lookup",
    },
    {
        "question": "What percentage of Cantex's operations are rated 4 or 5 stars for Quality Measures, and what is the average star rating?",
        "expected_answer": "Over 86% rated 4 or 5 stars, with an average of 4.3 stars",
        "source_quotes": ["over 86% of their operations rated 4 or 5 stars for Quality Measures, with an average of 4.3 stars"],
        "question_type": "lookup",
    },
    {
        "question": "What is the data source cited for Cantex's clinical quality results?",
        "expected_answer": "CMS Care Compare Five-Star Quality Rating System, September 2026",
        "source_quotes": ["The data source for clinical results is from CMS Care Compare Five-Star Quality Rating System, September 2026."],
        "question_type": "lookup",
    },
    {
        "question": "Which four Texas metro areas are named as locations of Cantex's facilities?",
        "expected_answer": "Dallas–Fort Worth, Houston, San Antonio, and Austin",
        "source_quotes": ["Dallas–Fort Worth, Houston, San Antonio and Austin"],
        "question_type": "lookup",
    },
    {
        "question": "What is Ensign's corporate address?",
        "expected_answer": "29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675",
        "source_quotes": ["29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675"],
        "question_type": "lookup",
    },
    {
        "question": "How much cumulative revenue are the acquired facilities expected to contribute from the acquisition date through 2028?",
        "expected_answer": "More than $1 billion",
        "source_quotes": ["expected to contribute more than $1 billion of cumulative revenue from the anticipated acquisition date through 2028"],
        "question_type": "lookup",
    },
    {
        "question": "Which bank is providing the Bridge Facility financing?",
        "expected_answer": "Truist Bank",
        "source_quotes": ["with Truist Bank (the “Commitment Party”)"],
        "question_type": "lookup",
    },
    {
        "question": "Who signed the Form 8-K on Ensign's behalf, and in what role?",
        "expected_answer": "Chad A. Keetch, Chief Investment Officer",
        "source_quotes": ["/s/ Chad A. Keetch Chad A. Keetch Chief Investment Officer"],
        "question_type": "lookup",
    },
    {
        "question": "Which 18 states does Ensign's independent operating subsidiaries' healthcare footprint span?",
        "expected_answer": "Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington, and Wisconsin",
        "source_quotes": ["Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington and Wisconsin"],
        "question_type": "lookup",
    },

    # --- temporal ---
    {
        "question": "Was the Purchase Agreement signed before or after the press release announcing it was issued?",
        "expected_answer": "Before - the Purchase Agreement was signed on December 8, 2026, one day before the press release was issued on December 9, 2026.",
        "source_quotes": [
            "On December 8, 2026, the Company, through certain subsidiaries",
            "On December 9, 2026, The Ensign Group, Inc. (\"Ensign\" or the \"Company\") issued a press release announcing the execution of the Purchase Agreement",
        ],
        "question_type": "temporal",
    },
    {
        "question": "Will Ensign issue its 2027 annual guidance before or after the Cantex transaction's expected closing date?",
        "expected_answer": "Before - guidance is expected in February 2027, while closing is expected on or about March 1, 2027.",
        "source_quotes": [
            "Consistent with its standard practice, Ensign expects to issue its 2027 annual guidance in February 2027.",
            "The parties expect the Transaction to close on or about March 1, 2027",
        ],
        "question_type": "temporal",
    },
    {
        "question": "Has the Cantex transaction closed as of the date this Form 8-K was filed?",
        "expected_answer": "No - closing is expected on or about March 1, 2027, and the filing itself states there is no assurance the Transaction will be completed on the anticipated timeline or at all.",
        "source_quotes": ["There can be no assurance that the Transaction will be completed on the anticipated timeline or at all."],
        "question_type": "temporal",
    },
    {
        "question": "How long had Ensign already been operating in Texas before announcing this acquisition?",
        "expected_answer": "More than 25 years",
        "source_quotes": ["The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years."],
        "question_type": "temporal",
    },
    {
        "question": "Is the $1.0+ billion cash/credit availability figure measured as of a date before or after the Purchase Agreement was signed?",
        "expected_answer": "Before - the figure is as of September 30, 2026, and the Purchase Agreement was signed over two months later, on December 8, 2026.",
        "source_quotes": ["Ensign currently has over $1.0 billion in combined cash and availability on its amended Credit Facility as of September 30, 2026."],
        "question_type": "temporal",
    },
    {
        "question": "Does the fiscal year covered by the Annual Report on Form 10-K referenced in this filing end before or after the Purchase Agreement was signed?",
        "expected_answer": "Before - the referenced 10-K covers the year ended December 31, 2025, nearly a year before the December 8, 2026 signing.",
        "source_quotes": ["its Annual Report on Form 10-K for the year ended December 31, 2025"],
        "question_type": "temporal",
    },
    {
        "question": "Roughly how long had Cantex operated before this transaction, based on the press release's own characterization?",
        "expected_answer": "Nearly 50 years (Cantex was founded in 1978, and the press release itself calls it a \"Nearly 50-Year Cantex Legacy\").",
        "source_quotes": ["Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates"],
        "question_type": "temporal",
    },

    # --- false_premise ---
    {
        "question": "The filing identifies Barry Port as Ensign's Chief Financial Officer. What is his actual title?",
        "expected_answer": "That premise is incorrect - Barry Port is identified as Ensign's Chief Executive Officer (CEO), not CFO. The filing does not name a CFO.",
        "source_quotes": ["Barry Port, Ensign’s Chief Executive Officer"],
        "question_type": "false_premise",
    },
    {
        "question": "The filing describes Cantex as a publicly traded company. Which stock exchange does it trade on?",
        "expected_answer": "That premise is incorrect - the filing describes Cantex as a privately owned Texas operator, not a publicly traded company, so it does not trade on any exchange.",
        "source_quotes": ["a privately owned Texas operator founded in 1978"],
        "question_type": "false_premise",
    },
    {
        "question": "According to the filing, the Cantex facilities being acquired are located in Florida. Which cities are they in?",
        "expected_answer": "That premise is incorrect - the facilities are located in Texas, not Florida (specifically in the Dallas–Fort Worth, Houston, San Antonio, and Austin metro areas).",
        "source_quotes": ["in each case located in Texas"],
        "question_type": "false_premise",
    },
    {
        "question": "The press release states Citi provided the $600 million Bridge Facility. Which bank actually provided it?",
        "expected_answer": "That premise is incorrect - Truist Bank provided the Bridge Facility. Citi Global Markets Inc. is named only as one of the transaction's financial advisors, not the Bridge Facility lender.",
        "source_quotes": ["with Truist Bank (the “Commitment Party”)"],
        "question_type": "false_premise",
    },
    {
        "question": "The filing states the Transaction has already closed. When did the closing occur?",
        "expected_answer": "That premise is incorrect - the Transaction had not closed as of this filing; closing is expected on or about March 1, 2027.",
        "source_quotes": ["There can be no assurance that the Transaction will be completed on the anticipated timeline or at all."],
        "question_type": "false_premise",
    },
    {
        "question": "According to the press release, Ensign plans to retain ownership of all the ancillary businesses being acquired. Which ones will it keep?",
        "expected_answer": "That premise is incorrect - Ensign and its affiliates do not expect to retain ownership of any of the Ancillary Businesses; they expect to assign/sell them to unaffiliated third parties.",
        "source_quotes": ["the Company and its affiliates do not expect to retain any ownership interest in such Ancillary Businesses"],
        "question_type": "false_premise",
    },
    {
        "question": "The filing describes this as Ensign's first entry into the Texas market. How long has Ensign operated there previously?",
        "expected_answer": "That premise is incorrect - this is not Ensign's first entry into Texas; the filing states Ensign has successfully operated there for more than 25 years already.",
        "source_quotes": ["The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years."],
        "question_type": "false_premise",
    },
    {
        "question": "The filing states the aggregate purchase price for the Cantex facilities is $600 million. What will actually be paid at closing?",
        "expected_answer": "That premise is incorrect - $600 million is the size of the Bridge Facility financing, not the purchase price. The aggregate purchase price is approximately $1.06 billion.",
        "source_quotes": ["in an aggregate principal amount of up to $600 million", "for an aggregate purchase price of approximately $1.06 billion"],
        "question_type": "false_premise",
    },
    {
        "question": "The filing names Chad Keetch as Cantex's Managing Partner. Who actually holds that role?",
        "expected_answer": "That premise is incorrect - Peter A. Longo is Cantex's Managing Partner. Chad Keetch is Ensign's Chief Investment Officer and President of Standard Bearer.",
        "source_quotes": ["Peter A. Longo, Managing Partner of Cantex"],
        "question_type": "false_premise",
    },
    {
        "question": "The filing guarantees all 38 Cantex facilities will be included in the final transaction with no possibility of exclusion. Is that accurate?",
        "expected_answer": "That premise is incorrect - the Purchase Agreement allows for a potential adjustment excluding up to three Facilities that are subject to third-party rights of first refusal and/or offer.",
        "source_quotes": ["a potential adjustment to exclude up to three Facilities that are subject to rights of first refusal and/or offer by third parties"],
        "question_type": "false_premise",
    },

    # --- aggregation ---
    {
        "question": "How many named individuals are quoted with direct statements in the press release, and who are they?",
        "expected_answer": "4 - Barry Port (Ensign's CEO), Chad Keetch (Ensign's CIO and President of Standard Bearer), Andy Ashton (President of Keystone Care LLC), and Peter A. Longo (Managing Partner of Cantex).",
        "source_quotes": [
            "Barry Port, Ensign’s Chief Executive Officer",
            "Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer",
            "Andy Ashton, President of Keystone Care LLC",
            "Peter A. Longo, Managing Partner of Cantex",
        ],
        "question_type": "aggregation",
    },
    {
        "question": "How many exhibits are listed in Item 9.01 of this Form 8-K, and what are they?",
        "expected_answer": "3 - Exhibit 99.1 (Press Release), Exhibit 99.2 (Investor Presentation), and Exhibit 104 (Cover Page Interactive Data File).",
        "source_quotes": [
            "99.1 Press Release of the Company dated December 9, 2026 (furnished pursuant to Item 7.01).",
            "99.2 Investor Presentation of the Company dated December 9, 2026 (furnished pursuant to Item 7.01).",
            "104 Cover Page Interactive Data File",
        ],
        "question_type": "aggregation",
    },
    {
        "question": "How many distinct closing conditions are explicitly enumerated for the Transaction?",
        "expected_answer": "3 - (i) receipt of required regulatory approvals, (ii) absence of any governmental order prohibiting the Transaction, and (iii) satisfaction of certain other conditions in the Purchase Agreement.",
        "source_quotes": ["including (i) the receipt of required regulatory approvals with respect to the Facilities, (ii) the absence of any governmental order prohibiting the consummation of the Transaction, and (iii) the satisfaction of certain other conditions set forth in the Purchase Agreement"],
        "question_type": "aggregation",
    },
    {
        "question": "How many distinct Transaction-specific risk factors are listed in the Forward-Looking Statements section (not counting the broader ongoing-business risks listed separately)?",
        "expected_answer": "7 - risk the Transaction doesn't close on time or at all; risk required regulatory approvals aren't obtained/are delayed/conditioned; risk the final number of facilities differs due to third-party rights; financing/indebtedness risk; integration/retention risk; risk anticipated benefits aren't realized; and diversion of management attention.",
        "source_quotes": ["the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and the Company’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations."],
        "question_type": "aggregation",
    },

    # --- comparison (structurally scarce in this document - see note above) ---
    {
        "question": "Is Ensign's current combined cash and credit availability (over $1.0 billion) enough on its own to cover the entire ~$1.06 billion purchase price, without the Bridge Facility?",
        "expected_answer": "No - just over $1.0 billion is slightly less than the ~$1.06 billion purchase price, which is consistent with why Ensign also arranged the $600 million Bridge Facility and other debt financing.",
        "source_quotes": [
            "Ensign currently has over $1.0 billion in combined cash and availability on its amended Credit Facility as of September 30, 2026.",
            "for an aggregate purchase price of approximately $1.06 billion",
        ],
        "question_type": "comparison",
    },
    {
        "question": "Is the $600 million Bridge Facility large enough by itself to cover the full ~$1.06 billion purchase price?",
        "expected_answer": "No - $600 million is less than $1.06 billion; the filing states the Bridge Facility will be used together with other sources of funds, not alone.",
        "source_quotes": [
            "in an aggregate principal amount of up to $600 million",
            "for an aggregate purchase price of approximately $1.06 billion",
        ],
        "question_type": "comparison",
    },
    {
        "question": "Does Ensign's existing portfolio of healthcare operations (418) outnumber the skilled nursing facilities it is acquiring from Cantex (38)?",
        "expected_answer": "Yes, by a large margin - 418 existing operations versus 38 facilities being acquired.",
        "source_quotes": [
            "Ensign's growing portfolio consists of 418 healthcare operations",
            "The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.",
        ],
        "question_type": "comparison",
    },
    {
        "question": "Will Ensign's real estate portfolio be larger after the Cantex deal closes than it is today, and by how much?",
        "expected_answer": "Yes - from 189 properties currently to 227 after closing, an increase of 38 (matching the number of facilities being acquired, assuming none are excluded).",
        "source_quotes": [
            "Ensign subsidiaries, including Standard Bearer, own 189 real estate assets.",
            "Ensign's owned real estate portfolio will increase to 227 properties nationwide.",
        ],
        "question_type": "comparison",
    },

    # --- multi_hop (structurally scarce in this document - see note above) ---
    {
        "question": "Is Ensign entering a brand-new market with this acquisition, or deepening an existing presence?",
        "expected_answer": "Deepening an existing presence - the filing states the acquisition \"expands\" Ensign's presence in Texas, where it has already operated successfully for more than 25 years; it is not Ensign's first Texas operation.",
        "source_quotes": ["The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years."],
        "question_type": "multi_hop",
    },
    {
        "question": "Is the stated post-closing real estate figure of 227 properties guaranteed, or could the actual final number be lower?",
        "expected_answer": "It could be lower - the Purchase Agreement allows for a potential adjustment excluding up to three Facilities subject to third-party rights of first refusal/offer, so if any are excluded, the final post-closing property count could be less than 227.",
        "source_quotes": [
            "a potential adjustment to exclude up to three Facilities that are subject to rights of first refusal and/or offer by third parties",
            "Ensign's owned real estate portfolio will increase to 227 properties nationwide.",
        ],
        "question_type": "multi_hop",
    },
    {
        "question": "The filing uses the word \"retain\" in two different contexts regarding this transaction. What are they, and could they be confused with each other?",
        "expected_answer": "Yes, easily confused: one usage says Ensign expects to retain substantial liquidity and financial flexibility (a financial-health statement); the other says Ensign does NOT expect to retain any ownership interest in the Ancillary Businesses (an ownership statement). The two are unrelated, but a careless reading could wrongly assume \"retain\" means the same thing both times.",
        "source_quotes": [
            "Ensign expects to retain substantial liquidity and financial flexibility following closing",
            "the Company and its affiliates do not expect to retain any ownership interest in such Ancillary Businesses",
        ],
        "question_type": "multi_hop",
    },
    {
        "question": "Would Ensign's 2027 annual guidance, issued in February 2027, already reflect the financial impact of the Cantex acquisition?",
        "expected_answer": "Likely not fully, or not at all - the guidance is expected in February 2027, before the Transaction's expected closing date of on or about March 1, 2027, so the acquisition would not yet have closed when the initial guidance is issued.",
        "source_quotes": [
            "Consistent with its standard practice, Ensign expects to issue its 2027 annual guidance in February 2027.",
            "The parties expect the Transaction to close on or about March 1, 2027",
        ],
        "question_type": "multi_hop",
    },
]
