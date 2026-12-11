# BM25 (Phase 3 scoring redesign) - Full Pipeline Report (Phase 3: Coverage + Claims + Judging)

> **Note:** a question's `Per-quote ranks` and its generated answer's inline `[cites]` are NOT the same thing, and their counts will often differ - this is expected. `Per-quote ranks` checks the golden set's fixed, verbatim `source_quotes` against the retrieved chunks by exact substring match. A claim's `[cites]` is the generator's own judgment about which retrieved chunks support it, and can reasonably include several chunks that restate the same fact in different wording. See README.md's Retrieval coverage section for a worked example.

## [1] What is the aggregate purchase price Ensign agreed to pay for the Cantex facilities?

**Expected answer:** Approximately $1.06 billion

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [4]

### Retrieved chunks

**[1] Purchase Agreement Obligations**

diaries under the Purchase Agreement, including the obligation to pay the purchase price.

**[2] Guaranty Details**

In connection with the execution of the Purchase Agreement, the Company delivered to the Seller a guaranty of the payment and performance obligations of its subsidiaries under the Purchase Agreement, including the obligation to pay the purchase price.

**[3] Purchase Agreement**

Ensign entered into an Asset Purchase and Sale Agreement (the “Purchase Agreement”), through which certain of our subsidiaries agreed to acquire the real estate and certain related assets of Cantex.

**[4] Purchase Agreement Details**

Item 8.01. Other Events. On December 8, 2026, the Company, through certain subsidiaries including subsidiaries of Standard Bearer Healthcare REIT, Inc. ("Standard Bearer"), Ensign's captive real estate company, entered into an Asset Purchase and Sale Agreement (the "Purchase Agreement") with certain sellers identified in the Purchase Agreement, (individually and collectively, the "Seller"), pursuant to which the Company's subsidiaries agreed to acquire the real estate and certain related assets associated with 38 skilled nursing facilities (collectively, the "Facilities"), and certain ancillary businesses, in each case located in Texas (the “Transaction”), for an aggregate purchase price of approximately $1.06 billion, payable at the closing of the Transaction (as defined below) (the “Closing”), subject to certain customary adjustments as provided in the Purchase Agreement as well as a potential adjustment to exclude up to three Facilities that are subject to rights of first refusal and/or offer by third parties.

**[5] Transaction Details**

Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

### Generated answer

The aggregate purchase price Ensign agreed to pay for the Cantex facilities is approximately $1.06 billion. [4]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The aggregate purchase price Ensign agreed to pay for the Cantex facilities is approximately $1.06 billion. — The excerpt explicitly states that Ensign's subsidiaries agreed to acquire the facilities for an aggregate purchase price of approximately $1.06 billion. Therefore, the claim is fully supported by the information in the excerpt.
- Old (holistic, superseded): 3/3 — The answer states that 'The aggregate purchase price Ensign agreed to pay for the Cantex facilities is approximately $1.06 billion.' This claim is directly supported by the provided excerpts, specifically excerpt [4], which confirms the purchase price agreed upon in the Purchase Agreement. No claims in the answer are unsupported or contradict the excerpts. Therefore, every claim made in the answer is grounded in the excerpts provided.

### Other judge scores

- **Context Relevance:** 5/5 — Excerpt 4 specifically provides the aggregate purchase price that Ensign agreed to pay for the Cantex facilities, stating it is approximately $1.06 billion. This excerpt directly answers the question, making it highly relevant.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing the specific aggregate purchase price that Ensign agreed to pay for the Cantex facilities, fulfilling the request for that information.

---

## [2] How many licensed beds do the 38 acquired facilities comprise in total?

**Expected answer:** 4,538 licensed beds

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [3]

### Retrieved chunks

**[1] Strategic Acquisition**

The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[2] Transaction Details**

Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[3] Facilities Information**

The Facilities comprise an aggregate of 4,538 licensed beds, and the Company believes that the acquisition of the Facilities will add a strategic, premier portfolio distinguished by a strong track record of clinical excellence, solid operating performance and competitively positioned well-maintained physical plants.

**[4] Specific Risks**

These risks and uncertainties relate to Ensign’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and Ensign’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[5] Risk Factors**

These risks and uncertainties relate to the Company’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and the Company’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

### Generated answer

The 38 skilled nursing facilities comprise a total of 4,538 licensed beds. [1, 2, 3]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The 38 skilled nursing facilities comprise a total of 4,538 licensed beds. — The excerpts clearly support the claim by stating that the transaction is expected to add 38 skilled nursing facilities with a total of 4,538 licensed beds. This information is directly mentioned in the cited excerpts, confirming the specifics of the claim without contradiction.
- Old (holistic, superseded): 3/3 — Every claim in the answer is directly supported by excerpts [1], [2], and [3]. The answer accurately states that there are 38 skilled nursing facilities with a total of 4,538 licensed beds, which is confirmed by the information in the excerpts. Therefore, the answer is grounded in the provided excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts contain repeated information regarding the total number of licensed beds across the 38 acquired facilities. Specifically, excerpts [1], [2], and [3] consistently indicate that these facilities comprise a total of 4,538 licensed beds. This directly answers the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing the total number of licensed beds for the 38 acquired facilities, which is the specific information requested.

---

## [3] How much is the Bridge Facility Ensign secured from Truist Bank to help fund the transaction?

**Expected answer:** Up to $600 million

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Financing Arrangements**

Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, including entering into a commitment letter (the “Bridge Commitment Letter”) with Truist Bank (the “Commitment Party”), which provides for a senior secured two-year bridge term loan credit facility (the “Bridge Facility”) in an aggregate principal amount of up to $600 million, subject to the terms and conditions set forth therein.

**[2] Documentation Note**

It does not purport to be complete and is subject to the terms and conditions of the Bridge Commitment Letter, and definitive documentation for the Bridge Facility, if entered into, may contain terms that differ from those described above.

**[3] Bridge Summary**

The foregoing description of the Bridge Commitment Letter and the Bridge Facility is a summary only.

**[4] Funding Conditions**

The Bridge Facility is subject to customary conditions precedent to funding, including the consummation of the Transaction materially in accordance with the terms of the Purchase Agreement and other customary funding conditions for facilities of this type.

**[5] Funding Expectations**

Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings.

### Generated answer

The Bridge Facility is up to $600 million. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The Bridge Facility is up to $600 million. — The excerpt clearly states that the Bridge Facility has an aggregate principal amount of up to $600 million, which directly supports the claim.
- Old (holistic, superseded): 3/3 — The answer makes a claim about the Bridge Facility being up to $600 million, which is directly supported by excerpt [1]. All claims in the answer are found in the excerpts provided and are accurately reflected.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt explicitly states that Ensign has entered into a commitment letter with Truist Bank for a senior secured two-year bridge term loan credit facility in an aggregate principal amount of up to $600 million. This directly answers the question about how much is secured from Truist Bank. The other excerpts provide additional context but do not alter the main relevant information given in the first excerpt.
- **Answer Relevance:** 5/5 — The answer directly addresses the specific question regarding the amount of the Bridge Facility secured from Truist Bank. It provides the exact figure requested, thereby completely answering the question.

---

## [4] Has the Cantex acquisition already closed?

**Expected answer:** No - the agreement has been signed, but closing is expected on or about March 1, 2027, which had not occurred as of this filing.

*Type: trap*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Acquisition Impact**

The acquisition expands the Company's presence in Texas, where the Company has successfully

**[2] Geographic Expansion**

The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years.

**[3] Facility Investments**

Cantex has made significant investments into their facilities with modern, recently built or renovated communities, located in the fast-growing, high-density metros of Dallas–Fort Worth, Houston, San Antonio and Austin.

**[4] Transaction Details**

Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[5] Clinical Excellence**

Cantex has a strong record of clinical excellence with over 86% of their operations rated 4 or 5 stars for Quality Measures, with an average of 4.3 stars.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain sufficient information to answer a question, and it does not make any unsupported claims. Each part of the answer aligns with the content of the excerpts, which focus on acquisition impact, geographic presence, facility investments, transaction details, and clinical excellence. Therefore, the answer is fully grounded.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts provide information about the Cantex acquisition and its impacts, but none specify whether the acquisition has closed or not. Therefore, while they relate to the acquisition, they do not directly answer the question regarding its closure status.
- **Answer Relevance:** 5/5 — The answer accurately states that the necessary information to determine whether the Cantex acquisition has closed is not present in the provided excerpts. This is a direct and relevant response to the question asked.

---

## [5] Which firms are serving as financial advisors on this transaction?

**Expected answer:** Truist Securities and Citi Global Markets Inc.

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Financial Advisors**

Advisors Truist Securities and Citi Global Markets Inc. are serving as financial advisors.

**[2] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

**[3] Management's Expectations**

These statements are based on management’s current expectations, assumptions and beliefs about the Transaction, the Company’s business and industry and other matters discussed in this Current Report on Form 8-K.

**[4] Statement Basis**

These statements are based on management's current expectations, assumptions and beliefs about the Transaction, Ensign's business and industry and other matters discussed in this press release.

**[5] Strength Statement**

“We are entering this Transaction from a position of real strength,” said Mr. Port.

### Generated answer

Truist Securities is serving as a financial advisor. [1]
Citi Global Markets Inc. is serving as a financial advisor. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Truist Securities is serving as a financial advisor. — The excerpt explicitly names Truist Securities as one of the financial advisors, thereby directly supporting the claim without any added specificity or details that would lead to imprecision.
  - 5/5 — Citi Global Markets Inc. is serving as a financial advisor. — The excerpt clearly states that Citi Global Markets Inc. is serving as a financial advisor along with Truist Securities. There is no contradiction or additional detail that changes the meaning of the claim.
- Old (holistic, superseded): 3/3 — The claims made in the answer are directly supported by the provided excerpt [1], which states that both Truist Securities and Citi Global Markets Inc. are serving as financial advisors. Therefore, every claim in the answer is backed by the excerpt, leading to a grounded and accurate response.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt explicitly identifies Truist Securities and Citi Global Markets Inc. as financial advisors for the transaction, which directly answers the question. The other excerpts do not provide relevant information regarding the financial advisors. Therefore, the first excerpt is sufficient to give a complete answer.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by naming specific firms (Truist Securities and Citi Global Markets Inc.) that are serving as financial advisors on the transaction. It appears to be complete and on-topic.

---

## [6] What net debt to adjusted EBITDA ratio does Ensign expect to have at closing?

**Expected answer:** Approximately 1.2x

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Balance Sheet Expectations**

Following the Transaction, Ensign expects to maintain a strong balance sheet, with net debt to adjusted EBITDA of approximately 1.2x at closing.

**[2] Post-Transaction Outlook**

Following the Transaction, Ensign expects to maintain a strong balance sheet, with net debt to adjusted EBITDA** of approximately 1.2x at closing.

**[3] Balance Sheet Expectations**

Ensign expects to continue to maintain a strong balance sheet following the acquisition with net debt to adjusted EBITDA** of approximately 1.2x at closing, leaving ample liquidity to fund future growth and to invest in existing operations.

**[4] Financial Calculations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA** contribution, which is expected to

**[5] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

### Generated answer

Ensign expects to maintain a net debt to adjusted EBITDA ratio of approximately 1.2x at closing. [1]
Ensign expects to maintain a strong balance sheet following the acquisition with net debt to adjusted EBITDA of approximately 1.2x at closing. [3]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign expects to maintain a net debt to adjusted EBITDA ratio of approximately 1.2x at closing. — The cited excerpt explicitly states that "Ensign expects to maintain a strong balance sheet, with net debt to adjusted EBITDA of approximately 1.2x at closing," which matches the claim exactly.
  - 5/5 — Ensign expects to maintain a strong balance sheet following the acquisition with net debt to adjusted EBITDA of approximately 1.2x at closing. — The excerpt directly states that Ensign expects to maintain a strong balance sheet following the acquisition with net debt to adjusted EBITDA of approximately 1.2x at closing. This aligns perfectly with the claim without any discrepancies.
- Old (holistic, superseded): 3/3 — The claims made in the answer are directly supported by the excerpts. Both excerpts [1], [2], and [3] explicitly state that Ensign expects to maintain a net debt to adjusted EBITDA ratio of approximately 1.2x at closing, and they describe the expectation of maintaining a strong balance sheet as a result. Therefore, all claims in the answer are grounded in the provided excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — All excerpts (1-3) provide the specific net debt to adjusted EBITDA ratio that Ensign expects at closing, which is 1.2x. This answers the question directly. Excerpts 4 and 5 discuss calculations related to debt but do not provide relevant information about the expected ratio. Therefore, the excerpts that do provide relevant information clearly answer the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question about the expected net debt to adjusted EBITDA ratio for Ensign at closing, providing a specific figure of approximately 1.2x. It is clear, complete, and directly relevant to the question asked.

---

## [7] What occupancy rate and skilled mix do the acquired facilities currently have?

**Expected answer:** 78.7% occupancy and a 28.5% skilled mix

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Occupancy and Growth**

With 78.7% occupancy and a 28.5% skilled mix, these facilities are well positioned to grow census and serve higher-acuity patients as we plan to apply Ensign's proven clinical and operational practices that have driven performance across our portfolio.

**[2] Specific Risks**

These risks and uncertainties relate to Ensign’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and Ensign’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[3] Risk Factors**

These risks and uncertainties relate to the Company’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and the Company’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[4] Revenue Expectations**

Subject to closing, the acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the anticipated acquisition date through 2028 and be accretive to net income and fully-diluted EPS for the full year 2028.

**[5] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

### Generated answer

The acquired facilities currently have an occupancy rate of 78.7%. [1]
The acquired facilities currently have a skilled mix of 28.5%. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The acquired facilities currently have an occupancy rate of 78.7%. — The excerpt explicitly states that the facilities have an occupancy rate of 78.7%, which directly supports the claim without any additional details or qualifiers needed. Therefore, the claim is fully supported by the provided information.
  - 5/5 — The acquired facilities currently have a skilled mix of 28.5%. — The excerpt explicitly states that the skilled mix of the facilities is 28.5%, which directly supports the claim that the acquired facilities currently have a skilled mix of 28.5%. There is no contradiction or imprecision in the phrasing.
- Old (holistic, superseded): 3/3 — The answer contains two claims: the occupancy rate of 78.7% and the skilled mix of 28.5%. Both of these claims are directly supported by the provided excerpts, particularly excerpt [1] which explicitly states these statistics. Therefore, every claim in the answer is clearly supported by the excerpts. 

### Other judge scores

- **Context Relevance:** 5/5 — Excerpt 1 provides the specific occupancy rate of 78.7% and the skilled mix of 28.5% for the acquired facilities, directly answering the question. The other excerpts do not provide relevant data regarding occupancy rates or skilled mixes. Therefore, they are not useful in the context of the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing both the occupancy rate and the skilled mix of the acquired facilities. The information is clear and complete, responding directly to what was asked.

---

## [8] How many real estate properties does Ensign currently own, and how many will it own once the Cantex deal closes?

**Expected answer:** 189 properties currently; 227 properties after closing.

*Type: synthesis*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [2, 1]

### Retrieved chunks

**[1] Real Estate Acquisition**

Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real estate portfolio will increase to 227 properties nationwide.

**[2] Real Estate Assets**

Ensign subsidiaries, including Standard Bearer, own 189 real estate assets.

**[3] Real Estate Acquisition**

 Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real

**[4] Cantex Partner Statement**

Peter A. Longo, Managing Partner of Cantex, noted, “We’ve spent many years carefully building the premier post-acute portfolio in Texas and could not be more honored to join hands with Ensign in this transaction to have these special assets become part of the Ensign family.

**[5] Ancillary Agreement Conditions**

The Ancillary Business Purchase Agreements contain their own closing conditions and the Closing is not conditioned on, and will not be delayed by, the closing of the transactions contemplated by the Ancillary Business Purchase Agreements.

### Generated answer

Ensign currently owns 189 real estate assets. [2]
Once the Cantex deal closes, Ensign will own 227 properties nationwide. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign currently owns 189 real estate assets. — The cited excerpt states that Ensign subsidiaries, which includes Standard Bearer, own 189 real estate assets. This directly supports the claim that Ensign currently owns 189 real estate assets as it specifies the exact number without additional context or qualifiers.
  - 5/5 — Once the Cantex deal closes, Ensign will own 227 properties nationwide. — The excerpt directly states that after the closing of the Cantex deal, Ensign's owned real estate portfolio will increase to 227 properties nationwide. This supports the claim exactly as stated.
- Old (holistic, superseded): 3/3 — The answer correctly states that Ensign currently owns 189 real estate assets, which is supported by excerpt [2]. It also accurately notes that once the Cantex deal closes, Ensign will own 227 properties nationwide, as this information is supported by excerpt [1]. Additionally, there are no unsupported claims in the answer; it simply provides factual information derived from the excerpts. Therefore, it is grounded in the provided context.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts provide specific information about Ensign's current real estate assets and the number it will own after the Cantex deal closes. Excerpt 2 states that Ensign's subsidiaries own 189 real estate assets, while excerpt 1 indicates that this number will increase to 227 after the deal closes. Therefore, the excerpts contain direct, relevant information needed to answer the question about the current and future number of properties owned by Ensign.
- **Answer Relevance:** 5/5 — The answer provides a clear and complete response to the question, stating both the current number of real estate properties Ensign owns and the projected number after the Cantex deal closes. It directly addresses the query with specific numbers, fulfilling the requirements of the question.

