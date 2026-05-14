# Chinese Legal Contract Drafting — Reference

Domain conventions for drafting Chinese-language contracts, supplemental agreements, leases, NDAs, employment agreements, sales contracts, and similar formal legal documents. The knowledge subagent should filter this file to extract only rules that apply to the current task.

This file is structured by **rule category**, not by contract type — the same defensive language applies across contract types, and the knowledge subagent does the per-task selection.

---

## 1. Mandatory structural elements

### 1.1 For all contracts (including supplements)

- **Title (标题)** — centered, bold, identifies the document type. E.g., 《XX设备租赁补充合同》或《XX服务协议补充协议》. For a supplemental contract, the title must contain "补充" or "补充协议".
- **Contract ID (合同编号)** — for supplemental contracts, conventional format is `<原合同编号>-补<序号>` or `<原编号>-补字第____号`, right-aligned under title.
- **Party block (双方信息)** — for each party, list in this order: name and role (甲方/乙方, 出租方/承租方, etc.), 住所 (registered address), 统一社会信用代码 (unified social credit code), 法定代表人 (legal representative). Don't change the order.
- **Recitals (鉴于条款 / 引言)** — short paragraph reciting the original contract (ID, signing date, subject matter), stating the parties' agreement to amend, citing 民法典 if relevant. Standard phrasing: "鉴于甲乙双方已签订《XXX合同》（合同编号：XXX，以下简称'原合同'）... 现因[原因]，经友好协商，订立本补充合同。"
- **Numbered articles (条款)** — each prefixed with 第X条 followed by title. Sub-items use 1.1, 1.2 or (a) (b) (c).
- **Signature block (签字盖章页)** — separated by "（以下无正文）" line. Two columns, one per party: company name, 法定代表人/授权代表签字, 盖章, 签署日期, 签署地点 (optional).

### 1.2 For supplemental contracts (补充合同) specifically — STRICT order

**The first substantive article MUST be "原合同效力及补充关系" (effect of original contract and supplemental relationship).** This is not optional. It establishes:
1. The supplemental contract is part of the original
2. Both have equal legal force
3. Where they conflict, the supplemental prevails
4. Matters not addressed in the supplemental continue under the original

Skipping this clause or burying it in "其他事项" is a STRUCTURAL FAILURE. Many AI drafters do this; reviewer must catch it.

After Article 1 (效力关系), the typical supplemental contract structure is:
- 第二条 — substantive change #1 (e.g., new leased object)
- 第三条 — substantive change #2 (e.g., rent adjustment)
- 第四条 — substantive change #3 (e.g., term extension)
- ...
- Penultimate article — 违约责任 references or new terms
- Last article — 生效及文本 (effective date, number of copies, governing language)

### 1.3 For leases (租赁合同)

Required articles (at minimum): 租赁标的, 租赁期限, 租金及支付方式, 押金/保证金, 用途, 双方权利义务, 维修保养, 转租, 违约责任, 争议解决, 合同生效及文本.

---

## 2. Tabular zones (must render as tables, not prose)

Any time the document contains parallel data that would be tedious to compare in prose, use a table. Common cases:

### 2.1 Rent / fee schedule
Always a table when there are 2+ leased objects or 2+ time periods. Columns:
| 租赁标的 | 面积 | 单价 | 月租金 | 年租金 | 备注 |

For multi-period (调整期内 vs 调整期后) schedules, use one table per period or add a 时段 column.

### 2.2 Term / date schedule
When multiple objects have different start/end dates, use a table:
| 租赁标的 | 起租日 | 原约定届满日 | 延长/调整后届满日 |

### 2.3 Party comparison
For any 甲方 vs 乙方 obligation comparison, two-column table.

### 2.4 Payment schedule
When payment is split across multiple dates/milestones, table with 期次 / 时间节点 / 金额 / 备注.

**Rule of thumb:** if you find yourself writing "A is X, B is Y, C is Z" three times in a row, that's a table.

---

## 3. Placeholder rules — never invent these values

When the user has not explicitly provided a value, USE A PLACEHOLDER, do not invent. Standard placeholder formats:

| Field type | Placeholder |
|---|---|
| Date | `____年____月____日` |
| Amount (RMB) | `人民币____元（大写：______元整）` or `¥______` |
| Area (sqm) | `____平方米` |
| Party name (when missing) | `____________________` |
| Address | `_____________________________` |
| ID/credit code | `_____________________` |
| Bank account | `______________________` |
| Phone | `____________` |
| Email | `____________________` |
| Percentage / rate | `____%` |

### Common fields drafters wrongly invent

These are routinely fabricated by single-pass AI drafters. Always check whether the user actually provided them:

- **Effective date of supplemental contract** — usually the user does NOT specify. Use 自双方签字盖章之日起生效 (effective on signing) and leave the actual signing date blank.
- **Effective date of new lease objects** — almost never specified. Use placeholder or "自交付确认书签署之日起计租".
- **Deposit amounts for newly added objects** — almost never specified. Use "由双方另行协商确认" not a number.
- **Deposit amounts in original contracts** — refer back to the original contract's terms, don't restate a number.
- **Default interest rates** — don't invent (e.g., "千分之三/日"). Either copy from original contract or leave blank.
- **Penalty amounts** — same.
- **Signing location** — usually blank in supplements.

---

## 4. Hedging language library (defensive 兜底条款)

Insert these where applicable. They protect against drafting errors and future disputes.

### 4.1 Effect-of-original clauses (mandatory for supplemental contracts)

- "本补充合同系原合同的补充文件，与原合同具有同等法律效力。"
- "本补充合同与原合同约定不一致的，以本补充合同约定为准；本补充合同未作约定的事项，仍按原合同约定执行。"
- "除本补充合同明确调整的事项外，双方在原合同项下的权利义务不因本补充合同的签订而变更或免除。"

