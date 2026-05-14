# manus-loop

Multi-stage drafting workflow skills for Claude, inspired by the [Manus AI agent](https://manus.im).

## What's a manus-loop?

Manus is an AI agent product that produces notably better long-form deliverables than single-pass Claude. After [its system prompt leaked in March 2025](https://github.com/jujumilk3/leaked-system-prompts/blob/main/manus_20250310.md), the architectural advantage turned out to be procedural rather than intellectual: Manus enforces a **Plan → Knowledge → Draft** loop with file-based handoffs between phases instead of doing everything in one pass. (Manus itself runs on Claude Sonnet, so the model is the same — only the orchestration differs.)

These skills replicate that pattern as portable Claude skills, with a few additions over Manus:

- A **Reviewer subagent** — Manus only has Planner + Knowledge + Executor; an adversarial review pass catches inventions and overstepping the original loop misses
- **True parallel multi-agent** via the Anthropic API — Manus simulates multi-agent inside a single LLM; these skills can spawn real subprocess Claude instances with role isolation
- **Extensible references** — drop a `<deliverable-type>.md` into `references/` and the orchestrator picks it up automatically

## Skills in this repo

### `manus-loop` — general workflow

The core skill. Domain-agnostic. Triggers for any substantial structured deliverable where multi-pass drafting pays off: research reports, white papers, business plans, proposals, internal memos, policy documents, technical specifications, design documents, RFCs, long-form articles, book chapters, analytical pieces.

- 9 files, ~1,000 lines
- 1 reference: `meta-principles.md` — universal patterns (tables, placeholders, hedging, calculations, audience fit, 14 common failure modes)
- Falls back to meta-principles when no domain-specific reference matches the deliverable type

### `manus-loop-legal` — legal specialization

Sibling skill, same workflow, heavy legal-document conventions on top. Triggers for contracts, supplemental agreements, leases, NDAs, employment agreements, legal memos, opinion letters — especially Chinese-language work where structural conventions are strict.

- 11 files, ~1,300 lines
- 3 references:
  - `meta-principles.md` (inherited from base)
  - `chinese-legal-contract.md` — 228 lines covering required clause ordering, tabular zones, placeholder formats, defensive language library (兜底语句), non-overstepping list, calculation rules, and 10 common AI drafting failure modes
  - `english-legal-contract.md` — equivalent for English contracts and amendments

## Installation

Each skill is packaged as a `.skill` file (a zip archive — see [Releases](../../releases) or build from source).

**Claude.ai (web / desktop / mobile):**
Settings → Skills → Upload → pick the `.skill` file.

**Claude Code:**
```bash
git clone https://github.com/zysilm/manus-loop.git
cp -r manus-loop/manus-loop ~/.claude/skills/
cp -r manus-loop/manus-loop-legal ~/.claude/skills/
```

Install only the skills you need. The general `manus-loop` is recommended for most users; install `manus-loop-legal` only if you work with legal documents.

## Two execution modes

Both skills support two modes:

**Mode A — in-session sequential (default).** A single Claude session plays all four roles (planner, knowledge, executor, reviewer) in turn, with file-based handoffs. No setup beyond installing the skill.

**Mode B — parallel multi-agent via API.** Real Claude subprocess calls, one per role, each with only its own focused system prompt. Faster on long documents and more rigorous because there's no role contamination.

Enable Mode B by setting an API key:
```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

The skill auto-detects and uses Mode B when available; otherwise it falls back to Mode A.

## Architecture

Both skills share identical scaffolding — only the `references/` content and `SKILL.md` description differ:

```
skill/
├── SKILL.md                    # description + trigger conditions + workflow phases
├── scripts/
│   ├── orchestrate.py          # Mode B multi-agent orchestrator (~350 lines)
│   └── prompts/
│       ├── planner.txt         # planner subagent system prompt
│       ├── knowledge.txt       # knowledge subagent system prompt
│       ├── executor.txt        # executor subagent system prompt
│       └── reviewer.txt        # reviewer subagent system prompt
├── references/
│   └── <type>.md               # domain knowledge files
└── assets/
    ├── todo-template.md
    └── plan-template.md
```

The workflow runs through six phases, with each phase writing a file the next phase reads:

```
todo.md  →  plan.md  →  knowledge.md  →  draft.md  →  review.md  →  final.<ext>
   0          1              2              3            4             5
triage      Plan        Knowledge       Draft       Review        Refine
```

File-based handoff is what enforces the phase separation — that's the trick.

## Adding a new domain specialization

To create a new variant (e.g., `manus-loop-medical` for clinical reports, `manus-loop-academic` for research papers):

1. Copy `manus-loop/` as the starting point
2. Add domain-specific reference file(s) to `references/<deliverable-type>.md`
3. Adjust `SKILL.md` description to match the new trigger scope
4. Keep `scripts/` and `assets/` unchanged — they're truly domain-agnostic

PRs welcome.

## Credits

- Architectural pattern from [Manus AI](https://manus.im)
- Manus's [leaked March 2025 system prompt](https://github.com/jujumilk3/leaked-system-prompts/blob/main/manus_20250310.md) made the pattern concrete enough to replicate
- The Reviewer phase and parallel API orchestration are additions on top of the original Manus design

## License

MIT