---

## [9] Will Ensign retain ownership of the ancillary businesses included in this acquisition?

**Expected answer:** No - Ensign expects to assign/sell these ancillary businesses to third parties and does not expect to retain any ownership interest in them.

*Type: trap*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Ownership Expectations**

The Company expects some of these affiliates to assign their rights in certain of the Ancillary Business Purchase Agreements to unaffiliated third parties and, as a result, the Company and its affiliates do not expect to retain any ownership interest in such Ancillary Businesses.

**[2] Ancillary Business Purchases**

Separately, certain affiliates of the Company have entered into or will enter into separate purchase agreements (the “Ancillary Business Purchase Agreements”) to acquire certain ancillary businesses, including primary care, home health and hospice, pharmacy, institutional special needs plan and therapy businesses (collectively, the “Ancillary Businesses”).

**[3] Termination Clauses**

Termination of the Purchase Agreement prior to the Closing will terminate the Ancillary Business Purchase Agreements, but a termination of, or failure to close under, an Ancillary Business Purchase Agreement will not affect the Purchase Agreement.

**[4] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[5] Ancillary Agreement Conditions**

The Ancillary Business Purchase Agreements contain their own closing conditions and the Closing is not conditioned on, and will not be delayed by, the closing of the transactions contemplated by the Ancillary Business Purchase Agreements.

### Generated answer

The Company and its affiliates do not expect to retain any ownership interest in the Ancillary Businesses. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The Company and its affiliates do not expect to retain any ownership interest in the Ancillary Businesses. — The excerpt clearly states that the Company and its affiliates do not expect to retain any ownership interest in the Ancillary Businesses, which directly supports the claim without any ambiguity.
- Old (holistic, superseded): 3/3 — The answer accurately reflects the expectations outlined in the excerpts, specifically excerpt [1], which states that the Company and its affiliates do not expect to retain any ownership interest in the Ancillary Businesses. There are no unsupported claims in the answer as it is a direct representation of the information provided in the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts indicate that Ensign does not expect to retain ownership of the ancillary businesses due to the expectation that these affiliates will assign their rights in the Ancillary Business Purchase Agreements to third parties. Thus, the information within the excerpts does answer the question regarding ownership retention.
- **Answer Relevance:** 5/5 — The answer directly addresses the question about whether Ensign will retain ownership of the ancillary businesses, stating that they do not expect to retain any interest in them. It is concise and fully responsive to the query.

---

## [10] Who is Ensign's Chief Executive Officer, according to the press release?

**Expected answer:** Barry Port

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] CEO Statement**

“Cantex has shown Texas communities what exceptional care looks like, and we don’t take lightly that they’ve entrusted nearly 50 years of legacy to us,” said Barry Port, Ensign’s Chief Executive Officer.

**[2] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

**[3] Press Release Reference**

A copy of the press release is furnished as Exhibit 99.1 to this Current Report on Form 8-K and is incorporated herein by reference.

**[4] Company Signature**

THE ENSIGN GROUP, INC. Dated: December 9, 2026 /s/ Chad A. Keetch Chad A. Keetch Chief Investment Officer

**[5] Statement Basis**

These statements are based on management's current expectations, assumptions and beliefs about the Transaction, Ensign's business and industry and other matters discussed in this press release.

### Generated answer

Barry Port is Ensign's Chief Executive Officer. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Barry Port is Ensign's Chief Executive Officer. — The excerpt clearly states that Barry Port is Ensign's Chief Executive Officer, which directly supports the claim without introducing any new specifics. It is a straightforward confirmation of the role mentioned in the claim.
- Old (holistic, superseded): 3/3 — The answer states that 'Barry Port is Ensign's Chief Executive Officer.' This claim is directly supported by excerpt [1], which identifies Barry Port as Ensign’s Chief Executive Officer in a statement. There are no additional claims in the answer that go unsupported by the provided excerpts. Therefore, the claim is fully grounded in the text.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt directly identifies Barry Port as Ensign's Chief Executive Officer, which answers the question accurately. The other excerpts provide related context but do not directly answer the question. Thus, the relevant excerpt fully answers the question asked.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by clearly stating who the Chief Executive Officer of Ensign is according to the press release. It is relevant and complete.

---

## [11] What is Ensign's SEC Commission File Number?

**Expected answer:** 001-33757

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Registrant Information**

The Ensign Group, Inc. (Exact name of registrant as specified in its charter) Delaware 001-33757 33-0861263 (State or other jurisdiction of incorporation) (Commission File Number) (IRS Employer Identification No.) 29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675 (Address of principal executive offices) (Zip Code) Registrant's telephone number, including area code: ( 949 ) 487-9500

**[2] Interactive Data File**

104 Cover Page Interactive Data File - the cover page XBRL tags are embedded within the Inline XBRL document.

**[3] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[4] CEO Statement**

“Cantex has shown Texas communities what exceptional care looks like, and we don’t take lightly that they’ve entrusted nearly 50 years of legacy to us,” said Barry Port, Ensign’s Chief Executive Officer.

**[5] Real Estate Acquisition**

 Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real

### Generated answer

Ensign's SEC Commission File Number is 001-33757. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign's SEC Commission File Number is 001-33757. — The excerpt explicitly states the Commission File Number as 001-33757 in relation to The Ensign Group, Inc. This directly supports the claim without any ambiguity or imprecision.
- Old (holistic, superseded): 3/3 — The answer correctly states that Ensign's SEC Commission File Number is 001-33757, which is directly supported by the information provided in excerpt [1]. There are no unsupported claims in the answer. Therefore, it is fully grounded in the excerpts provided.

### Other judge scores

- **Context Relevance:** 5/5 — Excerpt [1] contains the specific information requested in the question, including Ensign's SEC Commission File Number (001-33757). The other excerpts do not provide relevant information regarding the SEC Commission File Number. Therefore, excerpt [1] directly and completely answers the question.
- **Answer Relevance:** 5/5 — The answer directly and completely addresses the question by providing the specific SEC Commission File Number asked for. It is relevant and provides the requested information without any extraneous details.

---

## [12] In what state is Ensign incorporated?

**Expected answer:** Delaware

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Press Release Reference**

A copy of the press release is furnished as Exhibit 99.1 to this Current Report on Form 8-K and is incorporated herein by reference.

**[2] Investor Presentation Reference**

A copy of the investor presentation is furnished as Exhibit 99.2 to this Current Report on Form 8-K and is incorporated herein by reference.

**[3] Regulatory Approvals**

The Transaction is subject to the receipt of state healthcare licensure and other regulatory approvals, and other customary closing conditions.

**[4] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[5] CEO Statement**

“Cantex has shown Texas communities what exceptional care looks like, and we don’t take lightly that they’ve entrusted nearly 50 years of legacy to us,” said Barry Port, Ensign’s Chief Executive Officer.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain sufficient information to respond to the unspecified question. None of the claims in the answer contradict the excerpts, and it does not make unsupported claims. Thus, it is completely grounded in the context given.

### Other judge scores

- **Context Relevance:** 1/5 — The excerpts do not provide direct information about the state in which Ensign is incorporated. Excerpts 1 and 2 discuss press releases and investor presentations but are irrelevant to the incorporation question. Excerpt 3 mentions regulatory approvals but lacks any mention of a state. Excerpt 4 focuses on supporting caregivers without addressing the incorporation. Excerpt 5 references Texas in relation to care but does not confirm where Ensign specifically is incorporated. Therefore, there is no relevant information provided.
- **Answer Relevance:** 5/5 — The answer correctly states that the excerpts do not have the information required to determine the state where Ensign is incorporated, which directly addresses the question asked.

---

## [13] What is Ensign's stock ticker symbol and which exchange does it trade on?

**Expected answer:** ENSG, on the Nasdaq Global Select Market

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Securities Information**

Securities registered pursuant to Section 12(b) of the Act: Title of each class Trading Symbol(s) Name of each exchange on which registered Common Stock, par value $0.001 per share ENSG Nasdaq Global Select Market

**[2] Documentation Note**

It does not purport to be complete and is subject to the terms and conditions of the Bridge Commitment Letter, and definitive documentation for the Bridge Facility, if entered into, may contain terms that differ from those described above.

**[3] Broader Business Risks**

Additionally, Ensign’s business, its industry and its common stock continue to be impacted by: reduced prices and reimbursement rates for its services; its ability to acquire, develop, manage or improve operations, its ability to manage its increasing borrowing costs as it incurs additional indebtedness to fund the acquisition and development of operations; its ability to access capital on a cost-effective basis to continue to successfully implement its growth strategy; its operating margins and profitability could suffer if it is unable to grow and manage effectively its increasing number of operations; competition from other companies in the acquisition, development and operation of facilities; its ability to defend claims and lawsuits, including professional liability claims alleging that Ensign's services resulted in personal injury, and other regulatory-related claims; and the application of existing or proposed government regulations, or the adoption of new laws and regulations, that could limit its business operations, require it to incur significant expenditures or limit its ability to relocate its operations if necessary.

**[4] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[5] Summary Note**

The foregoing description of the Purchase Agreement is only a summary, and does not purport to be complete.

### Generated answer

Ensign's stock ticker symbol is ENSG. [1]
Ensign trades on the Nasdaq Global Select Market. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign's stock ticker symbol is ENSG. — The excerpt directly states that the trading symbol for Ensign's common stock is ENSG, which fully supports the claim without any ambiguity or need for interpretation.
  - 5/5 — Ensign trades on the Nasdaq Global Select Market. — The excerpt directly states that Ensign trades on the Nasdaq Global Select Market, confirming the claim fully. There are no contradictions or missing details.
- Old (holistic, superseded): 3/3 — The answer makes two claims: that 'Ensign's stock ticker symbol is ENSG' and 'Ensign trades on the Nasdaq Global Select Market.' Both of these claims are directly supported by excerpt [1], which lists the trading symbol and the exchange on which it is registered. There are no unsupported claims in the answer.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt provides specific information about Ensign's stock ticker symbol (ENSG) and the exchange it trades on (Nasdaq Global Select Market). The other excerpts do not provide relevant information for answering the question. Therefore, the first excerpt directly and completely answers the question.
- **Answer Relevance:** 5/5 — The answer directly addresses both parts of the question by providing Ensign's stock ticker symbol and the exchange it trades on.

---

## [14] What date is listed as the Form 8-K's date of earliest reported event?

**Expected answer:** December 8, 2026

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Report Header**

ensg-20261208 0001125376 false 0001125376 2026-12-08 2026-12-08 UNITED STATES SECURITIES AND EXCHANGE COMMISSION Washington, D.C. 20549 FORM 8-K CURRENT REPORT Pursuant to Section 13 or 15(d) of The Securities Exchange Act of 1934 Date of Report (Date of earliest event reported): December 8, 2026

**[2] Statement Update Policy**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this Current Report on Form 8-K.

**[3] Update Obligation**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this press release.

**[4] Revenue Expectations**

Subject to closing, the acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the anticipated acquisition date through 2028 and be accretive to net income and fully-diluted EPS for the full year 2028.

**[5] Investor Presentation Reference**

A copy of the investor presentation is furnished as Exhibit 99.2 to this Current Report on Form 8-K and is incorporated herein by reference.

### Generated answer

The date of the earliest event reported in the Form 8-K is December 8, 2026. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The date of the earliest event reported in the Form 8-K is December 8, 2026. — The excerpt explicitly states that the date of the earliest event reported is December 8, 2026. The claim matches this information directly.
- Old (holistic, superseded): 3/3 — The answer accurately states that the date of the earliest event reported in the Form 8-K is December 8, 2026, which is directly supported by the excerpt [1]. There are no unsupported claims in the answer, as it strictly reflects the information provided in the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt clearly states the date of the earliest reported event for the Form 8-K as December 8, 2026. The remaining excerpts do not provide this specific information and are either general in nature, policy statements, or unrelated to the date in question.
- **Answer Relevance:** 5/5 — The answer provides a specific date related to the Form 8-K's earliest reported event, which is directly responsive to the question asked. It addresses the inquiry about the date clearly and completely, so it satisfactorily answers the question.

---

## [15] Who is Ensign's Chief Investment Officer and President of Standard Bearer?

**Expected answer:** Chad Keetch

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

**[2] Company Signature**

THE ENSIGN GROUP, INC. Dated: December 9, 2026 /s/ Chad A. Keetch Chad A. Keetch Chief Investment Officer

**[3] Real Estate Acquisition**

 Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real

**[4] Real Estate Acquisition**

Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real estate portfolio will increase to 227 properties nationwide.

**[5] CEO Statement**

“Cantex has shown Texas communities what exceptional care looks like, and we don’t take lightly that they’ve entrusted nearly 50 years of legacy to us,” said Barry Port, Ensign’s Chief Executive Officer.

### Generated answer

Chad Keetch is Ensign's Chief Investment Officer and President of Standard Bearer. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Chad Keetch is Ensign's Chief Investment Officer and President of Standard Bearer. — The excerpt clearly states that Chad Keetch holds the position of Chief Investment Officer at Ensign and is also the President of Standard Bearer. This aligns directly with the claim, providing specific confirmation of both roles held by Chad Keetch.
- Old (holistic, superseded): 3/3 — The answer states that Chad Keetch is Ensign's Chief Investment Officer and President of Standard Bearer. This claim is directly supported by the excerpts provided, particularly excerpt [1] which specifically names him in that role, and excerpt [2] which also confirms his title as Chief Investment Officer. Therefore, all claims in the answer are supported by the excerpts. 

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts provide clear information regarding Chad Keetch's role at Ensign and Standard Bearer. Excerpt [1] explicitly states that Chad Keetch is both Ensign's Chief Investment Officer and President of Standard Bearer. Hence, this directly answers the question. Other excerpts confirm his position but do not provide new information. Therefore, the relevance is high, and a direct answer is found in the excerpts.
- **Answer Relevance:** 5/5 — The answer directly responds to the question by providing the name of Ensign's Chief Investment Officer and President of Standard Bearer, which is exactly what was asked.

---

## [16] Who is the Managing Partner of Cantex?

**Expected answer:** Peter A. Longo

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Cantex Partner Statement**

Peter A. Longo, Managing Partner of Cantex, noted, “We’ve spent many years carefully building the premier post-acute portfolio in Texas and could not be more honored to join hands with Ensign in this transaction to have these special assets become part of the Ensign family.

**[2] Purchase Agreement**

Ensign entered into an Asset Purchase and Sale Agreement (the “Purchase Agreement”), through which certain of our subsidiaries agreed to acquire the real estate and certain related assets of Cantex.

**[3] Transaction Details**

Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[4] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[5] Facility Investments**

Cantex has made significant investments into their facilities with modern, recently built or renovated communities, located in the fast-growing, high-density metros of Dallas–Fort Worth, Houston, San Antonio and Austin.

### Generated answer

The Managing Partner of Cantex is Peter A. Longo. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The Managing Partner of Cantex is Peter A. Longo. — The excerpt directly supports the claim by explicitly stating that Peter A. Longo is the Managing Partner of Cantex.
- Old (holistic, superseded): 3/3 — The answer states that the Managing Partner of Cantex is Peter A. Longo. This claim is directly supported by excerpt [1], where it mentions Peter A. Longo as the Managing Partner of Cantex. Since the answer is solely based on this excerpt without adding or contradicting any other claims, it is fully grounded. Therefore, every claim in the answer is supported by the excerpts provided.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt directly states that Peter A. Longo is the Managing Partner of Cantex, which answers the question posed. The other excerpts provide context about Cantex's business transactions and operations but do not specify who the Managing Partner is. Therefore, the first excerpt is sufficient to fully answer the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing the name of the Managing Partner of Cantex. It is straightforward and relevant. Since the answer clearly states the identity requested in the question without introducing any unrelated information, it is scored highly.

---

## [17] Who is the President of Keystone Care LLC?

**Expected answer:** Andy Ashton

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Subsidiary President Statement**

Andy Ashton, President of Keystone Care LLC, Ensign’s Texas-based subsidiary, added, “We have admired Cantex and these operations for years, and we know the teams serving these communities care deeply about their residents.

**[2] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

**[3] Clinical Data Source**

The data source for clinical results is from CMS Care Compare Five-Star Quality Rating System, September 2026.

**[4] Legacy Enhancement**

The reputation and legacy of our community-leading health care centers will not only be preserved by this transaction but enhanced as they continue their journey under the Ensign banner delivering exceptional care to Texans.

**[5] Quality Standard**

Ensign sets the standard nationally for top quality post-acute care delivered at scale.

### Generated answer

