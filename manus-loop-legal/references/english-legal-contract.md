# English Legal Contract Drafting — Reference

Domain conventions for English-language contracts and amendments. The knowledge subagent filters this for task-specific rules.

---

## 1. Mandatory structural elements

### 1.1 For all contracts

- **Title** — centered, identifies type (e.g., "AMENDMENT NO. 1 TO LEASE AGREEMENT")
- **Parties block (Preamble)** — "This Agreement is entered into as of [Date], by and between [Party A], a [entity type] organized under the laws of [jurisdiction], with its principal place of business at [address] ('Party A'), and [Party B] ..."
- **Recitals** — "WHEREAS" clauses establishing background. End with "NOW, THEREFORE, in consideration of the mutual covenants ... the parties agree as follows:"
- **Definitions section** (Section 1) for any non-trivial contract — defines capitalized terms
- **Numbered sections and subsections** (1.1, 1.2, etc.)
- **Signature block** — execution date, party name, signatory name, signatory title, by-line

### 1.2 For amendments

The first substantive section must be a **"Reference to Original Agreement"** clause:
1. Identifies the original agreement (date, parties, title)
2. States the amendment is part of and supplements the original
3. Establishes conflict resolution (this amendment prevails on inconsistencies)
4. Preserves un-amended provisions

Skipping this is a STRUCTURAL FAILURE.

### 1.3 For NDAs

Required: definition of Confidential Information, permitted uses, exclusions, term/survival, return-or-destroy, remedies (injunctive relief), governing law, signature.

---

## 2. Tabular zones

Use tables for:
- Fee/rent schedules across multiple periods or items
- Term schedules with multiple effective dates
- Deliverables lists with milestones
- Party A vs Party B obligation comparisons
- Pricing tiers, SLA tiers, license tiers

---

## 3. Placeholder rules

Use brackets, not blanks:

| Field | Format |
|---|---|
| Date | `[__________, 20__]` or `[Date]` |
| Amount | `$[_______]` or `[Amount in USD]` |
| Party name | `[Party Name]` |
| Address | `[Street Address, City, State ZIP]` |
| Bank account | `[Account Number]` |
| Percentage | `[__]%` |

Never invent: effective dates, payment amounts not specified, governing law jurisdictions, dispute forums, signing locations.

---

## 4. Hedging language library

### 4.1 Effect-of-original (mandatory in amendments)

- "Except as expressly modified by this Amendment, all terms and conditions of the Original Agreement remain in full force and effect."
- "In the event of any conflict between this Amendment and the Original Agreement, this Amendment shall control."
- "This Amendment is incorporated into and forms a part of the Original Agreement."

### 4.2 Entire-agreement clause

"This Agreement, together with [list of attached exhibits], constitutes the entire agreement between the parties with respect to the subject matter hereof and supersedes all prior and contemporaneous agreements, whether oral or written."

### 4.3 Severability

"If any provision of this Agreement is held to be invalid or unenforceable, the remaining provisions shall continue in full force and effect."

### 4.4 No-waiver

"No failure or delay by either party in exercising any right under this Agreement shall operate as a waiver of that right."

### 4.5 Discrepancy hedge

"In the event of any inconsistency between the figures stated in this Agreement and the parties' subsequent written confirmation, the subsequent written confirmation shall control."

---

## 5. Non-overstepping list

Do not silently decide:
- Effective date if not specified
- Deposit amounts not in user requirements
- Late payment interest rates
- Liquidated damages amounts
- Governing law jurisdiction (always require user input)
- Dispute resolution forum (arbitration vs litigation, venue)
- Indemnification scope and caps
- Limitation-of-liability caps
- Insurance requirements (coverage amounts)
- Signing location
- Signatory names if not specified

---

## 6. Common AI drafting failure modes

1. Mirroring the original contract's structure when an amendment should be lean (2-6 sections, not 20)
2. Inventing dollar amounts not given by the user
3. Adding boilerplate the user didn't ask for (force majeure, IP assignment) — only add if relevant
4. Wrong governing law (defaulting to Delaware/New York/California without user input)
5. Mixing US and UK English conventions in one document
6. Inventing arbitration rules (AAA vs JAMS vs ICC) — user choice
7. Adding "time is of the essence" boilerplate when not warranted
8. Using outdated "WHEREAS" recitals as substantive obligations (recitals aren't binding — actual obligations belong in operative sections)

---

## 7. Working language

- US English unless user specifies otherwise
- Capitalize defined terms consistently after definition
- Use "shall" for obligations, "may" for permissions, "will" for future facts
- Numbers under 10 as words; 10+ as numerals; always numerals for amounts/dates/percentages
- Avoid Latin where plain English works (use "before" not "prior to" unless legalistic precision needed)
- One sentence per clause where possible