Use at least the first two; the third is recommended.

### 4.2 Discrepancy hedges (for any numeric or factual data restated from original)

- "如原合同、交付确认文件或双方确认的实测面积与本合同约定的面积不一致的，按双方最终书面确认的面积据实结算。"
- "如原合同文本、交付日期或双方另行确认的日期与本合同约定的日期不一致的，以双方最终书面确认的日期为准。"
- "双方另有书面约定的，从其约定。"

Apply when restating ANY value from the original (area, date, ID, amount) — protects against transcription errors.

### 4.3 Open-issue clauses

- "本合同未尽事宜，由双方另行协商解决，达成的补充约定与本合同具有同等法律效力。"
- "因本合同新增[标的]的[事项]，如需进一步明确的，由双方另行协商并签署书面文件。"

Use when introducing new objects/items that may need further detail later.

### 4.4 Delivery confirmation mechanism (for additions of new physical assets)

When the supplement adds a new physical leased object (warehouse, parking lot, equipment), include:
- "甲乙双方可在实际交付时另行签署《[新标的]交付确认书》，载明交付日期、水电表读数、设施设备状况及其他需要确认的事项。该确认书作为本合同附件，与本合同具有同等法律效力。"

This is an important practical mechanism that AI drafters often miss.

### 4.5 Tax and invoicing hedge

- "本合同约定的金额均为不含税金额。如乙方要求甲方开具增值税发票或依法需缴纳相关税费的，税费承担、开票安排及其他税务事项按原合同关于税费的约定执行。"

---

## 5. Non-overstepping list — drafter must NOT silently decide these

For each item, the knowledge subagent should flag it for the executor to use placeholder or "由双方协商" language. The user did not authorize the drafter to fix these values.

Common items:
- **Deposit amounts** for newly added objects (unless user explicitly stated)
- **Interest/penalty rates** if not in user's requirements or original contract
- **Effective dates** if not explicitly stated
- **Specific signing dates** (always blank)
- **Specific signing locations** (usually blank)
- **Specific bank accounts** for new payment routing (unless user gave it)
- **Liquidated damages amounts** for new obligations (unless user gave it)
- **Force majeure scope** beyond what original contract has
- **Governing law** different from original (don't switch jurisdictions)
- **Dispute resolution forum** different from original

When the user explicitly states a value for one of these, of course use it. The rule is: silence is not authorization to invent.

---

## 6. Calculation rules

### 6.1 Monthly rent
`monthly_rent = area_sqm × rate_per_sqm_per_month`

### 6.2 Annual rent
`annual_rent = monthly_rent × 12`

### 6.3 Rounding
Two decimal places for amounts (元.角分). Don't round in intermediate steps; round only the final displayed value.

### 6.4 Total area
When aggregating across multiple leased objects, show the breakdown:
`标的一[面积]㎡ + 标的二[面积]㎡ + 标的三[面积]㎡ = 合计[面积]㎡`

### 6.5 Cross-check
Every numeric value the executor produces should be verifiable from the user's stated inputs. If the executor adds a number not derivable from inputs, that's overstepping.

---

## 7. Common AI drafting failure modes (reviewer should specifically check)

1. **Mirroring source structure** — drafter copies the original lease's 18-article structure into a supplemental contract instead of using the supplemental's 6-10 article convention.
2. **Inventing the deposit** — drafter adds "乙方应支付保证金人民币X元" with a number the user never mentioned.
3. **Inventing the effective date** — drafter writes "本合同自2026年X月X日起生效" with a specific date the user never specified.
4. **Prose where table required** — drafter writes rent breakdown as paragraphs instead of a table.
5. **Skipping effect-of-original clause** — drafter goes straight to substantive changes without establishing the supplemental relationship.
6. **Burying critical clauses** — drafter puts effect-of-original under "其他事项" or at the end instead of as Article 1.
7. **Missing tax hedge** — drafter writes amounts without specifying tax-inclusive vs not.
8. **Missing discrepancy hedge** — drafter restates areas/dates from original without "以双方最终书面确认为准" backup.
9. **Mixing languages** — drafter writes some sections in English/pinyin in a Chinese contract.
10. **Wrong invocation of 民法典** — drafter cites 合同法 (废止 in 2021); should cite 民法典 (in force since 2021).

---

## 8. Working language

For Chinese legal contracts: everything in 简体中文, including:
- Article numbers (第一条, not Article 1)
- Table headers (面积, not "Area")
- Signature block labels (法定代表人, not "Legal Representative")
- Placeholder formats (use 中文格式 ____年__月__日, not __/__/____)
- Number formatting (人民币伍万元整, not USD-style)
- Punctuation (full-width 。，；：（） not half-width)

Mixed-language drafts are a HIGH severity defect.

---

## 9. Legal citations

- Cite 《中华人民共和国民法典》 not 合同法 (which was repealed 2021-01-01)
- Cite specific articles only when there's a specific provision being invoked
- General recitals: "根据《中华人民共和国民法典》及相关法律法规之规定" is the standard form
- For real estate: also 《城市房地产管理法》 if applicable
- For employment: 《劳动合同法》
- For consumer transactions: 《消费者权益保护法》

---

## 10. Closing block (合同尾部)

Standard sequence:
1. 本合同未尽事宜 clause (if not already covered)
2. 本合同附件 clause (附件作为本合同不可分割的一部分)
3. 本合同生效条件 (自双方签字盖章之日起生效)
4. 本合同份数 (一式X份，甲方执X份，乙方执X份)
5. "（以下无正文，为签署页）" separator line
6. Two-column signature block
7. Date and location fields (blank for signing)