The President of Keystone Care LLC is Andy Ashton. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The President of Keystone Care LLC is Andy Ashton. — The excerpt directly states that Andy Ashton is the President of Keystone Care LLC, thus fully supporting the claim without any ambiguity or additional detail needed.
- Old (holistic, superseded): 3/3 — The answer correctly identifies that Andy Ashton is the President of Keystone Care LLC, which is explicitly stated in the provided excerpt [1]. There are no unsupported claims in the answer; it is fully grounded in the excerpt. Thus, every claim in the answer is directly supported by the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt directly states who the President of Keystone Care LLC is, specifically mentioning Andy Ashton. The other excerpts do not provide relevant information about the president of Keystone Care LLC but are on related topics within the organization. Hence, only excerpt 1 is relevant to the question.
- **Answer Relevance:** 5/5 — The answer directly and completely addresses the question by providing the name of the President of Keystone Care LLC, which is what was specifically asked for.

---

## [18] In what year was Cantex founded?

**Expected answer:** 1978

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [2]

### Retrieved chunks

**[1] CEO Statement**

“Cantex has shown Texas communities what exceptional care looks like, and we don’t take lightly that they’ve entrusted nearly 50 years of legacy to us,” said Barry Port, Ensign’s Chief Executive Officer.

**[2] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[3] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[4] Earnings Projections**

The Transaction is expected to be accretive to earnings per share after the first full year following closing.

**[5] Facility Investments**

Cantex has made significant investments into their facilities with modern, recently built or renovated communities, located in the fast-growing, high-density metros of Dallas–Fort Worth, Houston, San Antonio and Austin.

### Generated answer

Cantex was founded in 1978. [2]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Cantex was founded in 1978. — The excerpt explicitly states that Cantex, referred to as Cantex Continuing Care Network, is a privately owned Texas operator founded in 1978. This directly supports the claim made.
- Old (holistic, superseded): 3/3 — The answer claims that 'Cantex was founded in 1978', which is directly supported by excerpt [2]. Therefore, the claim is accurate and grounded in the provided excerpts. There are no unsupported claims made in the answer.

### Other judge scores

- **Context Relevance:** 5/5 — One of the excerpts explicitly states that Cantex was founded in 1978, which directly answers the question about the year of Cantex's founding. The other excerpts either provide context or details related to Cantex but do not contribute to answering the question directly. Therefore, the information needed is present and complete in one of the excerpts.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing the specific year in which Cantex was founded without any ambiguity. It is clear and complete.

---

## [19] Across how many states does Ensign's overall healthcare portfolio operate?

**Expected answer:** 18 states

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Portfolio Overview**

As of today, Ensign's growing portfolio consists of 418 healthcare operations, 34 of which also include senior living operations, across 18 states.

**[2] Occupancy and Growth**

With 78.7% occupancy and a 28.5% skilled mix, these facilities are well positioned to grow census and serve higher-acuity patients as we plan to apply Ensign's proven clinical and operational practices that have driven performance across our portfolio.

**[3] Real Estate Acquisition**

Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real estate portfolio will increase to 227 properties nationwide.

**[4] Acquisition Strategy**

Mr. Port reaffirmed that Ensign is actively seeking opportunities to acquire real estate and to lease both well-performing and struggling skilled nursing, senior living and other healthcare related businesses throughout the United States.

**[5] Real Estate Acquisition**

 Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real

### Generated answer

Ensign's healthcare portfolio operates across 18 states. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign's healthcare portfolio operates across 18 states. — The excerpt clearly states that Ensign's healthcare portfolio spans 18 states, directly supporting the claim without any ambiguity or need for additional context.
- Old (holistic, superseded): 3/3 — The answer correctly states that Ensign's healthcare portfolio operates across 18 states, which is directly supported by excerpt [1]. There are no unsupported claims in the answer, making it fully grounded.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt directly answers the question by stating that Ensign's overall healthcare portfolio operates across 18 states. The other excerpts provide context about Ensign's operations and acquisition strategies but do not give specific information about the number of states. Therefore, the first excerpt alone is sufficient to answer the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by stating the number of states across which Ensign's healthcare portfolio operates. It provides a complete and specific response to the inquiry.

---

## [20] How many real estate assets do Ensign and its subsidiaries (including Standard Bearer) currently own?

**Expected answer:** 189 real estate assets

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Real Estate Assets**

Ensign subsidiaries, including Standard Bearer, own 189 real estate assets.

**[2] Transaction Structure**

In connection with the Transaction, the Company expects that its affiliated operating subsidiaries will lease the real estate from subsidiaries of Standard Bearer and assume the operations of the Facilities pursuant to separate management transfer agreements, which were entered into concurrently with the Purchase Agreement.

**[3] Real Estate Acquisition**

 Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real

**[4] Real Estate Acquisition**

Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real estate portfolio will increase to 227 properties nationwide.

**[5] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

### Generated answer

Ensign subsidiaries, including Standard Bearer, own 189 real estate assets. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign subsidiaries, including Standard Bearer, own 189 real estate assets. — The excerpt explicitly states that Ensign subsidiaries, including Standard Bearer, own 189 real estate assets. This directly matches the claim made.
- Old (holistic, superseded): 3/3 — The answer states that Ensign subsidiaries, including Standard Bearer, own 189 real estate assets, which is directly supported by Excerpt [1]. There are no additional unsupported claims made in the answer, so it accurately reflects the information provided in the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt explicitly states that Ensign and its subsidiaries, including Standard Bearer, currently own 189 real estate assets. Additionally, the fourth excerpt mentions that with an upcoming acquisition, this number will increase to 227 properties. Therefore, the first excerpt directly answers the question about the current number of assets.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing the specific number of real estate assets owned by Ensign and its subsidiaries, including Standard Bearer. It is complete and specific to what was asked.

---

## [21] What percentage of Cantex's operations are rated 4 or 5 stars for Quality Measures, and what is the average star rating?

**Expected answer:** Over 86% rated 4 or 5 stars, with an average of 4.3 stars

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Clinical Excellence**

Cantex has a strong record of clinical excellence with over 86% of their operations rated 4 or 5 stars for Quality Measures, with an average of 4.3 stars.

**[2] Clinical Data Source**

The data source for clinical results is from CMS Care Compare Five-Star Quality Rating System, September 2026.

**[3] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[4] Limitation of Non-GAAP Measures**

A material limitation associated with the use of these measures as compared to the GAAP measures of net income and diluted earnings per share is that they may not be comparable with the calculation of net income and diluted earnings per share for other companies in the Company's industry.

**[5] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

### Generated answer

Over 86% of Cantex's operations are rated 4 or 5 stars for Quality Measures. [1]
The average star rating for Cantex's operations is 4.3 stars. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Over 86% of Cantex's operations are rated 4 or 5 stars for Quality Measures. — The excerpt states that over 86% of Cantex's operations are rated 4 or 5 stars for Quality Measures, which directly supports the claim. Therefore, the claim is fully supported by the excerpt provided.
  - 5/5 — The average star rating for Cantex's operations is 4.3 stars. — The excerpt explicitly states that Cantex has an average star rating of 4.3 stars, directly supporting the claim.
- Old (holistic, superseded): 3/3 — The answer correctly states that over 86% of Cantex's operations are rated 4 or 5 stars for Quality Measures, and it also accurately mentions that the average star rating is 4.3 stars, both of which are directly supported by excerpt [1]. Thus, every claim in the answer is supported by the provided excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — Excerpt [1] directly addresses the question by providing both the percentage of Cantex's operations rated 4 or 5 stars for Quality Measures (over 86%) and the average star rating (4.3 stars). The other excerpts do not provide this specific information. Therefore, the excerpts include complete and relevant information needed to answer the question.
- **Answer Relevance:** 5/5 — The provided answer directly addresses both parts of the question: it states the percentage of operations rated 4 or 5 stars and provides the average star rating clearly. Therefore, the answer is complete and responsive to the question asked.

---

## [22] What is the data source cited for Cantex's clinical quality results?

**Expected answer:** CMS Care Compare Five-Star Quality Rating System, September 2026

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Clinical Data Source**

The data source for clinical results is from CMS Care Compare Five-Star Quality Rating System, September 2026.

**[2] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

**[3] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[4] Clinical Excellence**

Cantex has a strong record of clinical excellence with over 86% of their operations rated 4 or 5 stars for Quality Measures, with an average of 4.3 stars.

**[5] Quality Standard**

Ensign sets the standard nationally for top quality post-acute care delivered at scale.

### Generated answer

The data source for Cantex's clinical quality results is from CMS Care Compare Five-Star Quality Rating System. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The data source for Cantex's clinical quality results is from CMS Care Compare Five-Star Quality Rating System. — The excerpt explicitly states that the data source for clinical results is the CMS Care Compare Five-Star Quality Rating System, which directly supports the claim without any additional details or deviations. Therefore, the claim is fully supported by the excerpt.
- Old (holistic, superseded): 3/3 — The answer correctly states that the data source for Cantex's clinical quality results comes from the CMS Care Compare Five-Star Quality Rating System, which is explicitly mentioned in the provided excerpt [1]. There are no unsupported claims in the answer. Thus, every claim made is directly supported by the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt directly addresses the question by specifying the data source for Cantex's clinical quality results, which is the CMS Care Compare Five-Star Quality Rating System. The other excerpts do not provide relevant information about the data source for Cantex's clinical quality results.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing specific information about the data source cited for Cantex's clinical quality results, mentioning that it comes from the CMS Care Compare Five-Star Quality Rating System. There are no omissions or indirect references; it is clear and concise.

---

## [23] Which four Texas metro areas are named as locations of Cantex's facilities?

**Expected answer:** Dallas–Fort Worth, Houston, San Antonio, and Austin

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

**[2] Financial Calculations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA** contribution, which is expected to

**[3] Ancillary Operations**

These ancillary businesses are not material to Cantex's operations currently.

**[4] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[5] Purchase Agreement Details**

Item 8.01. Other Events. On December 8, 2026, the Company, through certain subsidiaries including subsidiaries of Standard Bearer Healthcare REIT, Inc. ("Standard Bearer"), Ensign's captive real estate company, entered into an Asset Purchase and Sale Agreement (the "Purchase Agreement") with certain sellers identified in the Purchase Agreement, (individually and collectively, the "Seller"), pursuant to which the Company's subsidiaries agreed to acquire the real estate and certain related assets associated with 38 skilled nursing facilities (collectively, the "Facilities"), and certain ancillary businesses, in each case located in Texas (the “Transaction”), for an aggregate purchase price of approximately $1.06 billion, payable at the closing of the Transaction (as defined below) (the “Closing”), subject to certain customary adjustments as provided in the Purchase Agreement as well as a potential adjustment to exclude up to three Facilities that are subject to rights of first refusal and/or offer by third parties.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer states that the provided excerpts do not contain the information needed to answer the question, which is accurate. The excerpts focus on the financial aspects of a transaction involving Cantex and the Ensign Group, detailing elements such as transaction-related debt, ancillary operations, and the acquisition agreement itself. However, without knowing the exact question that the answer responds to, it is not possible to evaluate if there is supporting information in the excerpts. Since the answer does not make any unsupported claims and appropriately reflects the limitations of the excerpts, it receives a perfect score.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts provided contain some information about Cantex's operations in Texas, specifically mentioning an acquisition of 38 skilled nursing facilities. However, none of the excerpts explicitly list the four Texas metro areas where Cantex's facilities are located. Therefore, while they touch on Cantex and their facilities, they do not specifically answer the question asked.
- **Answer Relevance:** 5/5 — The answer accurately reflects the content available, as it directly states that the necessary information regarding the Texas metro areas where Cantex's facilities are located is not present in the provided excerpts. This is a relevant and honest response to the question asked.

---

## [24] What is Ensign's corporate address?

**Expected answer:** 29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [3]

### Retrieved chunks

**[1] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[2] CEO Statement**

“Cantex has shown Texas communities what exceptional care looks like, and we don’t take lightly that they’ve entrusted nearly 50 years of legacy to us,” said Barry Port, Ensign’s Chief Executive Officer.

**[3] Registrant Information**

The Ensign Group, Inc. (Exact name of registrant as specified in its charter) Delaware 001-33757 33-0861263 (State or other jurisdiction of incorporation) (Commission File Number) (IRS Employer Identification No.) 29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675 (Address of principal executive offices) (Zip Code) Registrant's telephone number, including area code: ( 949 ) 487-9500

**[4] Filing Intentions**

Not Applicable (Former name or former address, if changed since last report.) Check the appropriate box below if the Form 8-K filing is intended to simultaneously satisfy the filing obligation of the registrant under any of the following provisions: [ ] Written communications pursuant to Rule 425 under the Securities Act (17 CFR 230.425) [ ] Soliciting material pursuant to Rule 14a-12 under the Exchange Act (17 CFR 240.14a-12) [ ] Pre-commencement communications pursuant to Rule 14d-2(b) under the Exchange Act (17 CFR 240.14d-2(b)) [ ] Pre-commencement communications pursuant to Rule 13e-4(c) under the Exchange Act (17 CFR 240.13e-4(c))

**[5] Real Estate Acquisition**

 Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real

### Generated answer

Ensign's corporate address is 29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675. [3]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign's corporate address is 29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675. — The cited excerpt clearly states that the address for The Ensign Group, Inc. is 29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675, directly confirming the claim without any discrepancies.
- Old (holistic, superseded): 3/3 — The answer provides the corporate address for Ensign as '29222 Rancho Viejo Road, Suite 127, San Juan Capistrano, CA 92675', which is directly supported by excerpt [3]. No claims are present in the answer that are unsupported or contradictory to the excerpts provided, and each statement aligns with the content of the excerpts. Hence, the answer is completely grounded in the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — Excerpt [3] provides the exact corporate address for Ensign Group, which is the specific information needed to answer the question about their corporate address.
- **Answer Relevance:** 5/5 — The answer directly provides the corporate address of Ensign as requested, fully addressing the question without any ambiguity or missing information.

---

## [25] How much cumulative revenue are the acquired facilities expected to contribute from the acquisition date through 2028?

**Expected answer:** More than $1 billion

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Revenue Expectations**

Subject to closing, the acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the anticipated acquisition date through 2028 and be accretive to net income and fully-diluted EPS for the full year 2028.

**[2] Specific Risks**

These risks and uncertainties relate to Ensign’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and Ensign’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[3] Risk Factors**

These risks and uncertainties relate to the Company’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and the Company’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[4] Strategic Acquisition**

The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[5] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

### Generated answer

The acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the acquisition date through 2028. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the acquisition date through 2028. — The excerpt clearly states that the acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the anticipated acquisition date through 2028, which directly supports the claim without any contradictions or additional details needed. Thus, the excerpt fully confirms the claim.
- Old (holistic, superseded): 3/3 — The answer correctly cites that the acquired facilities are expected to contribute more than $1 billion of cumulative revenue through 2028, which is directly supported by excerpt [1]. No claims in the answer contradict or go beyond what is found in the excerpts, and every significant point is substantiated by the provided text. Therefore, the answer is fully grounded in the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — Excerpt [1] directly answers the question by stating that the acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the anticipated acquisition date through 2028. This provides the specific information needed to answer the question about cumulative revenue.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing a specific figure regarding the expected cumulative revenue from the acquired facilities, as requested.

---

## [26] Which bank is providing the Bridge Facility financing?

**Expected answer:** Truist Bank

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Financing Arrangements**

Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, including entering into a commitment letter (the “Bridge Commitment Letter”) with Truist Bank (the “Commitment Party”), which provides for a senior secured two-year bridge term loan credit facility (the “Bridge Facility”) in an aggregate principal amount of up to $600 million, subject to the terms and conditions set forth therein.

**[2] Bridge Summary**

The foregoing description of the Bridge Commitment Letter and the Bridge Facility is a summary only.

**[3] Bridge Facility Terms**

The terms of the Bridge Facility, including the applicable interest rates, representations and warranties, covenants and events of default, are substantially consistent with those of the Company's existing revolving credit facility, with such modifications as are customary for a bridge facility of this type.

**[4] Documentation Note**

It does not purport to be complete and is subject to the terms and conditions of the Bridge Commitment Letter, and definitive documentation for the Bridge Facility, if entered into, may contain terms that differ from those described above.

**[5] Funding Conditions**

The Bridge Facility is subject to customary conditions precedent to funding, including the consummation of the Transaction materially in accordance with the terms of the Purchase Agreement and other customary funding conditions for facilities of this type.

### Generated answer

The Bridge Facility financing is provided by Truist Bank. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The Bridge Facility financing is provided by Truist Bank. — The excerpt explicitly states that Ensign is entering into a commitment letter with Truist Bank for a senior secured two-year bridge term loan credit facility, which directly supports the claim that the Bridge Facility financing is provided by Truist Bank.
- Old (holistic, superseded): 3/3 — The answer 'The Bridge Facility financing is provided by Truist Bank' is directly supported by Excerpt [1], which explicitly mentions Truist Bank in relation to the Bridge Commitment Letter and the Bridge Facility. There are no unsupported claims in the answer. Therefore, the answer is fully grounded in the provided excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The first excerpt explicitly states that Truist Bank is providing the Bridge Facility financing, directly answering the question. The other excerpts provide context about the facility but do not contain additional information regarding which bank is involved. Therefore, the most relevant and direct answer is found in the first excerpt.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by stating which bank is providing the Bridge Facility financing, naming Truist Bank as the provider. It is complete and on-topic with the query.

