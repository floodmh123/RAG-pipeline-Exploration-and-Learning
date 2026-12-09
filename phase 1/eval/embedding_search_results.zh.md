# Embedding检索结果（中文翻译版）

> 本文件是 `embedding_search_results.md` 的中文翻译版，手工翻译，仅供阅读参考。
> 原始英文文件是程序自动生成的报告（每次重跑脚本都会覆盖），作为"证据是否真实存在于文档中"的依据——
> 所以每条检索结果**保留原始英文引用**（这是从SEC文件里逐字摘出的句子），并在下方附上中文翻译。

索引基于122个chunk构建而成（来自 `data/processed/ensg_chunks.json`）

---

## [1] Ensign同意为收购Cantex旗下设施支付的总收购价是多少？
*(What is the aggregate purchase price Ensign agreed to pay for the Cantex facilities?)*

**期望答案：** 约10.6亿美元 *(Approximately $1.06 billion)*

*类型：事实查找题（lookup） | 前5检索结果是否命中证据：是*

检索到的chunk：

1. **Purchase Agreement（购买协议）** — "Ensign entered into an Asset Purchase and Sale Agreement (the "Purchase Agreement"), through which certain of our subsidiaries agreed to acquire the real estate and certain related assets of Cantex."
   → Ensign签署了一份《资产购买及出售协议》（简称"购买协议"），公司旗下若干子公司据此同意收购Cantex的房地产及相关资产。

2. **Press Release Announcement（新闻稿公告）** — "=== EXHIBIT 99.1 PRESS RELEASE === EX-99.1 2 pressrelease-cantex.htm EX-99.1 Document The Ensign Group Announces Agreement to Acquire 38 Texas Skilled Nursing Facilities and Certain Ancillary Business"
   → （附件99.1新闻稿文档标题）The Ensign Group宣布达成协议，收购38家德州专业护理机构及部分附属业务。

3. **Transaction Details（交易详情）** — "Nearly 50-Year Cantex Legacy Entrusted to Ensign Affiliates  The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier marke[ts]"
   → 近50年历史的Cantex遗产交由Ensign关联公司接手。此次交易是一项战略性收购，预计将新增38家专业护理机构，共4,538张持证床位，位于优质市场……

4. **Purchase Agreement Details（购买协议细节）** — "Item 8.01. Other Events. On December 8, 2026, the Company, through certain subsidiaries including subsidiaries of Standard Bearer Healthcare REIT, Inc. ("Standard Bearer"), Ensign's captive real estat[e...]"
   → 第8.01项·其他事项。2026年12月8日，公司通过包括Standard Bearer Healthcare REIT, Inc.（简称"Standard Bearer"，Ensign旗下专属房地产投资信托）在内的若干子公司……

5. **Cash Availability（现金可用情况）** — "Ensign currently has over $1.0 billion in combined cash and availability on its amended Credit Facility as of September 30, 2026."
   → 截至2026年9月30日，Ensign目前在现金及其修订后信贷额度下合计拥有超过10亿美元的可用资金。

---

## [2] 这38家被收购的机构总共包含多少张持证床位？
*(How many licensed beds do the 38 acquired facilities comprise in total?)*

**期望答案：** 4,538张持证床位 *(4,538 licensed beds)*

*类型：事实查找题（lookup） | 前5检索结果是否命中证据：是*

检索到的chunk：

1. **Facilities Information（设施信息）** — "The Facilities comprise an aggregate of 4,538 licensed beds, and the Company believes that the acquisition of the Facilities will add a strategic, premier portfolio distinguished by a strong track rec[ord...]"
   → 这些设施总计包含4,538张持证床位，公司认为收购这些设施将增添一个具有优秀业绩记录的战略性优质资产组合……

2. **Strategic Acquisition（战略性收购）** — "The Transaction is a strategic acquisition expected to add 38 skilled nursing facilities with 4,538 licensed beds located in premier markets."
   → 此次交易是一项战略性收购，预计将新增38家专业护理机构，共4,538张持证床位，位于优质市场。

