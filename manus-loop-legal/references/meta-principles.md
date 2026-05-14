# Meta-Principles for Structured Deliverables

The universal patterns that apply across substantive document types. This is the default reference when no domain-specific reference exists for the current deliverable type.

If a domain-specific reference exists in this skill's `references/` directory (added by the user or a sibling specialization skill), the knowledge subagent should prefer that. This file is the fallback and the foundation — sibling references inherit and extend these principles rather than replacing them.

---

## 1. Audience comes first

Before any structural decision, identify:

- **Who reads this?** Decision-maker, peer, subordinate, external party, future-you, regulator, public, multiple of the above
- **What do they need to do or know after reading?**
- **What background can they be assumed to have?**
- **How much time will they spend?**

These answers shape everything downstream — depth, jargon level, ordering (lead with the answer for time-pressed readers; lead with context for unfamiliar topics), what to put in the body vs an appendix.

If the user didn't tell you the audience, either ask or pick a default and **state the assumption** in the delivery message.

---

## 2. Target structure, not source structure

When the user gives you source material (an uploaded document, prior conversation, raw notes), it's tempting to mirror that source's structure in the output. This is almost always wrong.

The output should follow the **target document type's** conventions, not the source's. A long research dump compressed into a one-page summary is not "the dump with sections shortened" — it's a one-page document with its own structure (typically lead with the answer, then key evidence, then ask). A meeting transcript turned into a memo is not the transcript paraphrased — it's a memo with its own structure (header, TL;DR, analysis, recommendation, next steps).

The planner subagent's job is to identify the target structure. The reviewer's job is to catch source-mirror failures.

---

## 3. Tables where prose repeats itself

Any time the content involves parallel structure — the same fields repeating across items — use a table.

Triggers:

- Comparison of 2+ options across the same dimensions
- Schedule (when X, who Y, what Z)
- Budget or fee breakdown
- Parameter or configuration set
- Risk register
- Action items with owners
- Roles & responsibilities matrix
- Data values referenced from elsewhere
- Timeline of events

Rule of thumb: if you write "A is X, B is Y, C is Z" three or more times in a row, that's a table.

The reviewer specifically checks: did the executor render each tabular zone as an actual table, or did it lapse into prose?

---

## 4. Placeholders, not invention

For any field the user did not explicitly specify, use a placeholder. Never invent. Common temptations:

- Effective dates / start dates / signing dates
- Specific budget numbers, prices, fees
- Team member names or sizes
- Vendor names
- Performance numbers / SLAs
- Customer names or counts
- Statistics not in the source material
- Quotes from real people
- Geographic specifics (countries, regions)
- Version numbers

Placeholder forms:

- `____` for short blanks
- `[TBD]` for whole values
- `[TBD: <what specifically is missing>]` to make the gap searchable
- `[Pending <event>]` when the value will become known later
- `~X (±Y)` for estimates with explicit uncertainty
- `[<placeholder description>]` for descriptive blanks

The non-overstepping principle: **silence from the user is not authorization to decide.**

---

## 5. Hedge calibrated to evidence

Confidence in claims should match the strength of evidence. Two failure modes:

- **Underhedging**: stating contested or thinly-supported claims as facts
- **Overhedging**: hedging settled facts so the reader can't tell what you actually believe

Spectrum to deploy:

| Evidence strength | Language |
|---|---|
| Multiple strong independent sources | "X" (no hedge) or "It is well-established that X" |
| Strong evidence with minor caveats | "X (subject to Y)" or "Available data strongly suggest X" |
| Preponderance of evidence | "Likely X" / "Most evidence points to X" |
| Mixed or partial evidence | "Possible X" / "Evidence is consistent with X but doesn't establish it" |
| Contested or thin | "Some sources suggest X; others disagree" / "It is unclear whether X" |
| Speculation | "We hypothesize X" / "It is conceivable that X" (used sparingly) |

In an executive summary or TL;DR, lean toward the less hedged form — readers want the conclusion. Save nuance for the body.

---

## 6. Non-overstepping discipline

The drafter must not silently make decisions for the user. If the user said "build a proposal" but didn't say "pick the vendor", the proposal must not invent a vendor.

Categories where overstepping is most common:

- Picking specific numbers (amounts, percentages, dates, counts)
- Picking specific parties (vendors, team members, jurisdictions)
- Picking specific approaches when the user asked you to outline alternatives
- Adding scope the user didn't request ("while I'm at it, I'll also cover...")
- Adding recommendations when the user only asked for analysis
- Adding boilerplate (disclaimers, indemnification, liability caps) that imply legal/regulatory framing the user didn't request

The knowledge subagent maintains a non-overstepping list per task. The reviewer audits whether the draft violated any item on it.

---

## 7. Calculation discipline

For any quantitative content:

- **Show derivation** for non-obvious numbers — the reader should be able to reproduce
- **Use consistent units** throughout; if you switch (e.g., monthly vs annual), label clearly
- **Round in display only**, not in intermediate steps
- **Verify totals** (sums, percentages-to-100%)
- **State assumptions** that go into projections — "growth rate of X%, sourced from Y"
- **Distinguish point estimates from ranges** — when uncertainty is real, show it
- **Cross-check** — if a number appears in two places, they must agree

The reviewer subagent independently re-derives every numeric value from the user's inputs. Mismatches are HIGH severity.

---

## 8. Working language consistency

A document should be in one working language and use it consistently:

- Section headers, table headers, body text, signature lines (if any), and placeholders should all be in the same language
- Don't mix scripts mid-sentence unless the source term genuinely has no native equivalent
- Match the user's language: if the conversation has been in language X, output in language X unless the user specifies otherwise
- Match the formality register the user is using — a casual ask gets a less stiff document; a formal ask gets a formal document

Mid-document language drift is a reviewer-flagged failure.

---

## 9. Universal failure modes

Patterns that appear across all document types, all worth checking explicitly in the review phase:

1. **Buried lead** — the most important thing is in paragraph 7, not paragraph 1
2. **Mirroring source structure** — output follows the source's organization instead of the target's
3. **Invented values** — drafter filled in a number, date, name, or quote the user never provided
4. **Prose where table required** — parallel content rendered as repetitive prose
5. **Missing hedge on contested claim** — stated as fact what should be qualified
6. **Excessive hedge in summary** — buried the conclusion under qualifications when the reader needed a direct answer
7. **Audience mismatch** — depth, jargon, or framing wrong for who the reader is
8. **Calculation error** — totals don't match, percentages don't sum, units shifted silently
9. **Working language drift** — language or register shifted between sections
10. **Scope creep** — drafter added content the user didn't request to look thorough
11. **Generic boilerplate** — sentences that could appear in any document on this topic, adding no information
12. **Repetition** — same point made multiple times in slightly different words; readers notice
13. **Dangling references** — "as discussed above" / "see Section X" where the referenced thing doesn't exist or got cut
14. **Stale facts** — values restated from the source that the source itself flags as approximate or pending

---

## 10. When this file isn't enough

If the current task is in a domain with strong conventions that aren't captured here (legal, medical, academic, government, etc.), and no domain-specific reference exists in `references/`, the knowledge subagent should:

1. Apply these meta-principles as a baseline
2. Note in `knowledge.md` which domain-specific conventions are missing and would normally apply
3. The drafter proceeds with the meta-principle baseline
4. The reviewer flags any remaining domain-specific gaps for the user

For recurring domain needs, the user should add a domain reference file to `references/` (or install a sibling specialization skill like `manus-loop-legal`). The next run will use it.