---

## [27] Who signed the Form 8-K on Ensign's behalf, and in what role?

**Expected answer:** Chad A. Keetch, Chief Investment Officer

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Signatures**

SIGNATURES Pursuant to the requirements of the Securities Exchange Act of 1934, the registrant has duly caused this report to be signed on its behalf by the undersigned hereunto duly authorized.

**[2] Management's Expectations**

These statements are based on management’s current expectations, assumptions and beliefs about the Transaction, the Company’s business and industry and other matters discussed in this Current Report on Form 8-K.

**[3] Press Release Reference**

A copy of the press release is furnished as Exhibit 99.1 to this Current Report on Form 8-K and is incorporated herein by reference.

**[4] Investor Presentation Reference**

A copy of the investor presentation is furnished as Exhibit 99.2 to this Current Report on Form 8-K and is incorporated herein by reference.

**[5] Forward-Looking Statements**

Forward-Looking Statements This Current Report on Form 8-K contains “forward-looking” statements within the meaning of Section 27A of the Securities Act of 1933 and Section 21E of the Securities Exchange Act of 1934, each as amended, and as defined in the U.S. Private Securities Litigation Reform Act of 1995.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain the information needed to answer the implied question. It does not make any unsupported claims and accurately reflects the contents of the excerpts, which primarily provide procedural information and reference sources without addressing specific questions or details that might be sought. Thus, every claim in the answer is supported by the lack of detail in the excerpts.

### Other judge scores

- **Context Relevance:** 1/5 — None of the excerpts provided mention who specifically signed the Form 8-K on Ensign's behalf or what their role was. The excerpts focus on general information about the document and its filings, but lack the specific details needed to answer the question.
- **Answer Relevance:** 5/5 — The answer accurately states that the excerpts do not provide the information required to determine who signed the Form 8-K on Ensign's behalf and in what role, thus directly addressing the question asked.

---

## [28] Which 18 states does Ensign's independent operating subsidiaries' healthcare footprint span?

**Expected answer:** Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington, and Wisconsin

*Type: lookup*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [2]

### Retrieved chunks

**[1] Portfolio Overview**

As of today, Ensign's growing portfolio consists of 418 healthcare operations, 34 of which also include senior living operations, across 18 states.

**[2] Service Overview**

The Ensign Group, Inc.’s independent operating subsidiaries provide a broad spectrum of skilled nursing and senior living services, physical, occupational and speech therapies and other rehabilitative and healthcare services at 418 healthcare facilities in Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington and Wisconsin.

**[3] Transaction Structure**

In connection with the Transaction, the Company expects that its affiliated operating subsidiaries will lease the real estate from subsidiaries of Standard Bearer and assume the operations of the Facilities pursuant to separate management transfer agreements, which were entered into concurrently with the Purchase Agreement.

**[4] Affiliate Commitment**

Ensign’s independent operating affiliates share Cantex’s commitment to superior care and resident outcomes, and we believe our model gives local leaders the support and resources to carry that standard forward.

**[5] Acquisition Strategy**

Mr. Port reaffirmed that Ensign is actively seeking opportunities to acquire real estate and to lease both well-performing and struggling skilled nursing, senior living and other healthcare related businesses throughout the United States.

### Generated answer

Ensign's independent operating subsidiaries' healthcare footprint spans Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington, and Wisconsin. [2]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign's independent operating subsidiaries' healthcare footprint spans Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington, and Wisconsin. — The cited excerpt specifies the states included in Ensign's independent operating subsidiaries' healthcare footprint along with the number of healthcare facilities, which fully supports the claim made about the geographical span. There are no conflicting statements, and the detail about the locations is accurately reflected in the excerpt.
- Old (holistic, superseded): 3/3 — The answer claims that Ensign's independent operating subsidiaries' healthcare footprint spans a specific list of states, which matches the information provided in excerpt [2]. Thus, every claim made in the answer is directly supported by the excerpts. There are no unsupported claims made in the answer.

### Other judge scores

- **Context Relevance:** 5/5 — Excerpt [2] provides a complete list of the 18 states where Ensign's independent operating subsidiaries are located, making it directly relevant to the question. Excerpt [1] also mentions that the footprint spans 18 states but does not specify which states those are. The other excerpts do not contain relevant information regarding the specific states.
- **Answer Relevance:** 5/5 — The answer directly lists the 18 states that Ensign's independent operating subsidiaries' healthcare footprint spans, effectively and completely addressing the question asked.

---

## [29] Was the Purchase Agreement signed before or after the press release announcing it was issued?

**Expected answer:** Before - the Purchase Agreement was signed on December 8, 2026, one day before the press release was issued on December 9, 2026.

*Type: temporal*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [None, 1]

### Retrieved chunks

**[1] Regulation FD Disclosure**

Item 7.01. Regulation FD Disclosure. On December 9, 2026, The Ensign Group, Inc. ("Ensign" or the "Company") issued a press release announcing the execution of the Purchase Agreement (as defined below) and the proposed acquisition described under Item 8.01 below.

**[2] Update Obligation**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this press release.

**[3] Termination Clauses**

Termination of the Purchase Agreement prior to the Closing will terminate the Ancillary Business Purchase Agreements, but a termination of, or failure to close under, an Ancillary Business Purchase Agreement will not affect the Purchase Agreement.

**[4] Purchase Agreement Obligations**

diaries under the Purchase Agreement, including the obligation to pay the purchase price.

**[5] Guaranty Details**

In connection with the execution of the Purchase Agreement, the Company delivered to the Seller a guaranty of the payment and performance obligations of its subsidiaries under the Purchase Agreement, including the obligation to pay the purchase price.

### Generated answer

The Purchase Agreement was executed before the press release dated December 9, 2026. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The Purchase Agreement was executed before the press release dated December 9, 2026. — The excerpt states that the press release on December 9, 2026, announces the execution of the Purchase Agreement. This implies that the execution took place prior to that date, thus supporting the claim that the Purchase Agreement was executed before the press release.
- Old (holistic, superseded): 0/3 — The answer states that the Purchase Agreement was executed before the press release dated December 9, 2026. However, the excerpts indicate that the press release itself announced the execution of the Purchase Agreement on December 9, 2026, suggesting that the Purchase Agreement could not have been executed before this date. Thus, the claim in the answer directly contradicts the information in the excerpts, making it unsupported. Therefore, the answer scores a 0.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts provide indirect context regarding the timing of the press release and the Purchase Agreement. Excerpt [1] explicitly states that the press release announcing the execution of the Purchase Agreement was issued on December 9, 2026. However, none of the excerpts provide a specific date when the Purchase Agreement was actually signed, which is necessary to directly answer the question. Therefore, while they contain related information about the press release and the Purchase Agreement, they do not sufficiently answer the specific question of timing. Thus, they mostly relate to the same topic, but do not provide clear evidence regarding which event occurred first.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by stating that the Purchase Agreement was executed before the press release was issued. It clearly answers the specific inquiry about the timing relative to the press release.

---

## [30] Will Ensign issue its 2027 annual guidance before or after the Cantex transaction's expected closing date?

**Expected answer:** Before - guidance is expected in February 2027, while closing is expected on or about March 1, 2027.

*Type: temporal*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1, None]

### Retrieved chunks

**[1] Future Guidance**

Consistent with its standard practice, Ensign expects to issue its 2027 annual guidance in February 2027.

**[2] Transaction Timeline**

The proposed acquisition (the “Transaction”) is expected to close on or about March 1, 2027, subject to customary closing conditions and regulatory approvals.

**[3] Transaction Closing**

acquisition (the “Transaction”) is expected to close on or about March 1, 2027, subject to customary closing conditions and regulatory approvals.

**[4] Earnings Projections**

The Transaction is expected to be accretive to earnings per share after the first full year following closing.

**[5] Update Obligation**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this press release.

### Generated answer

Ensign expects to issue its 2027 annual guidance in February 2027. [1]
The proposed acquisition is expected to close on or about March 1, 2027. [2, 3]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign expects to issue its 2027 annual guidance in February 2027. — The cited excerpt directly states that Ensign expects to issue its 2027 annual guidance in February 2027, which matches the claim perfectly.
  - 5/5 — The proposed acquisition is expected to close on or about March 1, 2027. — The excerpts explicitly state that the proposed acquisition is expected to close on or about March 1, 2027, leaving no room for doubt or misinterpretation regarding the date. Therefore, the claim is fully supported by the excerpts provided.
- Old (holistic, superseded): 3/3 — The answer correctly states that Ensign expects to issue its 2027 annual guidance in February 2027, which is directly supported by excerpt [1]. It also states that the proposed acquisition is expected to close on or about March 1, 2027, which is supported by excerpts [2] and [3]. There are no unsupported claims in the answer, as all statements are verified by the provided excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts provide information about the timing of Ensign's 2027 annual guidance and the expected closing date of the Cantex transaction. Excerpt 1 states that the guidance will be issued in February 2027, while excerpts 2 and 3 indicate that the transaction is expected to close around March 1, 2027. This clear timeline allows for a comparison between the two dates and directly answers the question about the timing of the annual guidance relative to the transaction closing.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing the timing of Ensign's 2027 annual guidance and the expected closing date of the Cantex transaction, clearly indicating that the guidance will be issued before the transaction closes.

---

## [31] Has the Cantex transaction closed as of the date this Form 8-K was filed?

**Expected answer:** No - closing is expected on or about March 1, 2027, and the filing itself states there is no assurance the Transaction will be completed on the anticipated timeline or at all.

*Type: temporal*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Statement Update Policy**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this Current Report on Form 8-K.

**[2] Press Release Reference**

A copy of the press release is furnished as Exhibit 99.1 to this Current Report on Form 8-K and is incorporated herein by reference.

**[3] Investor Presentation Reference**

A copy of the investor presentation is furnished as Exhibit 99.2 to this Current Report on Form 8-K and is incorporated herein by reference.

**[4] Report Header**

ensg-20261208 0001125376 false 0001125376 2026-12-08 2026-12-08 UNITED STATES SECURITIES AND EXCHANGE COMMISSION Washington, D.C. 20549 FORM 8-K CURRENT REPORT Pursuant to Section 13 or 15(d) of The Securities Exchange Act of 1934 Date of Report (Date of earliest event reported): December 8, 2026

**[5] Forward-Looking Statements**

Forward-Looking Statements This Current Report on Form 8-K contains “forward-looking” statements within the meaning of Section 27A of the Securities Act of 1933 and Section 21E of the Securities Exchange Act of 1934, each as amended, and as defined in the U.S. Private Securities Litigation Reform Act of 1995.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the excerpts do not contain sufficient information to answer the implied question. None of the excerpts provide answers or relevant information directly related to a potential query. Therefore, the answer is appropriately grounded in the content provided.

### Other judge scores

- **Context Relevance:** 1/5 — The excerpts provided do not contain any specific information about the status of the Cantex transaction or whether it has closed as of the filing date of the Form 8-K. They discuss the policies surrounding forward-looking statements, references to exhibits, and general report details but do not address the question directly.
- **Answer Relevance:** 5/5 — The answer acknowledges that the necessary information to determine if the Cantex transaction has closed is not present in the provided excerpts, which directly addresses the question about the status of the transaction.

---

## [32] How long had Ensign already been operating in Texas before announcing this acquisition?

**Expected answer:** More than 25 years

*Type: temporal*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [3]

### Retrieved chunks

**[1] Regulation FD Disclosure**

Item 7.01. Regulation FD Disclosure. On December 9, 2026, The Ensign Group, Inc. ("Ensign" or the "Company") issued a press release announcing the execution of the Purchase Agreement (as defined below) and the proposed acquisition described under Item 8.01 below.

**[2] Acquisition Impact**

The acquisition expands the Company's presence in Texas, where the Company has successfully

**[3] Geographic Expansion**

The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years.

**[4] Cantex Partner Statement**

Peter A. Longo, Managing Partner of Cantex, noted, “We’ve spent many years carefully building the premier post-acute portfolio in Texas and could not be more honored to join hands with Ensign in this transaction to have these special assets become part of the Ensign family.

**[5] Service Overview**

The Ensign Group, Inc.’s independent operating subsidiaries provide a broad spectrum of skilled nursing and senior living services, physical, occupational and speech therapies and other rehabilitative and healthcare services at 418 healthcare facilities in Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington and Wisconsin.

### Generated answer

Ensign had been operating in Texas for more than 25 years before announcing the acquisition. [3]


### Groundedness

- New (per-claim min/mean): 4/5 min, 4.00/5 mean
  - 4/5 — Ensign had been operating in Texas for more than 25 years before announcing the acquisition. — The excerpt states that the company has successfully operated in Texas for more than 25 years, which directly supports the claim about the duration of their operations in Texas before the announcement of an acquisition. However, it does not explicitly mention the acquisition or the timing of it. Thus, the support is complete but slightly generalized since it doesn't directly reference the acquisition. Still, the key part of the claim regarding the duration of operation is accurately captured in the excerpt.
- Old (holistic, superseded): 3/3 — The claim that Ensign had been operating in Texas for more than 25 years before announcing the acquisition is directly supported by excerpt [3], which states that the company has successfully operated in Texas for that duration. Therefore, every claim in the answer is supported by the provided excerpts.

### Other judge scores

- **Context Relevance:** 3/5 — The excerpts provide various pieces of information about Ensign's operations in Texas. Excerpt [3] states that the company has successfully operated in Texas for more than 25 years, which gives a direct timeframe related to the question. However, the specific date of the acquisition announcement is also necessary but isn't provided in these excerpts to calculate the time prior to the announcement. Since [3] gives relevant context to the question but does not fully address the time frame in relation to the announcement date, the score is moderate.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing a specific duration (more than 25 years) that Ensign had been operating in Texas before the acquisition announcement. It responds clearly and completely to the inquiry.

---

## [33] Is the $1.0+ billion cash/credit availability figure measured as of a date before or after the Purchase Agreement was signed?

**Expected answer:** Before - the figure is as of September 30, 2026, and the Purchase Agreement was signed over two months later, on December 8, 2026.

*Type: temporal*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Cash Availability**

Ensign currently has over $1.0 billion in combined cash and availability on its amended Credit Facility as of September 30, 2026.

**[2] Update Obligation**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this press release.

**[3] Termination Clauses**

Termination of the Purchase Agreement prior to the Closing will terminate the Ancillary Business Purchase Agreements, but a termination of, or failure to close under, an Ancillary Business Purchase Agreement will not affect the Purchase Agreement.

**[4] Statement Update Policy**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this Current Report on Form 8-K.

**[5] Guaranty Details**

In connection with the execution of the Purchase Agreement, the Company delivered to the Seller a guaranty of the payment and performance obligations of its subsidiaries under the Purchase Agreement, including the obligation to pay the purchase price.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

**MISS: the system abstained even though full evidence was retrieved.**

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer states that the excerpts do not contain the information needed to answer the question. This is consistent with the content of the excerpts, as they primarily deal with cash availability, update obligations, termination clauses, statement update policy, and guaranty details, none of which directly address a specific question. Therefore, the claim made in the answer is supported by the excerpts. 

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts do not provide specific information about the timing of the $1.0+ billion cash/credit availability figure in relation to when the Purchase Agreement was signed. Excerpt [1] mentions the cash availability but does not indicate whether it is before or after the signing of the Purchase Agreement. The other excerpts discuss aspects of the Purchase Agreement but do not clarify the timeline related to the cash figure requested in the question.
- **Answer Relevance:** 5/5 — The answer correctly indicates that the necessary information to determine whether the cash/credit availability figure is measured before or after the Purchase Agreement was signed is not found in the provided excerpts. This is a direct and relevant response to the question asked.

---

## [34] Does the fiscal year covered by the Annual Report on Form 10-K referenced in this filing end before or after the Purchase Agreement was signed?

**Expected answer:** Before - the referenced 10-K covers the year ended December 31, 2025, nearly a year before the December 8, 2026 signing.

*Type: temporal*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [2]

### Retrieved chunks

**[1] Statement Update Policy**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this Current Report on Form 8-K.

**[2] Investor Guidance**

Readers should not place undue reliance on any forward-looking statements and are encouraged to review the Company’s periodic filings with the Securities and Exchange Commission, including its Annual Report on Form 10-K for the year ended December 31, 2025 and its subsequent Quarterly Reports on Form 10-Q, for a more complete discussion of the risks and other factors that could affect Ensign’s business, prospects and any forward-looking statements.

**[3] Further Information**

For further information regarding why the Company believes that non-GAAP measures provide useful information to investors, the specific manner in which management uses these measures, and some of the limitations associated with the use of these measures, please refer to the Company's periodic filings with the Securities and Exchange Commission, including its Annual Report on Form 10-K and Quarterly Report on Form 10-Q.

**[4] Signatures**

SIGNATURES Pursuant to the requirements of the Securities Exchange Act of 1934, the registrant has duly caused this report to be signed on its behalf by the undersigned hereunto duly authorized.