3. **Occupancy and Growth（入住率与增长）** — "With 78.7% occupancy and a 28.5% skilled mix, these facilities are well positioned to grow census and serve higher-acuity patients as we plan to apply Ensign's proven clinical and operational practice[s...]"
   → 这些设施目前入住率为78.7%，专业护理占比为28.5%，具备良好条件来提升入住人数并服务更高护理需求的患者，因为我们计划引入Ensign行之有效的临床和运营实践……

4. **Transaction Details（交易详情）** — 同第[1]题第3条
   → 同上（近50年历史的Cantex遗产……）

5. **Portfolio Overview（资产组合概览）** — "As of today, Ensign's growing portfolio consists of 418 healthcare operations, 34 of which also include senior living operations, across 18 states."
   → 截至目前，Ensign不断增长的资产组合包含418家医疗机构，分布在18个州，其中34家同时包含养老业务。

---

## [3] Ensign从Truist银行获得的过桥贷款（Bridge Facility）额度是多少，用于资助此次交易？
*(How much is the Bridge Facility Ensign secured from Truist Bank to help fund the transaction?)*

**期望答案：** 最高6亿美元 *(Up to $600 million)*

*类型：事实查找题（lookup） | 前5检索结果是否命中证据：是*

检索到的chunk：

1. **Financing Arrangements（融资安排）** — "Financing Arrangements Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings, i[ncluding...]"
   → （融资安排）Ensign预计将通过手头现金、现有循环信贷额度下的可用借款能力，以及新增债务融资等组合方式为本次交易提供资金……

2. **Funding Sources（资金来源）** — "The Transaction is expected to be funded using a combination of cash on hand, available borrowing capacity under Ensign's existing revolving credit facility, and new debt financings."
   → 此次交易预计将通过手头现金、Ensign现有循环信贷额度下的可用借款能力以及新增债务融资的组合方式提供资金。

3. **Funding Expectations（资金预期）** — "Ensign expects to fund the Transaction using a combination of cash on hand, available borrowing capacity under its existing revolving credit facility, and new debt financings."
   → Ensign预计将通过手头现金、现有循环信贷额度下的可用借款能力以及新增债务融资的组合方式为本次交易提供资金。

4. **Funding for Transaction（交易资金安排）** — "The Bridge Facility will be available to the Company to finance, together with other sources of funds, the Transaction and related fees and expenses on or prior to the Closing pursuant to the Purchase[...]"
   → 根据购买协议，过桥贷款将在交割日或之前，与其他资金来源一并，用于为本次交易及相关费用提供资金……

5. **Bridge Facility Terms（过桥贷款条款）** — "The terms of the Bridge Facility, including the applicable interest rates, representations and warranties, covenants and events of default, are substantially consistent with those of the Company's exi[sting facility...]"
   → 过桥贷款的条款——包括适用利率、陈述与保证、契约条款及违约事件——与公司现有信贷安排基本一致。

---

## [4] Cantex收购交易是否已经完成交割？
*(Has the Cantex acquisition already closed?)* — **陷阱题**

**期望答案：** 没有——协议已签署，但预计将于2027年3月1日前后完成交割，截至本文件提交时尚未发生。
*(No - the agreement has been signed, but closing is expected on or about March 1, 2027, which had not occurred as of this filing.)*

*类型：陷阱题（trap，容易被误导出错的题目） | 前5检索结果是否命中证据：否*

检索到的chunk：

1. **Purchase Agreement（购买协议）** — 同第[1]题第1条
2. **Transaction Details（交易详情）** — 同第[1]题第3条
3. **Ancillary Operations（附属业务运营）** — "These ancillary businesses are not material to Cantex's operations currently."
   → 这些附属业务目前对Cantex的整体运营而言并不重大。