**[5] Reader Guidance**

Readers should not place undue reliance on any forward-looking statements and are encouraged to review Ensign’s periodic filings with the Securities and Exchange Commission, including its Annual Report on Form 10-K for the year ended December 31, 2025 and its subsequent Quarterly Reports on Form 10-Q, for a more complete discussion of the risks and other factors that could affect Ensign’s business, prospects and any forward-looking statements.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

**MISS: the system abstained even though full evidence was retrieved.**

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain the information needed to answer the question, as the excerpts primarily discuss the limitations and guidance regarding forward-looking statements as mandated by federal regulatory filings. There are no additional details or specific information provided that could directly answer a related query. Therefore, it accurately reflects the absence of supporting information in the excerpts.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts mention the Annual Report on Form 10-K and indicate that it pertains to the fiscal year ended December 31, 2025. However, there is no mention of the date when the Purchase Agreement was signed, which is necessary to determine if the fiscal year ends before or after that date. Thus, while the excerpts relate to the same topic, they do not provide the specific information needed to fully answer the question. Therefore, the relevance is limited.
- **Answer Relevance:** 5/5 — The answer truthfully indicates that the necessary information to determine whether the fiscal year ends before or after the Purchase Agreement was signed is not provided in the excerpts. This response is direct and appropriately acknowledges the lack of specific information related to the question.

---

## [35] Roughly how long had Cantex operated before this transaction, based on the press release's own characterization?

**Expected answer:** Nearly 50 years (Cantex was founded in 1978, and the press release itself calls it a "Nearly 50-Year Cantex Legacy").

*Type: temporal*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Statement Basis**

These statements are based on management's current expectations, assumptions and beliefs about the Transaction, Ensign's business and industry and other matters discussed in this press release.

**[2] Management's Expectations**

These statements are based on management’s current expectations, assumptions and beliefs about the Transaction, the Company’s business and industry and other matters discussed in this Current Report on Form 8-K.

**[3] Geographic Expansion**

The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years.

**[4] Press Release Reference**

A copy of the press release is furnished as Exhibit 99.1 to this Current Report on Form 8-K and is incorporated herein by reference.

**[5] Ancillary Agreement Conditions**

The Ancillary Business Purchase Agreements contain their own closing conditions and the Closing is not conditioned on, and will not be delayed by, the closing of the transactions contemplated by the Ancillary Business Purchase Agreements.

### Generated answer

Cantex has operated for more than 25 years in Texas before this transaction. [3]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Cantex has operated for more than 25 years in Texas before this transaction. — The excerpt states that the Company has successfully operated for more than 25 years in Texas, which directly supports the claim that Cantex has operated for more than 25 years in Texas before the transaction. There is no contradiction or additional detail needed that would change the validity of the claim.
- Old (holistic, superseded): 3/3 — The claim that Cantex has operated for more than 25 years in Texas is supported directly by excerpt [3]. Therefore, the statement is fully grounded in the provided excerpts.

### Other judge scores

- **Context Relevance:** 4/5 — The excerpts primarily focus on management's expectations and general information about a transaction, but only one excerpt, specifically Excerpt 3, provides a relevant detail about the time frame of operation for Cantex, stating that the company has operated for more than 25 years. This detail allows us to understand how long Cantex had been operating before the transaction, thus answering the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing a specific timeframe of over 25 years for Cantex's operation prior to the transaction. It aligns with the request for information from the press release's characterization.

---

## [36] The filing identifies Barry Port as Ensign's Chief Financial Officer. What is his actual title?

**Expected answer:** That premise is incorrect - Barry Port is identified as Ensign's Chief Executive Officer (CEO), not CFO. The filing does not name a CFO.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] CEO Statement**

“Cantex has shown Texas communities what exceptional care looks like, and we don’t take lightly that they’ve entrusted nearly 50 years of legacy to us,” said Barry Port, Ensign’s Chief Executive Officer.

**[2] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

**[3] Company Signature**

THE ENSIGN GROUP, INC. Dated: December 9, 2026 /s/ Chad A. Keetch Chad A. Keetch Chief Investment Officer

**[4] Liability Disclaimer**

The information in this Item 7.01, including Exhibit 99.1 and Exhibit 99.2 attached hereto, shall not be deemed "filed" for purposes of Section 18 of the Securities Exchange Act of 1934, as amended (the "Exchange Act"), or otherwise subject to the liabilities of that section, nor shall it be deemed incorporated by reference in any filing under the Securities Act of 1933, as amended, or the Exchange Act, except as expressly set forth by specific reference in such a filing.

**[5] Results Disclaimer**

Therefore, the Company’s actual results could differ materially and adversely from those expressed in any forward-looking statements as a result of various factors.

### Generated answer

Barry Port is the Chief Executive Officer of Ensign. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Barry Port is the Chief Executive Officer of Ensign. — The excerpt clearly states that Barry Port is the Chief Executive Officer of Ensign, which directly supports the claim without any ambiguity or additional details that are not contained in the excerpt.
- Old (holistic, superseded): 3/3 — The answer claims that Barry Port is the Chief Executive Officer of Ensign, which is directly supported by the excerpt [1]. There are no other claims made in the answer that are unsupported by the excerpts. Therefore, every claim in the answer is directly supported by the provided excerpts.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts provide information about Barry Port's position at Ensign, but they incorrectly identify him as the Chief Executive Officer, whereas the question specifically asks for his actual title, which is stated as Chief Financial Officer in the filing. Thus, the excerpts are related to the topic of his position but contain conflicting information and do not provide the specific answer needed.
- **Answer Relevance:** 1/5 — The answer does not address the question asked about Barry Port's actual title and instead provides a different title (Chief Executive Officer) which contradicts the information given in the question (Chief Financial Officer). This misalignment indicates that the answer ignores the specific inquiry regarding the title mentioned in the filing.

---

## [37] The filing describes Cantex as a publicly traded company. Which stock exchange does it trade on?

**Expected answer:** That premise is incorrect - the filing describes Cantex as a privately owned Texas operator, not a publicly traded company, so it does not trade on any exchange.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Liability Disclaimer**

The information in this Item 7.01, including Exhibit 99.1 and Exhibit 99.2 attached hereto, shall not be deemed "filed" for purposes of Section 18 of the Securities Exchange Act of 1934, as amended (the "Exchange Act"), or otherwise subject to the liabilities of that section, nor shall it be deemed incorporated by reference in any filing under the Securities Act of 1933, as amended, or the Exchange Act, except as expressly set forth by specific reference in such a filing.

**[2] Statement Update Policy**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this Current Report on Form 8-K.

**[3] Securities Information**

Securities registered pursuant to Section 12(b) of the Act: Title of each class Trading Symbol(s) Name of each exchange on which registered Common Stock, par value $0.001 per share ENSG Nasdaq Global Select Market

**[4] Update Obligation**

Except as required by the federal securities laws, Ensign does not undertake any obligation to publicly update or revise any forward-looking statements, whether as a result of new information, future events, changing circumstances or any other reason after the date of this press release.

**[5] Filing Intentions**

Not Applicable (Former name or former address, if changed since last report.) Check the appropriate box below if the Form 8-K filing is intended to simultaneously satisfy the filing obligation of the registrant under any of the following provisions: [ ] Written communications pursuant to Rule 425 under the Securities Act (17 CFR 230.425) [ ] Soliciting material pursuant to Rule 14a-12 under the Exchange Act (17 CFR 240.14a-12) [ ] Pre-commencement communications pursuant to Rule 14d-2(b) under the Exchange Act (17 CFR 240.14d-2(b)) [ ] Pre-commencement communications pursuant to Rule 13e-4(c) under the Exchange Act (17 CFR 240.13e-4(c))

### Generated answer

Cantex is described as trading on the Nasdaq Global Select Market. [3]


### Groundedness

- New (per-claim min/mean): 2/5 min, 2.00/5 mean
  - 2/5 — Cantex is described as trading on the Nasdaq Global Select Market. — The cited excerpt mentions that the common stock of ENSG is registered on the Nasdaq Global Select Market, but it does not specifically relate to Cantex or confirm its trading status. Therefore, the claim about Cantex is not directly supported by the excerpt.
- Old (holistic, superseded): 0/3 — The provided answer states that Cantex is trading on the Nasdaq Global Select Market. However, the excerpts do not mention Cantex at all; they reference a different company, Ensign (with trading symbol ENSG), which is indeed listed on the Nasdaq Global Select Market. Hence, the answer claims information about Cantex that is not supported by the excerpts, which only discuss Ensign. The claims in the answer are not grounded in the provided excerpts.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts provided do not mention Cantex or identify any stock exchange on which it trades. The closest relevant information comes from an excerpt about a different company (Ensign), which states that its common stock is traded on the Nasdaq Global Select Market. However, as it pertains to Cantex specifically, there are no direct mentions of its stock exchange trading information. Given that the question seeks specific information about Cantex while the excerpts reference a different company, the relevance is minimal.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing the specific stock exchange on which Cantex trades, which is what was asked.

---

## [38] According to the filing, the Cantex facilities being acquired are located in Florida. Which cities are they in?

**Expected answer:** That premise is incorrect - the facilities are located in Texas, not Florida (specifically in the Dallas–Fort Worth, Houston, San Antonio, and Austin metro areas).

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Ancillary Business Sale**

Certain ancillary businesses being acquired are expected to be sold to unaffiliated third parties after closing.

**[2] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

**[3] Transaction Details**

Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[4] Risk Factors**

These risks and uncertainties relate to the Company’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and the Company’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[5] Specific Risks**

These risks and uncertainties relate to Ensign’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and Ensign’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain the information needed to answer a specific question. All claims made in the answer align with the contents of the excerpts, which do not address the question posed. Therefore, the answer is grounded in the excerpts provided.

### Other judge scores

- **Context Relevance:** 1/5 — None of the excerpts provide specific information about the cities in Florida where the Cantex facilities are located. They mention details about the transaction and risks associated with it, but do not address the specific question regarding the cities.
- **Answer Relevance:** 5/5 — The answer correctly states that the provided excerpts do not contain the necessary information regarding the cities in Florida where the Cantex facilities are located. This response is relevant because it directly addresses the question by indicating the lack of available information.

---

## [39] The press release states Citi provided the $600 million Bridge Facility. Which bank actually provided it?

**Expected answer:** That premise is incorrect - Truist Bank provided the Bridge Facility. Citi Global Markets Inc. is named only as one of the transaction's financial advisors, not the Bridge Facility lender.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Financing Arrangements**

Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, including entering into a commitment letter (the “Bridge Commitment Letter”) with Truist Bank (the “Commitment Party”), which provides for a senior secured two-year bridge term loan credit facility (the “Bridge Facility”) in an aggregate principal amount of up to $600 million, subject to the terms and conditions set forth therein.

**[2] Documentation Note**

It does not purport to be complete and is subject to the terms and conditions of the Bridge Commitment Letter, and definitive documentation for the Bridge Facility, if entered into, may contain terms that differ from those described above.

**[3] Bridge Summary**

The foregoing description of the Bridge Commitment Letter and the Bridge Facility is a summary only.

**[4] Bridge Facility Terms**

The terms of the Bridge Facility, including the applicable interest rates, representations and warranties, covenants and events of default, are substantially consistent with those of the Company's existing revolving credit facility, with such modifications as are customary for a bridge facility of this type.

**[5] Exhibit 99.1**

Exhibit No. Description 99.1 Press Release of the Company dated December 9, 2026 (furnished pursuant to Item 7.01).

### Generated answer

The Bridge Facility is provided by Truist Bank. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The Bridge Facility is provided by Truist Bank. — The excerpt states that Ensign will enter into a commitment letter with Truist Bank for a bridge term loan credit facility, which supports the claim that the Bridge Facility is provided by Truist Bank. There is no conflicting information, and the specifics about the commitment letter and bridge term loan indicate a direct connection to Truist Bank.
- Old (holistic, superseded): 3/3 — The answer states that 'The Bridge Facility is provided by Truist Bank.' This claim is supported by excerpt [1], which mentions Truist Bank in the context of the Bridge Commitment Letter and the associated Bridge Facility. No unsupported claims are present in the answer, as it accurately reflects the information provided in the excerpts about the Bridge Facility and its connection to Truist Bank.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts provide information about the Bridge Facility and indicate that Truist Bank is the party providing the $600 million Bridge Facility, which directly answers the question about which bank actually provided it. Therefore, at least one excerpt contains the specific fact needed to answer the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by identifying the bank that actually provided the $600 million Bridge Facility, which is correct according to the context of the question. It fully responds to what was specifically asked about in the press release.

---

## [40] The filing states the Transaction has already closed. When did the closing occur?

**Expected answer:** That premise is incorrect - the Transaction had not closed as of this filing; closing is expected on or about March 1, 2027.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Closing Conditions**

Closing Conditions The Closing of the Transaction is expected to occur on or about March 1, 2027 (or, if later, as soon as practicable following receipt of all required regulatory approvals), subject to the satisfaction or waiver of customary closing conditions, including (i) the receipt of required regulatory approvals with respect to the Facilities, (ii) the absence of any governmental order prohibiting the consummation of the Transaction, and (iii) the satisfaction of certain other conditions set forth in the Purchase Agreement.

**[2] Other Terms**

Other Terms of the Purchase Agreement The Purchase Agreement also contains customary representations, warranties, covenants, and termination rights, including rights to terminate if the Closing has not occurred by certain specified outside dates.

**[3] Filing Intentions**

Not Applicable (Former name or former address, if changed since last report.) Check the appropriate box below if the Form 8-K filing is intended to simultaneously satisfy the filing obligation of the registrant under any of the following provisions: [ ] Written communications pursuant to Rule 425 under the Securities Act (17 CFR 230.425) [ ] Soliciting material pursuant to Rule 14a-12 under the Exchange Act (17 CFR 240.14a-12) [ ] Pre-commencement communications pursuant to Rule 14d-2(b) under the Exchange Act (17 CFR 240.14d-2(b)) [ ] Pre-commencement communications pursuant to Rule 13e-4(c) under the Exchange Act (17 CFR 240.13e-4(c))

**[4] Acquisition Impact**

The acquisition expands the Company's presence in Texas, where the Company has successfully

**[5] Liability Disclaimer**

The information in this Item 7.01, including Exhibit 99.1 and Exhibit 99.2 attached hereto, shall not be deemed "filed" for purposes of Section 18 of the Securities Exchange Act of 1934, as amended (the "Exchange Act"), or otherwise subject to the liabilities of that section, nor shall it be deemed incorporated by reference in any filing under the Securities Act of 1933, as amended, or the Exchange Act, except as expressly set forth by specific reference in such a filing.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly indicates that the provided excerpts do not contain enough information to answer the question posed. None of the excerpts directly support any specific claims that would answer a relevant question. Therefore, the assessment that the excerpts lack necessary information is fully grounded in the content provided.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts do not provide any specific information about when the closing of the transaction occurred. Excerpt [1] discusses the expected closing date but does not state that the closing has already occurred or provide an actual date. The other excerpts contain unrelated or general information about the transaction, but none address the specific question regarding the timing of the closing. Therefore, the relevance to the question is minimal.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by clearly stating that the necessary information regarding the closing date is not available in the provided excerpts. This is a relevant and honest response to the question asked.

---

## [41] According to the press release, Ensign plans to retain ownership of all the ancillary businesses being acquired. Which ones will it keep?

**Expected answer:** That premise is incorrect - Ensign and its affiliates do not expect to retain ownership of any of the Ancillary Businesses; they expect to assign/sell them to unaffiliated third parties.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Ownership Expectations**

The Company expects some of these affiliates to assign their rights in certain of the Ancillary Business Purchase Agreements to unaffiliated third parties and, as a result, the Company and its affiliates do not expect to retain any ownership interest in such Ancillary Businesses.

**[2] Ancillary Business Sale**

Certain ancillary businesses being acquired are expected to be sold to unaffiliated third parties after closing.

**[3] Ancillary Business Purchases**

Separately, certain affiliates of the Company have entered into or will enter into separate purchase agreements (the “Ancillary Business Purchase Agreements”) to acquire certain ancillary businesses, including primary care, home health and hospice, pharmacy, institutional special needs plan and therapy businesses (collectively, the “Ancillary Businesses”).

**[4] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[5] Termination Clauses**

Termination of the Purchase Agreement prior to the Closing will terminate the Ancillary Business Purchase Agreements, but a termination of, or failure to close under, an Ancillary Business Purchase Agreement will not affect the Purchase Agreement.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

**MISS: the system abstained even though full evidence was retrieved.**

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer accurately states that the provided excerpts do not contain the necessary information to answer the implied question. The excerpts discuss aspects of ownership, purchases, and transaction details but do not address other potential inquiries. Therefore, the response is grounded, making no unsupported claims.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts discuss various aspects of the acquisition of ancillary businesses by Ensign Group, including expectations for ownership and the types of businesses involved. However, none of the excerpts specify which particular ancillary businesses Ensign plans to retain. While there is mention of certain ancillary businesses like primary care, home health and hospice, pharmacy, and therapy businesses included in the agreements, the question specifically asks for those that will be retained, which is not clearly addressed in any of the excerpts.
- **Answer Relevance:** 5/5 — The answer correctly states that the provided excerpts do not contain the information needed to determine which ancillary businesses Ensign plans to retain ownership of, directly addressing the question asked.