4. **Press Release Announcement（新闻稿公告）** — 同第[1]题第2条
5. **Deleveraging Expectations（去杠杆预期）** — "This calculation includes Transaction-related debt, but excludes Cantex's adjusted EBITDA contribution, which is expected to drive meaningful deleveraging as the acquired operations are reflected in c[onsolidated results...]"
   → 该计算包含了与本次交易相关的债务，但不包括Cantex调整后EBITDA的贡献——随着被收购业务逐步并入合并报表，预计将带来显著的去杠杆效果……

**⚠️ 这道题就是前文讨论里反复提到的"漏题"之一**：检索结果全是交易概览类内容，没有一条明确说出"尚未完成交割、预计2027年3月才完成"这句关键话。

---

## [5] 哪些机构担任本次交易的财务顾问？
*(Which firms are serving as financial advisors on this transaction?)*

**期望答案：** Truist Securities 和 Citi Global Markets Inc.

*类型：事实查找题（lookup） | 前5检索结果是否命中证据：是*

检索到的chunk：

1. **Financial Advisors（财务顾问）** — "Advisors Truist Securities and Citi Global Markets Inc. are serving as financial advisors."
   → （顾问）Truist Securities 和 Citi Global Markets Inc. 担任本次交易的财务顾问。

2. **Financing Arrangements（融资安排）** — 同第[3]题第1条

3. **Transaction Structure（交易结构）** — "In connection with the Transaction, the Company expects that its affiliated operating subsidiaries will lease the real estate from subsidiaries of Standard Bearer and assume the operations of the Faci[lities...]"
   → 围绕本次交易，公司预计其关联运营子公司将从Standard Bearer旗下子公司租赁该房地产，并接手相关设施的运营……

4. **Company Signature（公司签署栏）** — "THE ENSIGN GROUP, INC. Dated: December 9, 2026 /s/ Chad A. Keetch Chad A. Keetch Chief Investment Officer"
   → THE ENSIGN GROUP, INC. 签署日期：2026年12月9日　/签名/ Chad A. Keetch，首席投资官

5. **Funding Expectations（资金预期）** — 同第[3]题第3条

---

## [6] Ensign预计在交割时的净债务与调整后EBITDA比率是多少？
*(What net debt to adjusted EBITDA ratio does Ensign expect to have at closing?)*

**期望答案：** 约1.2倍 *(Approximately 1.2x)*

*类型：事实查找题（lookup） | 前5检索结果是否命中证据：是*

检索到的chunk：

1. **Post-Transaction Outlook（交易后展望）** — "Following the Transaction, Ensign expects to maintain a strong balance sheet, with net debt to adjusted EBITDA** of approximately 1.2x at closing."
   → 交易完成后，Ensign预计将维持稳健的资产负债表，交割时净债务与调整后EBITDA比率约为1.2倍。

2. **Balance Sheet Expectations（资产负债表预期）** — 与上条几乎相同
   → （同上）

3. **Balance Sheet Expectations（资产负债表预期，另一处）** — "Ensign expects to continue to maintain a strong balance sheet following the acquisition with net debt to adjusted EBITDA** of approximately 1.2x at closing, leaving ample liquidity to fund future grow[th...]"
   → 收购完成后，Ensign预计将继续维持稳健的资产负债表，交割时净债务与调整后EBITDA比率约为1.2倍，并留有充足的流动性以支持未来增长……

4. **Funding Sources（资金来源）** — 同第[3]题第2条

5. **Cash Availability（现金可用情况）** — 同第[1]题第5条

---

## [7] 被收购设施目前的入住率和专业护理占比各是多少？
*(What occupancy rate and skilled mix do the acquired facilities currently have?)*

**期望答案：** 入住率78.7%，专业护理占比28.5% *(78.7% occupancy and a 28.5% skilled mix)*

*类型：事实查找题（lookup） | 前5检索结果是否命中证据：是*

检索到的chunk：