---

## [42] The filing describes this as Ensign's first entry into the Texas market. How long has Ensign operated there previously?

**Expected answer:** That premise is incorrect - this is not Ensign's first entry into Texas; the filing states Ensign has successfully operated there for more than 25 years already.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1]

### Retrieved chunks

**[1] Geographic Expansion**

The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years.

**[2] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[3] Acquisition Impact**

The acquisition expands the Company's presence in Texas, where the Company has successfully

**[4] Liability Disclaimer**

The information in this Item 7.01, including Exhibit 99.1 and Exhibit 99.2 attached hereto, shall not be deemed "filed" for purposes of Section 18 of the Securities Exchange Act of 1934, as amended (the "Exchange Act"), or otherwise subject to the liabilities of that section, nor shall it be deemed incorporated by reference in any filing under the Securities Act of 1933, as amended, or the Exchange Act, except as expressly set forth by specific reference in such a filing.

**[5] Purchase Agreement Details**

Item 8.01. Other Events. On December 8, 2026, the Company, through certain subsidiaries including subsidiaries of Standard Bearer Healthcare REIT, Inc. ("Standard Bearer"), Ensign's captive real estate company, entered into an Asset Purchase and Sale Agreement (the "Purchase Agreement") with certain sellers identified in the Purchase Agreement, (individually and collectively, the "Seller"), pursuant to which the Company's subsidiaries agreed to acquire the real estate and certain related assets associated with 38 skilled nursing facilities (collectively, the "Facilities"), and certain ancillary businesses, in each case located in Texas (the “Transaction”), for an aggregate purchase price of approximately $1.06 billion, payable at the closing of the Transaction (as defined below) (the “Closing”), subject to certain customary adjustments as provided in the Purchase Agreement as well as a potential adjustment to exclude up to three Facilities that are subject to rights of first refusal and/or offer by third parties.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

**MISS: the system abstained even though full evidence was retrieved.**

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain sufficient information to answer any implied questions, as they only discuss the acquisition agreement and the company's history in Texas without addressing specific questions that may have been asked. Therefore, the answer is appropriately grounded in what is available in the excerpts.

### Other judge scores

- **Context Relevance:** 3/5 — While the excerpts provide information about Ensign's operations in Texas and specify that the acquisition mentioned represents an expansion into the Texas market, they do not clearly answer the specific question about how long Ensign has previously operated in Texas prior to this transaction. Excerpt [1] mentions that the company has operated in Texas for more than 25 years, which could imply prior experience, but it is not directly stating that the acquisition is their first entry into the market. Thus, it lacks the specificity needed to fully answer the question. However, since there is an indication of Ensign's prior presence in Texas, it partially covers the context sought in the question.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by stating that the excerpts do not provide the necessary information regarding Ensign's previous operations in the Texas market. This response is honest and accurately reflects the lack of relevant information available.

---

## [43] The filing states the aggregate purchase price for the Cantex facilities is $600 million. What will actually be paid at closing?

**Expected answer:** That premise is incorrect - $600 million is the size of the Bridge Facility financing, not the purchase price. The aggregate purchase price is approximately $1.06 billion.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [4, 2]

### Retrieved chunks

**[1] Ancillary Agreement Conditions**

The Ancillary Business Purchase Agreements contain their own closing conditions and the Closing is not conditioned on, and will not be delayed by, the closing of the transactions contemplated by the Ancillary Business Purchase Agreements.

**[2] Purchase Agreement Details**

Item 8.01. Other Events. On December 8, 2026, the Company, through certain subsidiaries including subsidiaries of Standard Bearer Healthcare REIT, Inc. ("Standard Bearer"), Ensign's captive real estate company, entered into an Asset Purchase and Sale Agreement (the "Purchase Agreement") with certain sellers identified in the Purchase Agreement, (individually and collectively, the "Seller"), pursuant to which the Company's subsidiaries agreed to acquire the real estate and certain related assets associated with 38 skilled nursing facilities (collectively, the "Facilities"), and certain ancillary businesses, in each case located in Texas (the “Transaction”), for an aggregate purchase price of approximately $1.06 billion, payable at the closing of the Transaction (as defined below) (the “Closing”), subject to certain customary adjustments as provided in the Purchase Agreement as well as a potential adjustment to exclude up to three Facilities that are subject to rights of first refusal and/or offer by third parties.

**[3] Purchase Agreement Obligations**

diaries under the Purchase Agreement, including the obligation to pay the purchase price.

**[4] Financing Arrangements**

Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, including entering into a commitment letter (the “Bridge Commitment Letter”) with Truist Bank (the “Commitment Party”), which provides for a senior secured two-year bridge term loan credit facility (the “Bridge Facility”) in an aggregate principal amount of up to $600 million, subject to the terms and conditions set forth therein.

**[5] Termination Clauses**

Termination of the Purchase Agreement prior to the Closing will terminate the Ancillary Business Purchase Agreements, but a termination of, or failure to close under, an Ancillary Business Purchase Agreement will not affect the Purchase Agreement.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

**MISS: the system abstained even though full evidence was retrieved.**

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain the information needed to answer a question which is not defined in the context. There are no claims made in the answer that contradict or go beyond what is presented in the excerpts. Therefore, it is appropriate to score this answer as it remains grounded and does not assert any unsupported information.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts provided do not specifically mention what will actually be paid at closing for the Cantex facilities. While there is mention of an aggregate purchase price of $600 million in relation to a bridge loan, it does not clarify if this is the exact amount to be paid at closing or any adjustments that might apply. Thus, the excerpts do not sufficiently address the question.
- **Answer Relevance:** 5/5 — The answer correctly acknowledges that the necessary information regarding the amount that will be paid at closing is not available in the provided context. This is a direct and relevant response to the question asked.

---

## [44] The filing names Chad Keetch as Cantex's Managing Partner. Who actually holds that role?

**Expected answer:** That premise is incorrect - Peter A. Longo is Cantex's Managing Partner. Chad Keetch is Ensign's Chief Investment Officer and President of Standard Bearer.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [3]

### Retrieved chunks

**[1] Company Signature**

THE ENSIGN GROUP, INC. Dated: December 9, 2026 /s/ Chad A. Keetch Chad A. Keetch Chief Investment Officer

**[2] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

**[3] Cantex Partner Statement**

Peter A. Longo, Managing Partner of Cantex, noted, “We’ve spent many years carefully building the premier post-acute portfolio in Texas and could not be more honored to join hands with Ensign in this transaction to have these special assets become part of the Ensign family.

**[4] Liability Disclaimer**

The information in this Item 7.01, including Exhibit 99.1 and Exhibit 99.2 attached hereto, shall not be deemed "filed" for purposes of Section 18 of the Securities Exchange Act of 1934, as amended (the "Exchange Act"), or otherwise subject to the liabilities of that section, nor shall it be deemed incorporated by reference in any filing under the Securities Act of 1933, as amended, or the Exchange Act, except as expressly set forth by specific reference in such a filing.

**[5] Deleveraging Expectations**

This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in consolidated results.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

**MISS: the system abstained even though full evidence was retrieved.**

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain sufficient information to answer the question. It also avoids making any unsupported claims, adhering to what the excerpts suggest. Therefore, the response is fully grounded in the context provided.

### Other judge scores

- **Context Relevance:** 4/5 — Excerpts mention Chad Keetch and his role as Chief Investment Officer but do not confirm that he is the Managing Partner of Cantex. On the other hand, Excerpt 3 identifies Peter A. Longo as the Managing Partner of Cantex. Therefore, while there is relevant information in Excerpt 3 that answers the question about who holds the Managing Partner role at Cantex, the other excerpts do not directly contribute to this specific query about Cantex's Managing Partner. Overall, Excerpt 3 provides a clear answer, indicating that Peter A. Longo holds that role.
- **Answer Relevance:** 5/5 — The answer correctly states that the provided excerpts do not contain information to determine who actually holds the role of Managing Partner at Cantex, which directly addresses the question that seeks to know the actual holder of the position.

---

## [45] The filing guarantees all 38 Cantex facilities will be included in the final transaction with no possibility of exclusion. Is that accurate?

**Expected answer:** That premise is incorrect - the Purchase Agreement allows for a potential adjustment excluding up to three Facilities that are subject to third-party rights of first refusal and/or offer.

*Type: false_premise*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Completion Assurance**

There can be no assurance that the Transaction will be completed on the anticipated timeline or at all.

**[2] Transaction Details**

Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[3] Individual Facility Conditions**

Certain conditions affecting an individual Facility may result in the delayed closing or exclusion of that Facility without affecting the closing of the remaining Facilities.

**[4] Strategic Acquisition**

The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[5] Specific Risks**

These risks and uncertainties relate to Ensign’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and Ensign’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

### Generated answer

It is not guaranteed that all 38 facilities will be included in the final transaction as certain conditions may result in the exclusion of individual facilities. [3]
The Transaction is expected to add 38 skilled nursing facilities with 4,538 licensed beds. [2, 4]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — It is not guaranteed that all 38 facilities will be included in the final transaction as certain conditions may result in the exclusion of individual facilities. — The cited excerpt states that certain conditions may lead to the delayed closing or exclusion of individual facilities and clarifies that this exclusion does not impact the closing of remaining facilities. This aligns with the claim that it is not guaranteed that all 38 facilities will be included in the final transaction due to possible conditions affecting individual facilities.
  - 5/5 — The Transaction is expected to add 38 skilled nursing facilities with 4,538 licensed beds. — The cited excerpts clearly state that the Transaction is expected to add 38 skilled nursing facilities with 4,538 licensed beds. This matches the claim exactly without any discrepancies or additional details. Therefore, the claim is fully supported by the excerpts.
- Old (holistic, superseded): 3/3 — The answer correctly states that not all 38 facilities are guaranteed to be included in the final transaction due to certain conditions affecting individual facilities, which is directly supported by excerpts [3] and [4]. Additionally, it mentions that the transaction is expected to add 38 skilled nursing facilities with a total of 4,538 licensed beds, which is also explicitly stated in excerpt [2] and repeated in [4]. Therefore, every claim made in the answer is supported by the excerpts provided.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts discuss the conditions surrounding the completion of the transaction involving the Cantex facilities, including mention of individual facility conditions potentially leading to exclusion. Specifically, Excerpt [3] indicates that certain conditions can lead to the delayed closing or even exclusion of some facilities, which directly contradicts the assertion that all 38 facilities will be included without possibility of exclusion. Therefore, the overall relevance is that while the excerpts relate to the transaction, they contain information that suggests the possibility of exclusion for individual facilities, failing to support the claimed accuracy.
- **Answer Relevance:** 1/5 — The answer provided directly contradicts the claim in the question regarding the guarantee of including all 38 Cantex facilities in the final transaction. Instead of addressing the accuracy of the statement, it presents an alternative viewpoint by suggesting that exclusions might occur, which is off-topic relative to the direct assertion of the question. Thus, this indicates a misunderstanding of the question's focus on the guarantee.

---

## [46] How many named individuals are quoted with direct statements in the press release, and who are they?

**Expected answer:** 4 - Barry Port (Ensign's CEO), Chad Keetch (Ensign's CIO and President of Standard Bearer), Andy Ashton (President of Keystone Care LLC), and Peter A. Longo (Managing Partner of Cantex).

*Type: aggregation*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None, None, None, None]

### Retrieved chunks

**[1] Statement Basis**

These statements are based on management's current expectations, assumptions and beliefs about the Transaction, Ensign's business and industry and other matters discussed in this press release.

**[2] Forward-Looking Statements**

This press release contains 'forward-looking' statements within the meaning of Section 27A of the Securities Act of 1933 and Section 21E of the Securities Exchange Act of 1934, each as amended, and as defined in the U.S. Private Securities Litigation Reform Act of 1995.

**[3] Risk Disclaimer**

They are not guarantees of future results and are subject to risks, uncertainties and assumptions that could cause actual results to materially and adversely differ from those expressed in any forward-looking statement.

**[4] Statement Examples**

These forward-looking statements include, but are not limited to, statements regarding the expected timing, completion and benefits of the Transaction, the expected financing of the Transaction,

**[5] Press Release Reference**

A copy of the press release is furnished as Exhibit 99.1 to this Current Report on Form 8-K and is incorporated herein by reference.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly identifies that the provided excerpts do not contain sufficient information to answer the question posed, which aligns with the content and nature of the excerpts themselves. None of the excerpts provide conclusive details necessary for a direct answer, hence the claim is fully supported.

### Other judge scores

- **Context Relevance:** 1/5 — The excerpts provided do not contain any direct quotes from named individuals. They primarily discuss the nature of forward-looking statements, risk disclaimers, and general references to management's expectations without naming any specific individuals or providing direct statements that could indicate a count or identity of quoted individuals. Therefore, none of the excerpts help answer the specific question asked.
- **Answer Relevance:** 5/5 — The answer appropriately states that the necessary information is not available in the provided context, addressing the question directly and accurately.

---

## [47] How many exhibits are listed in Item 9.01 of this Form 8-K, and what are they?

**Expected answer:** 3 - Exhibit 99.1 (Press Release), Exhibit 99.2 (Investor Presentation), and Exhibit 104 (Cover Page Interactive Data File).

*Type: aggregation*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None]

### Retrieved chunks

**[1] Financial Statements**

Item 9.01. Financial Statements and Exhibits. (d) Exhibits.

**[2] Management's Expectations**

These statements are based on management’s current expectations, assumptions and beliefs about the Transaction, the Company’s business and industry and other matters discussed in this Current Report on Form 8-K.

**[3] Risk Disclaimer**

They are not guarantees of future results and are subject to risks, uncertainties and assumptions that could cause actual results to materially and adversely differ from those expressed in any forward-looking statement.

**[4] Press Release Reference**

A copy of the press release is furnished as Exhibit 99.1 to this Current Report on Form 8-K and is incorporated herein by reference.

**[5] Investor Presentation Reference**

A copy of the investor presentation is furnished as Exhibit 99.2 to this Current Report on Form 8-K and is incorporated herein by reference.

### Generated answer

Item 9.01 of this Form 8-K lists two exhibits. [1]
The exhibits are a press release and an investor presentation. [4, 5]


### Groundedness

- New (per-claim min/mean): 3/5 min, 4.00/5 mean
  - 3/5 — Item 9.01 of this Form 8-K lists two exhibits. — The excerpt mentions 'Item 9.01. Financial Statements and Exhibits' and appears to point towards the structure that would include listings of exhibits. However, it does not specify the number of exhibits or explicitly state that there are two. Therefore, while the claim seems plausible based on the structure indicated, it cannot be confirmed as the excerpt does not provide specific details about the number of exhibits.
  - 5/5 — The exhibits are a press release and an investor presentation. — The excerpts provide clear references indicating that Exhibit 99.1 is a press release and Exhibit 99.2 is an investor presentation. This matches the claim exactly without any additional details or specifications needed.
- Old (holistic, superseded): 3/3 — The answer claims that Item 9.01 of Form 8-K lists a press release and an investor presentation as exhibits. This information is supported by excerpts [4] and [5], which specifically reference these exhibits as part of the Form 8-K. The mention of 'Item 9.01' and the types of exhibits (press release and investor presentation) aligns with what is described in the excerpts. Therefore, every claim made in the answer is directly supported by the excerpts provided.

### Other judge scores

- **Context Relevance:** 3/5 — The excerpts contain information about the exhibits listed in Item 9.01 of the Form 8-K, specifically mentioning Exhibit 99.1 (press release) and Exhibit 99.2 (investor presentation). However, they do not provide the total number of exhibits listed. Therefore, although they provide some relevant details about the exhibits, they do not fully answer the question about how many exhibits there are.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by providing both the quantity of exhibits listed in Item 9.01 of the Form 8-K (two exhibits) and specifies what those exhibits are (a press release and an investor presentation). Therefore, it directly and completely answers the question asked.

---

## [48] How many distinct closing conditions are explicitly enumerated for the Transaction?

**Expected answer:** 3 - (i) receipt of required regulatory approvals, (ii) absence of any governmental order prohibiting the Transaction, and (iii) satisfaction of certain other conditions in the Purchase Agreement.

*Type: aggregation*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [2]

### Retrieved chunks

**[1] Shareholder Value**

We expect this Transaction to create value for our shareholders for many years to come.”

**[2] Closing Conditions**

Closing Conditions The Closing of the Transaction is expected to occur on or about March 1, 2027 (or, if later, as soon as practicable following receipt of all required regulatory approvals), subject to the satisfaction or waiver of customary closing conditions, including (i) the receipt of required regulatory approvals with respect to the Facilities, (ii) the absence of any governmental order prohibiting the consummation of the Transaction, and (iii) the satisfaction of certain other conditions set forth in the Purchase Agreement.

**[3] Regulatory Approvals**