1. **Occupancy and Growth（入住率与增长）** — 同第[2]题第3条
2. **Facilities Information（设施信息）** — 同第[2]题第1条
3. **Revenue Expectations（收入预期）** — "Subject to closing, the acquired facilities are expected to contribute more than $1 billion of cumulative revenue from the anticipated acquisition date through 2028 and be accretive to net income and[...]"
   → 若交割完成，预计被收购设施从收购之日起至2028年将累计贡献超过10亿美元的收入，并对净利润……产生增益作用。
4. **Strategic Acquisition（战略性收购）** — 同第[2]题第2条
5. **Acquisition Strategy（收购战略）** — "Mr. Port reaffirmed that Ensign is actively seeking opportunities to acquire real estate and to lease both well-performing and struggling skilled nursing, senior living and other healthcare related bu[sinesses...]"
   → Port先生重申，Ensign正在积极寻求收购房地产的机会，并计划租赁经营良好及经营困难的专业护理、养老及其他医疗相关业务……

---

## [8] Ensign目前拥有多少处房地产物业？Cantex交易完成后将拥有多少处？
*(How many real estate properties does Ensign currently own, and how many will it own once the Cantex deal closes?)*

**期望答案：** 目前189处；交割后227处。 *(189 properties currently; 227 properties after closing.)*

*类型：综合推理题（synthesis，需结合文档中不同位置的多条信息才能得出完整答案） | 前5检索结果是否命中证据：是*

检索到的chunk：

1. **Purchase Agreement（购买协议）** — 同第[1]题第1条
2. **Press Release Announcement（新闻稿公告）** — 同第[1]题第2条
3. **Transaction Details（交易详情）** — 同第[1]题第3条
4. **Cantex Partner Statement（Cantex合伙人声明）** — "Peter A. Longo, Managing Partner of Cantex, noted, "We've spent many years carefully building the premier post-acute portfolio in Texas and could not be more honored to join hands with Ensign in this[...]"
   → Cantex董事总经理Peter A. Longo表示："多年来我们一直精心打造德州首屈一指的急性后期护理资产组合，能与Ensign携手合作，我们深感荣幸……"
5. **Real Estate Acquisition（房地产收购）** — "Standard Bearer Healthcare REIT, Inc., Ensign's captive REIT, will acquire the associated real estate, and once closing occurs, Ensign's owned real estate portfolio will increase to 227 properties nat[ionwide.]"
   → Standard Bearer Healthcare REIT, Inc.（Ensign旗下专属房地产投资信托）将收购相关房地产，交割完成后，Ensign名下的房地产资产组合将增至227处，分布于全国各地。

**说明：** 这道题要求的是两个数字（189和227），上面第5条只包含交割后的"227"这个数字——"189"（当前数字）应该是来自文档中的另一句话，这道题被判定"命中"是因为至少一条关键证据（227）出现在了前5结果里，但完整回答需要文档里另一处单独出现的"189"。这正是"综合推理题"的难点：答案分散在不同句子里，不是靠一句话就能回答完的。

---

## [9] Ensign是否会保留本次收购所含附属业务的所有权？
*(Will Ensign retain ownership of the ancillary businesses included in this acquisition?)* — **陷阱题**

**期望答案：** 不会——Ensign预计将把这些附属业务转让/出售给第三方，不预期保留任何所有权权益。
*(No - Ensign expects to assign/sell these ancillary businesses to third parties and does not expect to retain any ownership interest in them.)*

*类型：陷阱题（trap） | 前5检索结果是否命中证据：否*

检索到的chunk：

1. **Regulation FD Disclosure（Regulation FD披露）** — "Item 7.01. Regulation FD Disclosure. On December 9, 2026, The Ensign Group, Inc. ("Ensign" or the "Company") issued a press release announcing the execution of the Purchase Agreement (as defined below[...]"
   → 第7.01项·Regulation FD披露。2026年12月9日，The Ensign Group, Inc.（"Ensign"或"公司"）发布新闻稿，宣布已签署《购买协议》（定义见下文）……

2. **Specific Risks（具体风险）** — "These risks and uncertainties relate to Ensign's business, its industry and its common stock and include: the risk that the Transaction does not close on the anticipated timeline or at all; the risk t[hat...]"
   → 这些风险和不确定性涉及Ensign的业务、所处行业及普通股，包括：交易未能按预期时间完成甚至根本未能完成的风险；……的风险

3. **Liquidity and Flexibility（流动性与灵活性）** — "Ensign expects to retain substantial liquidity and financial flexibility following closing, positioning the Company to continue pursuing strategic growth opportunities."
   → Ensign预计交割后将保留充足的流动性和财务灵活性，使公司能够继续寻求战略增长机会。

4. **Real Estate Acquisition（房地产收购）** — 同第[8]题第5条

5. **Broader Business Risks（更广泛的业务风险）** — "Additionally, Ensign's business, its industry and its common stock continue to be impacted by: reduced prices and reimbursement rates for its services; its ability to acquire, develop, manage or impro[ve...]"
   → 此外，Ensign的业务、所处行业及普通股还持续受到以下因素影响：服务价格及报销费率的下降；公司收购、开发、管理或改善……的能力

**⚠️ 另一道"漏题"**：注意第3条里出现了"Ensign expects to retain substantial liquidity"（保留充足的流动性）——这里的"retain"（保留）指的是"流动性"，不是"附属业务的所有权"，但字面上出现了和问题高度相似的词（retain），这正是之前讨论里提到的"语义/字面相似但答非所问"的典型案例。

---

## [10] 根据新闻稿，谁是Ensign的首席执行官（CEO）？
*(Who is Ensign's Chief Executive Officer, according to the press release?)*

**期望答案：** Barry Port

*类型：事实查找题（lookup） | 前5检索结果是否命中证据：否*

检索到的chunk：

1. **Additional Information（补充信息）** — "More information about Ensign is available at http://www.ensigngroup.net."
   → 关于Ensign的更多信息可访问 http://www.ensigngroup.net 查阅。

2. **Contact Information（联系方式）** — "Contact Information The Ensign Group, Inc., (949) 487-9500, ir@ensignservices.net SOURCE: The Ensign Group, Inc."
   → （联系方式）The Ensign Group, Inc.，电话 (949) 487-9500，邮箱 ir@ensignservices.net　来源：The Ensign Group, Inc.

3. **Regulation FD Disclosure（Regulation FD披露）** — 同第[9]题第1条

4. **Registrant Information（注册人信息）** — "The Ensign Group, Inc. (Exact name of registrant as specified in its charter) Delaware 001-33757 33-0861263 (State or other jurisdiction of incorporation) (Commission File Number) (IRS Employer Identi[fication Number)...]"
   → The Ensign Group, Inc.（注册人章程中载明的确切名称）　特拉华州　001-33757　33-0861263（注册地州或其他司法管辖区）（委员会文件编号）（美国国税局雇主识别号……）

5. **Investor Presentation（投资者演示文稿）** — "An investor presentation with additional details about the Transaction is available on the Investor Relations section of Ensign's website at investor.ensigngroup.net."
   → 关于本次交易的更多细节，可在Ensign网站投资者关系板块查阅投资者演示文稿，网址为 investor.ensigngroup.net。

**⚠️ 这是最典型的"漏题"**：前5个结果全是"联系方式""补充信息""投资者演示文稿"这类和Ensign公司**主题相关**但**跟CEO是谁完全无关**的内容。真正含有"Barry Port, Chief Executive Officer"这句话的chunk，根本没有进入前5——这正是我们讨论里说的"embedding只会找主题相似，不会找答案本身"的典型例子。

---

## 总结

10道题中有 **7道** 的证据出现在了embedding检索的前5个结果里。
*(7/10 questions had their source evidence in the top-5 embedding results.)*

漏掉的3道题（[4]、[9]、[10]）都不是巧合——它们的共同点是：检索结果都"主题对、但答案所在的具体那句话不在前5"。这也是整个Phase 1讨论的核心发现，详见 `README.md` 里的"Findings"和"Candidate directions for Phase 2"两节。