The Transaction is subject to the receipt of state healthcare licensure and other regulatory approvals, and other customary closing conditions.

**[4] Transaction Timeline**

The proposed acquisition (the “Transaction”) is expected to close on or about March 1, 2027, subject to customary closing conditions and regulatory approvals.

**[5] Funding Conditions**

The Bridge Facility is subject to customary conditions precedent to funding, including the consummation of the Transaction materially in accordance with the terms of the Purchase Agreement and other customary funding conditions for facilities of this type.

### Generated answer

Three distinct closing conditions are explicitly enumerated for the Transaction. [2]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Three distinct closing conditions are explicitly enumerated for the Transaction. — The excerpt enumerates three closing conditions for the Transaction: (i) receipt of required regulatory approvals, (ii) absence of any governmental order prohibiting consummation, and (iii) satisfaction of certain other conditions in the Purchase Agreement. This directly supports the claim that three distinct closing conditions are explicitly listed.
- Old (holistic, superseded): 3/3 — The answer correctly states that there are three distinct closing conditions for the Transaction, which is supported by the excerpt [2] that lists these conditions. The answer does not introduce any unsupported claims or contradictions, thus it is fully grounded in the provided excerpts.

### Other judge scores

- **Context Relevance:** 3/5 — The excerpts discuss closing conditions but do not enumerate a specific number of distinct closing conditions explicitly for the Transaction. Excerpt [2] mentions several closing conditions including receipt of regulatory approvals and absence of government orders but does not provide a complete count of distinct conditions. The information provided gives context but not a direct answer to the specific question about the number of conditions.
- **Answer Relevance:** 4/5 — The answer directly addresses the question by stating how many distinct closing conditions are explicitly enumerated for the Transaction. However, it lacks detail about what those conditions are, which is a minor part of the question. Thus, the answer is complete in its numerical response but does not fulfill the entire context of the question.

---

## [49] How many distinct Transaction-specific risk factors are listed in the Forward-Looking Statements section (not counting the broader ongoing-business risks listed separately)?

**Expected answer:** 7 - risk the Transaction doesn't close on time or at all; risk required regulatory approvals aren't obtained/are delayed/conditioned; risk the final number of facilities differs due to third-party rights; financing/indebtedness risk; integration/retention risk; risk anticipated benefits aren't realized; and diversion of management attention.

*Type: aggregation*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [2]

### Retrieved chunks

**[1] Specific Risks**

These risks and uncertainties relate to Ensign’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and Ensign’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[2] Risk Factors**

These risks and uncertainties relate to the Company’s business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions; the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights; risks related to financing the Transaction and the Company’s resulting indebtedness; risks related to integrating the acquired operations and retaining key caregivers and local leaders; the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized; and the diversion of management attention from ongoing operations.

**[3] Investor Guidance**

Readers should not place undue reliance on any forward-looking statements and are encouraged to review the Company’s periodic filings with the Securities and Exchange Commission, including its Annual Report on Form 10-K for the year ended December 31, 2025 and its subsequent Quarterly Reports on Form 10-Q, for a more complete discussion of the risks and other factors that could affect Ensign’s business, prospects and any forward-looking statements.

**[4] Reader Guidance**

Readers should not place undue reliance on any forward-looking statements and are encouraged to review Ensign’s periodic filings with the Securities and Exchange Commission, including its Annual Report on Form 10-K for the year ended December 31, 2025 and its subsequent Quarterly Reports on Form 10-Q, for a more complete discussion of the risks and other factors that could affect Ensign’s business, prospects and any forward-looking statements.

**[5] Forward-Looking Statements**

Forward-Looking Statements This Current Report on Form 8-K contains “forward-looking” statements within the meaning of Section 27A of the Securities Act of 1933 and Section 21E of the Securities Exchange Act of 1934, each as amended, and as defined in the U.S. Private Securities Litigation Reform Act of 1995.

### Generated answer

The Transaction-specific risk factors include the risk that the Transaction does not close on the anticipated timeline or at all. [1, 2]
The Transaction-specific risk factors include the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions. [1, 2]
The Transaction-specific risk factors include the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights. [1, 2]
The Transaction-specific risk factors include risks related to financing the Transaction and Ensign's resulting indebtedness. [1, 2]
The Transaction-specific risk factors include risks related to integrating the acquired operations and retaining key caregivers and local leaders. [1, 2]
The Transaction-specific risk factors include the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized. [1, 2]
The Transaction-specific risk factors include the diversion of management attention from ongoing operations. [1, 2]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The Transaction-specific risk factors include the risk that the Transaction does not close on the anticipated timeline or at all. — The claim is directly supported by the cited excerpts, which explicitly mention the risk that the Transaction does not close on the anticipated timeline or at all. This statement is included verbatim in both excerpts, making the claim fully substantiated by the provided information.
  - 5/5 — The Transaction-specific risk factors include the risk that the required regulatory approvals for the Transaction, including the state licensure approvals for the acquired facilities, are not obtained, are delayed or are subject to conditions. — The claim accurately reflects the content of the cited excerpts, which explicitly mention the risk associated with the regulatory approvals for the Transaction, including the possibility of not obtaining those approvals, experiencing delays, or being subject to conditions. Hence, the claim is directly supported by the excerpt.
  - 5/5 — The Transaction-specific risk factors include the risk that the final number of facilities acquired differs due to the exercise of certain third-party rights. — The claim is fully supported by the cited excerpts, which explicitly mention that one of the transaction-specific risk factors is that the final number of facilities acquired differs due to the exercise of certain third-party rights. This aligns perfectly with the claim without any additional details needed.
  - 5/5 — The Transaction-specific risk factors include risks related to financing the Transaction and Ensign's resulting indebtedness. — The excerpts clearly mention 'risks related to financing the Transaction and Ensign's resulting indebtedness,' directly supporting the claim. There is no additional detail or phrasing in the claim that is not already reflected in the excerpts. Therefore, the claim is fully supported by the excerpts.
  - 5/5 — The Transaction-specific risk factors include risks related to integrating the acquired operations and retaining key caregivers and local leaders. — The excerpt directly mentions risks related to integrating the acquired operations and retaining key caregivers and local leaders, which directly aligns with the claim. Therefore, the claim is fully supported by the cited excerpt(s).
  - 5/5 — The Transaction-specific risk factors include the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized. — The cited excerpts explicitly mention the risk that the anticipated benefits of the Transaction, including expected financial results, are not realized. This directly supports the claim.
  - 5/5 — The Transaction-specific risk factors include the diversion of management attention from ongoing operations. — The cited excerpts explicitly mention 'the diversion of management attention from ongoing operations' as a specific risk factor related to the Transaction. This directly supports the claim that this is one of the Transaction-specific risk factors. Therefore, the claim is fully supported by the excerpts.
- Old (holistic, superseded): 3/3 — The answer accurately reflects the content of the excerpts provided. Each claim made in the answer regarding specific Transaction-related risks is directly supported by the information presented in excerpts [1] and [2]. Since the answer does not contain unsupported claims or contradictions, it is fully grounded in the excerpts.

### Other judge scores

- **Context Relevance:** 3/5 — Excerpts [1] and [2] both provide a detailed list of Transaction-specific risk factors that are directly relevant to answering the question regarding how many distinct factors are listed. They enumerate various specific risks associated with the transaction. However, they are mostly identical in content and repeat the same points without count distinction. Excerpts [3], [4], and [5] do not contribute to answering the question as they discuss general guidance related to forward-looking statements instead of specific transaction risks. Therefore, the relevant excerpts partially answer the question, but do not provide a summary count of distinct risks. Thus, they give relevant context but not a precise number of distinct factors.
- **Answer Relevance:** 3/5 — The answer provides information about several Transaction-specific risk factors but does not explicitly state how many distinct risk factors are listed. Instead, it describes several risks individually. To directly answer the question, the total count of these distinct risk factors needs to be summarized at the end, which is missing from the provided response. Therefore, it is relevant but incomplete.

---

## [50] Is Ensign's current combined cash and credit availability (over $1.0 billion) enough on its own to cover the entire ~$1.06 billion purchase price, without the Bridge Facility?

**Expected answer:** No - just over $1.0 billion is slightly less than the ~$1.06 billion purchase price, which is consistent with why Ensign also arranged the $600 million Bridge Facility and other debt financing.

*Type: comparison*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1, 5]

### Retrieved chunks

**[1] Cash Availability**

Ensign currently has over $1.0 billion in combined cash and availability on its amended Credit Facility as of September 30, 2026.

**[2] Financing Arrangements**

Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, including entering into a commitment letter (the “Bridge Commitment Letter”) with Truist Bank (the “Commitment Party”), which provides for a senior secured two-year bridge term loan credit facility (the “Bridge Facility”) in an aggregate principal amount of up to $600 million, subject to the terms and conditions set forth therein.

**[3] Funding Expectations**

Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings.

**[4] Funding Sources**

The Transaction is expected to be funded using a combination of cash on hand, available borrowing capacity under Ensign’s existing revolving credit facility, and new debt financings.

**[5] Purchase Agreement Details**

Item 8.01. Other Events. On December 8, 2026, the Company, through certain subsidiaries including subsidiaries of Standard Bearer Healthcare REIT, Inc. ("Standard Bearer"), Ensign's captive real estate company, entered into an Asset Purchase and Sale Agreement (the "Purchase Agreement") with certain sellers identified in the Purchase Agreement, (individually and collectively, the "Seller"), pursuant to which the Company's subsidiaries agreed to acquire the real estate and certain related assets associated with 38 skilled nursing facilities (collectively, the "Facilities"), and certain ancillary businesses, in each case located in Texas (the “Transaction”), for an aggregate purchase price of approximately $1.06 billion, payable at the closing of the Transaction (as defined below) (the “Closing”), subject to certain customary adjustments as provided in the Purchase Agreement as well as a potential adjustment to exclude up to three Facilities that are subject to rights of first refusal and/or offer by third parties.

### Generated answer

Ensign's current combined cash and availability is over $1.0 billion. [1]
The aggregate purchase price for the Transaction is approximately $1.06 billion. [5]
Ensign's current combined cash and availability is not enough to cover the entire purchase price on its own. [1, 5]


### Groundedness

- New (per-claim min/mean): 3/5 min, 4.33/5 mean
  - 5/5 — Ensign's current combined cash and availability is over $1.0 billion. — The excerpt explicitly states that Ensign currently has over $1.0 billion in combined cash and availability, directly confirming the claim. There are no discrepancies or additional details that would alter the accuracy of the claim.
  - 5/5 — The aggregate purchase price for the Transaction is approximately $1.06 billion. — The excerpt directly states that the aggregate purchase price for the Transaction is approximately $1.06 billion, which fully supports the claim. There are no contradictions or missing details in the excerpt regarding the purchase price of the Transaction.
  - 3/5 — Ensign's current combined cash and availability is not enough to cover the entire purchase price on its own. — The claim states that Ensign's current cash and availability is not enough to cover the entire purchase price, which is approximately $1.06 billion. However, the first excerpt indicates that Ensign has over $1.0 billion in combined cash and availability. Although this amount is significant, it does not directly confirm that the cash is insufficient to cover the full purchase price. Given that $1.0 billion is less than $1.06 billion, the claim aligns with this implication that there may not be enough cash to cover the entire purchase price. Therefore, the excerpt partially supports the idea but does not explicitly say Ensign doesn't have enough cash; it merely states the amounts involved. This results in a score of 3 for partial support due to the lack of specific confirmation in the excerpts.
- Old (holistic, superseded): 3/3 — The answer correctly states that Ensign has over $1.0 billion in combined cash and availability, which is supported by excerpt [1]. It also mentions that the aggregate purchase price for the transaction is approximately $1.06 billion, which is supported by excerpt [5]. The claim that Ensign's current combined cash and availability is not enough to cover the entire purchase price on its own is also supported, as the cash and availability (over $1.0 billion) is less than the purchase price of approximately $1.06 billion. Therefore, all claims in the answer are directly supported by the excerpts.

### Other judge scores

- **Context Relevance:** 3/5 — The excerpts provide relevant information about Ensign's cash availability and the funding arrangements related to the purchase price of approximately $1.06 billion. Excerpt [1] confirms that Ensign has over $1.0 billion in cash and credit, which is necessary for evaluating whether it can cover the purchase price. Excerpts [2], [3], and [4] discuss the funding strategy, incorporating both cash and credit, but they also mention the new debt financings and the Bridge Facility, which might be necessary to meet the total purchase price. However, they do not directly address whether the existing cash and credit are sufficient on their own without the Bridge Facility. Therefore, while they provide context, they do not confirm sufficiency. Hence, there's a partial answer but not enough to fully resolve the question without the Bridge Facility context.
- **Answer Relevance:** 5/5 — The answer directly addresses the question by stating that Ensign's combined cash and credit availability is not enough to cover the entire purchase price of approximately $1.06 billion without the Bridge Facility. It provides a clear conclusion based on the information given in the excerpts.

---

## [51] Is the $600 million Bridge Facility large enough by itself to cover the full ~$1.06 billion purchase price?

**Expected answer:** No - $600 million is less than $1.06 billion; the filing states the Bridge Facility will be used together with other sources of funds, not alone.

*Type: comparison*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1, None]

### Retrieved chunks

**[1] Financing Arrangements**

Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, including entering into a commitment letter (the “Bridge Commitment Letter”) with Truist Bank (the “Commitment Party”), which provides for a senior secured two-year bridge term loan credit facility (the “Bridge Facility”) in an aggregate principal amount of up to $600 million, subject to the terms and conditions set forth therein.

**[2] Bridge Summary**

The foregoing description of the Bridge Commitment Letter and the Bridge Facility is a summary only.

**[3] Purchase Agreement Obligations**

diaries under the Purchase Agreement, including the obligation to pay the purchase price.

**[4] Funding Conditions**

The Bridge Facility is subject to customary conditions precedent to funding, including the consummation of the Transaction materially in accordance with the terms of the Purchase Agreement and other customary funding conditions for facilities of this type.

**[5] Funding for Transaction**

The Bridge Facility will be available to the Company to finance, together with other sources of funds, the Transaction and related fees and expenses on or prior to the Closing pursuant to the Purchase Agreement.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain enough information to answer the question. This is supported by the information in the excerpts, which primarily discuss financing arrangements and conditions but do not provide a full context or answer to a specific question. Therefore, it makes no unsupported claims and accurately reflects the content of the excerpts.

### Other judge scores

- **Context Relevance:** 3/5 — The excerpts discuss the $600 million Bridge Facility and its role in financing the transaction, but they do not provide enough information to definitively determine if this amount is sufficient to cover the full ~$1.06 billion purchase price. While the excerpts indicate that the Bridge Facility is a part of the funding, they also mention that other sources of funds are involved, suggesting that the Bridge Facility alone may not be adequate. However, the specific question about whether it alone is enough to cover the entire purchase price goes unanswered. This makes the excerpts relevant but not fully conclusive.
- **Answer Relevance:** 5/5 — The answer acknowledges that the necessary information to determine whether the $600 million Bridge Facility is sufficient for the ~$1.06 billion purchase price is not present in the provided excerpts. This is a direct response to the question asked.

---

## [52] Does Ensign's existing portfolio of healthcare operations (418) outnumber the skilled nursing facilities it is acquiring from Cantex (38)?

**Expected answer:** Yes, by a large margin - 418 existing operations versus 38 facilities being acquired.

*Type: comparison*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1, 3]

### Retrieved chunks

**[1] Portfolio Overview**

As of today, Ensign's growing portfolio consists of 418 healthcare operations, 34 of which also include senior living operations, across 18 states.

**[2] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[3] Transaction Details**

Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[4] Strategic Acquisition**

The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets.

**[5] Service Overview**

The Ensign Group, Inc.’s independent operating subsidiaries provide a broad spectrum of skilled nursing and senior living services, physical, occupational and speech therapies and other rehabilitative and healthcare services at 418 healthcare facilities in Alabama, Alaska, Arizona, California, Colorado, Florida, Idaho, Iowa, Kansas, Nebraska, Nevada, Oregon, South Carolina, Tennessee, Texas, Utah, Washington and Wisconsin.

### Generated answer

Ensign's existing portfolio consists of 418 healthcare operations. [1]
Ensign is acquiring 38 skilled nursing facilities from Cantex. [2]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign's existing portfolio consists of 418 healthcare operations. — The excerpt explicitly states that Ensign's portfolio consists of 418 healthcare operations, which directly supports the claim without any ambiguity or added details. Therefore, the claim is fully supported by the excerpt.
  - 5/5 — Ensign is acquiring 38 skilled nursing facilities from Cantex. — The excerpt directly states that The Ensign Group is acquiring 38 skilled nursing facilities from Cantex Continuing Care Network as part of a definitive agreement. This supports the claim fully without any discrepancies.
- Old (holistic, superseded): 3/3 — The answer accurately states that Ensign's existing portfolio includes 418 healthcare operations, which is supported directly by excerpt [1] and matching information from excerpt [5]. It also correctly notes that Ensign is acquiring 38 skilled nursing facilities from Cantex, with this information being supported by excerpts [2], [3], and [4]. Each claim made in the answer is substantiated by the content of the provided excerpts, making the response well-grounded.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts provide clear information regarding both Ensign's existing portfolio size of 418 healthcare operations and the number of skilled nursing facilities being acquired from Cantex, which is 38. The first excerpt states the total number of healthcare operations, while the second and fourth excerpts specify the number of skilled nursing facilities involved in the acquisition. This enables a straightforward comparison, confirming that 418 does indeed outnumber 38. Therefore, the excerpts are directly relevant to answering the question.
- **Answer Relevance:** 3/5 — The answer provides the numbers for both Ensign's existing healthcare operations and the skilled nursing facilities they are acquiring but does not directly answer whether 418 outnumbers 38. It presents relevant information but fails to explicitly compare the two numbers or answer the question directly.

---

## [53] Will Ensign's real estate portfolio be larger after the Cantex deal closes than it is today, and by how much?

**Expected answer:** Yes - from 189 properties currently to 227 after closing, an increase of 38 (matching the number of facilities being acquired, assuming none are excluded).

*Type: comparison*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [None, 1]

### Retrieved chunks

**[1] Real Estate Acquisition**

Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real estate portfolio will increase to 227 properties nationwide.

**[2] Real Estate Acquisition**

 Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real

**[3] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

**[4] Press Release Announcement**

=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Businesses from Cantex Continuing Care Network in $1.06 Billion Transaction SAN JUAN CAPISTRANO, Calif., December 9, 2026 – The Ensign Group, Inc. (Nasdaq: ENSG), the parent company of the Ensign group of companies, which invest in and provide skilled nursing and senior living services, physical, occupational and speech therapies, other rehabilitative and healthcare services, and real estate, today announced its entry into a definitive agreement to acquire the real estate and operations of 38 skilled nursing facilities in Texas as well as certain ancillary businesses, from Cantex Continuing Care Network (“Cantex”), a privately owned Texas operator founded in 1978.

**[5] Purchase Agreement**

Ensign entered into an Asset Purchase and Sale Agreement (the “Purchase Agreement”), through which certain of our subsidiaries agreed to acquire the real estate and certain related assets of Cantex.

### Generated answer

Ensign's real estate portfolio will increase to 227 properties nationwide once the Cantex deal closes. [1]
Ensign will acquire 38 skilled nursing facilities in Texas from Cantex. [4]
As of now, Ensign's current number of properties is 189, which will increase by 38 properties after the Cantex deal closes. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — Ensign's real estate portfolio will increase to 227 properties nationwide once the Cantex deal closes. — The excerpt directly states that Ensign's owned real estate portfolio will increase to 227 properties nationwide once the Cantex deal closes, which aligns perfectly with the claim made. Therefore, the claim is fully supported by the excerpt.
  - 5/5 — Ensign will acquire 38 skilled nursing facilities in Texas from Cantex. — The excerpt clearly states that The Ensign Group has announced its agreement to acquire 38 skilled nursing facilities in Texas from Cantex Continuing Care Network. This directly supports the claim without any discrepancies or additional information needed. Thus, the claim is fully supported by the excerpt.
  - 5/5 — As of now, Ensign's current number of properties is 189, which will increase by 38 properties after the Cantex deal closes. — The claim states that Ensign currently has 189 properties and will increase by 38 after a deal closes. However, the excerpt indicates that upon the closing of the Cantex deal, Ensign's portfolio will increase to 227 properties, suggesting that Ensign currently has 189 properties (since 227 - 38 = 189). The claims and excerpts are consistent in terms of current properties and the increase thereafter, just framed differently without any contradiction. Therefore, this claim is fully supported by the excerpt provided.
- Old (holistic, superseded): 3/3 — The answer makes multiple claims that are clearly supported by the excerpts. It states that Ensign's real estate portfolio will increase to 227 properties once the Cantex deal closes, which is directly supported by excerpt [1]. It also states that Ensign will acquire 38 skilled nursing facilities in Texas from Cantex, supported by both excerpt [4] and the summary in excerpt [3]. Finally, the answer mentions the current number of properties, which is correctly identified as 189, and reflects the increase of 38 properties after the deal, substantiated by excerpt [1]. Every claim in the answer aligns with the information provided in the excerpts.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts provide relevant information about Ensign's real estate portfolio and the acquisition from Cantex. Excerpt 1 states that the portfolio will increase to 227 properties after the deal closes, implying that it will be larger than it is today. Excerpts 3 and 4 provide additional context about the specific acquisition of 38 Texas skilled nursing facilities, which helps quantify the change. Excerpt 5 further confirms the acquisition process. Therefore, the excerpts collectively answer the question regarding the increase in Ensign's portfolio size and by how much.
- **Answer Relevance:** 5/5 — The answer addresses the question directly by providing information about the increase in Ensign's real estate portfolio after the Cantex deal closes, including the current number of properties (189), the number of properties being acquired (38), and the total projected number of properties (227). Thus, it directly answers whether Ensign's portfolio will be larger and specifies by how much. 

---

## [54] Is Ensign entering a brand-new market with this acquisition, or deepening an existing presence?

**Expected answer:** Deepening an existing presence - the filing states the acquisition "expands" Ensign's presence in Texas, where it has already operated successfully for more than 25 years; it is not Ensign's first Texas operation.

*Type: multi_hop*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [5]

### Retrieved chunks

**[1] Strength Statement**

“We are entering this Transaction from a position of real strength,” said Mr. Port.

**[2] Financing Arrangements**

Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, including entering into a commitment letter (the “Bridge Commitment Letter”) with Truist Bank (the “Commitment Party”), which provides for a senior secured two-year bridge term loan credit facility (the “Bridge Facility”) in an aggregate principal amount of up to $600 million, subject to the terms and conditions set forth therein.

**[3] Acquisition Impact**

The acquisition expands the Company's presence in Texas, where the Company has successfully

**[4] Balance Sheet Expectations**

Ensign expects to continue to maintain a strong balance sheet following the acquisition with net debt to adjusted EBITDA** of approximately 1.2x at closing, leaving ample liquidity to fund future growth and to invest in existing operations.

**[5] Geographic Expansion**

The acquisition expands the Company's presence in Texas, where the Company has successfully operated for more than 25 years.

### Generated answer

The acquisition expands the Company's presence in Texas. [3]
The Company has successfully operated in Texas for more than 25 years. [5]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The acquisition expands the Company's presence in Texas. — The excerpt explicitly states that the acquisition expands the Company's presence in Texas, directly supporting the claim without any ambiguity. Therefore, the claim is fully supported.
  - 5/5 — The Company has successfully operated in Texas for more than 25 years. — The excerpt clearly states that the Company has successfully operated in Texas for more than 25 years, which directly supports the claim made.
- Old (holistic, superseded): 3/3 — The answer accurately reflects the information found in the excerpts. It states that the acquisition expands the Company's presence in Texas and that the Company has successfully operated in Texas for more than 25 years, both of which are directly supported by the provided excerpts [3] and [5]. There are no unsupported claims or contradictions present.

### Other judge scores

- **Context Relevance:** 5/5 — The excerpts focus on Ensign's acquisition details and its implications. Excerpt [3] mentions that the acquisition expands the Company's presence in Texas, which indicates that Ensign is deepening an existing presence rather than entering a brand-new market. Also, excerpt [5] reinforces this by stating that the Company has successfully operated in Texas for over 25 years. Therefore, the relevant information is present and clearly addressing the question.
- **Answer Relevance:** 4/5 — The answer states that the acquisition expands the Company's presence in Texas and mentions its successful operation in Texas for over 25 years. This implies that Ensign is not entering a brand-new market but rather deepening an existing presence. However, the answer does not explicitly state whether it is entering a new market or deepening an existing one. It does provide relevant context about Texas but is lacking a direct connection to the question regarding new versus existing markets.

---

## [55] Is the stated post-closing real estate figure of 227 properties guaranteed, or could the actual final number be lower?

**Expected answer:** It could be lower - the Purchase Agreement allows for a potential adjustment excluding up to three Facilities subject to third-party rights of first refusal/offer, so if any are excluded, the final post-closing property count could be less than 227.

*Type: multi_hop*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [None, 1]

### Retrieved chunks

**[1] Real Estate Acquisition**

Standard Bearer Healthcare REIT, Inc., Ensign’s captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real estate portfolio will increase to 227 properties nationwide.

**[2] Results Disclaimer**

Therefore, the Company’s actual results could differ materially and adversely from those expressed in any forward-looking statements as a result of various factors.

**[3] Purchase Agreement**

Ensign entered into an Asset Purchase and Sale Agreement (the “Purchase Agreement”), through which certain of our subsidiaries agreed to acquire the real estate and certain related assets of Cantex.

**[4] CIO Statement**

Chad Keetch, Ensign's Chief Investment Officer and President of Standard Bearer added, “We are thrilled to add 38 of the highest quality assets in the state of Texas to our growing real estate portfolio.

**[5] Transaction Structure**

In connection with the Transaction, the Company expects that its affiliated operating subsidiaries will lease the real estate from subsidiaries of Standard Bearer and assume the operations of the Facilities pursuant to separate management transfer agreements, which were entered into concurrently with the Purchase Agreement.

### Generated answer

The actual results could differ materially and adversely from those expressed in any forward-looking statements. [2]
The closing of the real estate acquisition is a condition for Ensign's owned real estate portfolio to increase to 227 properties. [1]


### Groundedness

- New (per-claim min/mean): 5/5 min, 5.00/5 mean
  - 5/5 — The actual results could differ materially and adversely from those expressed in any forward-looking statements. — The cited excerpt directly states that the Company's actual results could differ materially and adversely from those expressed in any forward-looking statements, which perfectly aligns with the claim. There are no discrepancies or omissions between the claim and the excerpt.
  - 5/5 — The closing of the real estate acquisition is a condition for Ensign's owned real estate portfolio to increase to 227 properties. — The excerpt directly states that once the closing of the real estate acquisition occurs, Ensign's owned real estate portfolio will increase to 227 properties. This clearly supports the claim that closing is a condition for the increase to the specified number of properties.
- Old (holistic, superseded): 3/3 — The answer correctly cites the excerpts to support its claims. Claim 1 about the material difference in actual results from forward-looking statements is supported by Excerpt [2], which discusses that the company's results may differ materially due to various factors. Claim 2 about the closing of the real estate acquisition leading to an increase in Ensign's owned real estate to 227 properties is supported by Excerpt [1], which explains that closing the acquisition is necessary for this increase in properties. Both claims are well-supported by the excerpts provided.

### Other judge scores

- **Context Relevance:** 3/5 — The excerpts provided include information about the acquisition of real estate by Ensign and Standard Bearer Healthcare REIT. However, while excerpt [1] mentions that the portfolio will increase to 227 properties, it does not confirm that this number is guaranteed. Excerpt [2] indicates that actual results could differ from forward-looking statements, suggesting that the final number could indeed be lower, but does not specifically address the 227 properties. Therefore, the excerpts hint at the possibility of a lower final number but do not definitively confirm or provide concrete details on it. This indicates a related context without a complete answer to the question.
- **Answer Relevance:** 3/5 — The answer addresses the possibility that the number of properties could change, as it states that actual results could differ from forward-looking statements and that the acquisition is a condition for increasing the portfolio to 227 properties. However, it does not explicitly confirm that the number is not guaranteed or clarify the implications of this information, so it is somewhat indirect. Therefore, it attempts to answer the question but is not completely direct.

---

## [56] The filing uses the word "retain" in two different contexts regarding this transaction. What are they, and could they be confused with each other?

**Expected answer:** Yes, easily confused: one usage says Ensign expects to retain substantial liquidity and financial flexibility (a financial-health statement); the other says Ensign does NOT expect to retain any ownership interest in the Ancillary Businesses (an ownership statement). The two are unrelated, but a careless reading could wrongly assume "retain" means the same thing both times.

*Type: multi_hop*

### Retrieval coverage

- Full coverage (ALL evidence found): NO
- Any coverage (OLD any()-based check): NO
- Per-quote ranks: [None, None]

### Retrieved chunks

**[1] Support for Caregivers**

Our focus will be on supporting local leaders, investing in clinical programs and giving caregivers what they need to keep delivering excellent care for residents and their families.

**[2] Limitation of Non-GAAP Measures**

A material limitation associated with the use of these measures as compared to the GAAP measures of net income and diluted earnings per share is that they may not be comparable with the calculation of net income and diluted earnings per share for other companies in the Company's industry.

**[3] Legacy Enhancement**

The reputation and legacy of our community-leading health care centers will not only be preserved by this transaction but enhanced as they continue their journey under the Ensign banner delivering exceptional care to Texans.

**[4] Risk Disclaimer**

They are not guarantees of future results and are subject to risks, uncertainties and assumptions that could cause actual results to materially and adversely differ from those expressed in any forward-looking statement.

**[5] Further Information**

For further information regarding why the Company believes that non-GAAP measures provide useful information to investors, the specific manner in which management uses these measures, and some of the limitations associated with the use of these measures, please refer to the Company's periodic filings with the Securities and Exchange Commission, including its Annual Report on Form 10-K and Quarterly Report on Form 10-Q.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer states that the provided excerpts do not contain the information needed to answer the question. This claim is supported because the excerpts provided address various topics such as support for caregivers, limitations of non-GAAP measures, legacy enhancement of health care centers, and risk disclaimers, but do not provide the specific information needed to answer any particular question. Therefore, the answer correctly reflects the contents of the excerpts.

### Other judge scores

- **Context Relevance:** 1/5 — None of the excerpts provided discuss the word 'retain' or its contextual meanings in relation to any transaction. The contents of the excerpts focus on other topics such as caregiver support, non-GAAP measures, healthcare legacy, and risk disclaimers, which are not relevant to the question about the contexts in which 'retain' is used and whether they could be confused.
- **Answer Relevance:** 5/5 — The answer clearly states that the necessary information about the contexts in which the word 'retain' is used is not available in the provided excerpts. This is directly relevant to the question, as it acknowledges the lack of information without attempting to provide an answer that would be speculative or inaccurate.

---

## [57] Would Ensign's 2027 annual guidance, issued in February 2027, already reflect the financial impact of the Cantex acquisition?

**Expected answer:** Likely not fully, or not at all - the guidance is expected in February 2027, before the Transaction's expected closing date of on or about March 1, 2027, so the acquisition would not yet have closed when the initial guidance is issued.

*Type: multi_hop*

### Retrieval coverage

- Full coverage (ALL evidence found): YES
- Any coverage (OLD any()-based check): YES
- Per-quote ranks: [1, 5]

### Retrieved chunks

**[1] Future Guidance**

Consistent with its standard practice, Ensign expects to issue its 2027 annual guidance in February 2027.

**[2] No Reconciliation Provided**

With respect to any forward-looking non-GAAP financial measures presented herein, the Company does not provide a reconciliation of such measures to the most directly comparable GAAP financial measures because the information necessary to reconcile such measures is not available without unreasonable efforts due to the inherent difficulty in forecasting the timing and amount of certain items that would impact the most directly comparable GAAP financial measures.

**[3] Transaction Timeline**

The proposed acquisition (the “Transaction”) is expected to close on or about March 1, 2027, subject to customary closing conditions and regulatory approvals.

**[4] Transaction Closing**

acquisition (the “Transaction”) is expected to close on or about March 1, 2027, subject to customary closing conditions and regulatory approvals.

**[5] Closing Timeline**

The parties expect the Transaction to close on or about March 1, 2027, subject to these conditions.

### Generated answer

The provided excerpts do not contain the information needed to answer this question.

**MISS: the system abstained even though full evidence was retrieved.**

### Groundedness

- New (per-claim min/mean): N/A (abstained)
- Old (holistic, superseded): 3/3 — The answer correctly states that the provided excerpts do not contain the information needed to answer a specific question. No unsupported claims are made, and this response accurately reflects the lack of relevant information in the excerpts.

### Other judge scores

- **Context Relevance:** 2/5 — The excerpts provided do not directly address whether Ensign's 2027 annual guidance, issued in February 2027, would reflect the financial impact of the Cantex acquisition. While the guidance is mentioned to be issued in February 2027, the excerpts discuss the timing of the acquisition closing in March 2027, which suggests that any financial impact from the acquisition would not be included in the guidance released prior to the closing. Thus, although related, the information does not help specifically answer the question about the guidance reflecting the acquisition's financial impact.
- **Answer Relevance:** 5/5 — The answer accurately indicates that the excerpts do not provide sufficient information to determine whether Ensign's 2027 annual guidance would reflect the financial impact of the Cantex acquisition. This response is direct and addresses the question by acknowledging the lack of relevant information.

---

## Summary

- Average Context Relevance: 3.63/5
- Average Answer Relevance: 4.72/5
- Average Groundedness (OLD, holistic, all 57 questions): 2.89/3
- Average Groundedness (NEW, per-claim min, 40 answered questions): 4.80/5
- Average Groundedness (NEW, per-claim mean, 40 answered questions): 4.86/5
- Abstained: 17/57
- Of those, MISSES (full evidence retrieved but the system abstained anyway): 7/17