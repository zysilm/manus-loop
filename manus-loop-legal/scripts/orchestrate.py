#!/usr/bin/env python3
"""
manus-loop: parallel multi-agent orchestrator

Spawns 4 focused Claude subagent calls (planner, knowledge, executor, reviewer)
via the Anthropic API, with file-based handoffs. Each subagent has only its own
system prompt — no cross-contamination of roles.

Usage:
    python orchestrate.py \\
        --task "Draft an executive summary of the Q3 strategy review" \\
        --context-files /path/to/source1.pdf,/path/to/notes.md \\
        --user-requirements "Audience is the board; 2 pages max; lead with the recommendation" \\
        --workspace /home/claude/manus-work/q3-summary \\
        --deliverable-type "executive-summary"

The --deliverable-type value is used to look up a reference file in references/.
If `references/<type>.md` exists, it's loaded. Otherwise meta-principles.md is used.
Drop new reference files into references/ to extend coverage — no code changes needed.

Requires ANTHROPIC_API_KEY in environment.
"""

import argparse
import base64
import concurrent.futures
import json
import os
import re
import sys
import time
from pathlib import Path

try:
    import anthropic
except ImportError:
    print("Installing anthropic SDK...", file=sys.stderr)
    os.system(f"{sys.executable} -m pip install --break-system-packages -q anthropic")
    import anthropic


SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
PROMPTS_DIR = SCRIPT_DIR / "prompts"
REFERENCES_DIR = SKILL_DIR / "references"
META_REFERENCE = "meta-principles.md"

# Model selection. Sonnet for planner/knowledge (fast, cheap, focused);
# Opus for executor/reviewer (best at writing and adversarial review).
PLANNER_MODEL = os.environ.get("MANUS_LOOP_PLANNER_MODEL", "claude-sonnet-4-6")
KNOWLEDGE_MODEL = os.environ.get("MANUS_LOOP_KNOWLEDGE_MODEL", "claude-sonnet-4-6")
EXECUTOR_MODEL = os.environ.get("MANUS_LOOP_EXECUTOR_MODEL", "claude-opus-4-7")
REVIEWER_MODEL = os.environ.get("MANUS_LOOP_REVIEWER_MODEL", "claude-opus-4-7")


def slugify(s: str) -> str:
    """Normalize a deliverable-type string into a filename stem."""
    s = s.strip().lower()
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"[^a-z0-9\-]", "", s)
    return s


def list_available_references() -> list[str]:
    """Return the deliverable types that have dedicated references."""
    if not REFERENCES_DIR.exists():
        return []
    return sorted(p.stem for p in REFERENCES_DIR.glob("*.md") if p.stem != META_REFERENCE.replace(".md", ""))


def log(msg, *, file=sys.stderr):
    """Timestamped log line."""
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] {msg}", file=file, flush=True)


def load_prompt(name: str) -> str:
    p = PROMPTS_DIR / f"{name}.txt"
    if not p.exists():
        raise FileNotFoundError(f"Prompt file missing: {p}")
    return p.read_text(encoding="utf-8")


def load_reference(deliverable_type: str) -> tuple[str, str]:
    """
    Return (reference_content, reference_filename_used).
    Tries to find references/<slugified-type>.md; falls back to meta-principles.md.
    """
    slug = slugify(deliverable_type) if deliverable_type else ""
    if slug:
        p = REFERENCES_DIR / f"{slug}.md"
        if p.exists():
            return p.read_text(encoding="utf-8"), p.name

    fallback = REFERENCES_DIR / META_REFERENCE
    if not fallback.exists():
        raise FileNotFoundError(f"Meta-principles reference missing: {fallback}")
    return fallback.read_text(encoding="utf-8"), fallback.name


def load_context_files(paths: list[str]) -> list[dict]:
    """Read context files; return list of content blocks for the messages API."""
    blocks = []
    for raw in paths:
        raw = raw.strip()
        if not raw:
            continue
        p = Path(raw)
        if not p.exists():
            log(f"WARNING: context file not found: {p}")
            continue
        suffix = p.suffix.lower()
        if suffix == ".pdf":
            data = base64.standard_b64encode(p.read_bytes()).decode("utf-8")
            blocks.append({
                "type": "document",
                "source": {"type": "base64", "media_type": "application/pdf", "data": data},
                "title": p.name,
            })
        elif suffix in (".png", ".jpg", ".jpeg", ".gif", ".webp"):
            data = base64.standard_b64encode(p.read_bytes()).decode("utf-8")
            mime = "image/" + ("jpeg" if suffix in (".jpg", ".jpeg") else suffix.lstrip("."))
            blocks.append({
                "type": "image",
                "source": {"type": "base64", "media_type": mime, "data": data},
            })
        else:
            # treat as text
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                text = p.read_text(encoding="utf-8", errors="replace")
            blocks.append({
                "type": "text",
                "text": f"<file name='{p.name}'>\n{text}\n</file>",
            })
    return blocks


def call_claude(*, model: str, system: str, user_blocks: list, max_tokens: int = 8192) -> str:
    """Single Claude API call. Returns the text response."""
    client = anthropic.Anthropic()
    resp = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user_blocks}],
    )
    # Concatenate text blocks
    parts = []
    for block in resp.content:
        if getattr(block, "type", None) == "text":
            parts.append(block.text)
    return "\n".join(parts)


def run_planner(*, task: str, user_requirements: str, context_blocks: list,
                deliverable_type_hint: str | None) -> str:
    system = load_prompt("planner")
    hint_block = ""
    if deliverable_type_hint:
        hint_block = f"\n\nUser-supplied deliverable type hint: {deliverable_type_hint}\n"

    user_msg = (
        f"<task>\n{task}\n</task>\n\n"
        f"<user_requirements>\n{user_requirements}\n</user_requirements>"
        f"{hint_block}\n\n"
        f"Produce plan.md per your system prompt."
    )
    blocks = context_blocks + [{"type": "text", "text": user_msg}]
    log(f"PLANNER → {PLANNER_MODEL}")
    return call_claude(model=PLANNER_MODEL, system=system, user_blocks=blocks, max_tokens=4096)


def run_knowledge(*, plan_md: str, deliverable_type: str) -> str:
    system = load_prompt("knowledge")
    reference, ref_filename = load_reference(deliverable_type)
    user_msg = (
        f"<plan_md>\n{plan_md}\n</plan_md>\n\n"
        f"<reference_file name='{ref_filename}' type='{deliverable_type}'>\n{reference}\n</reference_file>\n\n"
        f"Produce knowledge.md per your system prompt — filter the reference to only what applies to this plan."
    )
    log(f"KNOWLEDGE → {KNOWLEDGE_MODEL} (ref: {ref_filename})")
    return call_claude(
        model=KNOWLEDGE_MODEL, system=system,
        user_blocks=[{"type": "text", "text": user_msg}], max_tokens=4096,
    )


def run_executor(*, plan_md: str, knowledge_md: str, context_blocks: list,
                 user_requirements: str, round_num: int = 1,
                 prior_draft: str | None = None, review_md: str | None = None) -> str:
    system = load_prompt("executor")
    parts = [
        f"<plan_md>\n{plan_md}\n</plan_md>",
        f"<knowledge_md>\n{knowledge_md}\n</knowledge_md>",
        f"<user_requirements>\n{user_requirements}\n</user_requirements>",
    ]
    if round_num == 2 and prior_draft and review_md:
        parts.append(f"<prior_draft>\n{prior_draft}\n</prior_draft>")
        parts.append(f"<review_md>\n{review_md}\n</review_md>")
        parts.append("Round 2: apply all HIGH and MED severity fixes from review_md. Output the revised full document.")
    else:
        parts.append("Round 1: produce the full draft as Markdown.")
    user_msg = "\n\n".join(parts)
    blocks = context_blocks + [{"type": "text", "text": user_msg}]
    log(f"EXECUTOR round {round_num} → {EXECUTOR_MODEL}")
    return call_claude(model=EXECUTOR_MODEL, system=system, user_blocks=blocks, max_tokens=16384)


def run_reviewer(*, plan_md: str, knowledge_md: str, draft_md: str) -> str:
    system = load_prompt("reviewer")
    user_msg = (
        f"<plan_md>\n{plan_md}\n</plan_md>\n\n"
        f"<knowledge_md>\n{knowledge_md}\n</knowledge_md>\n\n"
        f"<draft_md>\n{draft_md}\n</draft_md>\n\n"
        f"Produce review.md per your system prompt — be adversarial, cite sections, propose concrete fixes."
    )
    log(f"REVIEWER → {REVIEWER_MODEL}")
    return call_claude(
        model=REVIEWER_MODEL, system=system,
        user_blocks=[{"type": "text", "text": user_msg}], max_tokens=8192,
    )


def update_todo(workspace: Path, phase_done: str, mode: str, deliverable_type: str, task: str):
    todo_path = workspace / "todo.md"
    phases = [
        ("triage", "Phase 0: triage"),
        ("plan", "Phase 1: plan.md"),
        ("knowledge", "Phase 2: knowledge.md"),
        ("draft", "Phase 3: draft.md"),
        ("review", "Phase 4: review.md"),
        ("final", "Phase 5: final.md"),
        ("deliver", "Phase 6: delivered"),
    ]
    done_index = {k: i for i, (k, _) in enumerate(phases)}.get(phase_done, -1)
    lines = [
        f"# Task: {task}",
        f"# Mode: B (multi-agent via API)",
        f"# Deliverable type: {deliverable_type}",
        "",
    ]
    for i, (key, label) in enumerate(phases):
        mark = "x" if i <= done_index else " "
        lines.append(f"- [{mark}] {label}")
    todo_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def detect_type_from_plan(plan_md: str) -> str:
    """
    Pull deliverable type from plan.md. Looks for the type descriptor under
    'Deliverable type' heading. Returns empty string if not detected — caller
    will fall back to meta-principles reference.
    """
    in_section = False
    for line in plan_md.splitlines():
        stripped = line.strip()
        if stripped.lower().startswith("## deliverable type"):
            in_section = True
            continue
        if in_section:
            if stripped.startswith("##"):
                break
            if stripped and not stripped.startswith("<"):
                # First non-empty, non-template-placeholder line in the section
                return stripped
    return ""


def main():
    ap = argparse.ArgumentParser(description="manus-loop multi-agent orchestrator")
    ap.add_argument("--task", required=True, help="One-line task description")
    ap.add_argument("--context-files", default="", help="Comma-separated paths to context files")
    ap.add_argument("--user-requirements", required=True, help="The user's specific requirements")
    ap.add_argument("--workspace", required=True, help="Working directory for intermediate + final files")
    ap.add_argument("--deliverable-type", default=None,
                    help="Free-form descriptor (e.g. 'research-report', 'design-document'). "
                         "Used to look up references/<type>.md; falls back to meta-principles.md if not found.")
    ap.add_argument("--skip-review", action="store_true",
                    help="Skip reviewer and round-2 executor (single-pass)")
    args = ap.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        log("ERROR: ANTHROPIC_API_KEY not set. Use Mode A (in-session) instead.")
        sys.exit(2)

    workspace = Path(args.workspace).resolve()
    workspace.mkdir(parents=True, exist_ok=True)

    context_paths = [p for p in args.context_files.split(",") if p.strip()]
    context_blocks = load_context_files(context_paths)
    log(f"Loaded {len(context_blocks)} context block(s) from {len(context_paths)} file path(s)")

    update_todo(workspace, "triage", "B", args.deliverable_type or "unknown", args.task)

    # Phase 1: planner. Run it first because it determines deliverable_type.
    plan_md = run_planner(
        task=args.task, user_requirements=args.user_requirements,
        context_blocks=context_blocks,
        deliverable_type_hint=args.deliverable_type,
    )
    (workspace / "plan.md").write_text(plan_md, encoding="utf-8")
    detected_type = args.deliverable_type or detect_type_from_plan(plan_md)
    log(f"plan.md written ({len(plan_md)} chars); deliverable_type={detected_type}")
    update_todo(workspace, "plan", "B", detected_type, args.task)

    # Phase 2: knowledge. Sequential after planner (needs plan content).
    knowledge_md = run_knowledge(plan_md=plan_md, deliverable_type=detected_type)
    (workspace / "knowledge.md").write_text(knowledge_md, encoding="utf-8")
    log(f"knowledge.md written ({len(knowledge_md)} chars)")
    update_todo(workspace, "knowledge", "B", detected_type, args.task)

    # Phase 3: executor round 1
    draft_md = run_executor(
        plan_md=plan_md, knowledge_md=knowledge_md, context_blocks=context_blocks,
        user_requirements=args.user_requirements, round_num=1,
    )
    (workspace / "draft.md").write_text(draft_md, encoding="utf-8")
    log(f"draft.md written ({len(draft_md)} chars)")
    update_todo(workspace, "draft", "B", detected_type, args.task)

    if args.skip_review:
        log("Skipping review per --skip-review")
        (workspace / "final.md").write_text(draft_md, encoding="utf-8")
        update_todo(workspace, "final", "B", detected_type, args.task)
        print(str(workspace / "final.md"))
        return

    # Phase 4: reviewer (parallel-safe with anything else if extended, but here sequential)
    review_md = run_reviewer(plan_md=plan_md, knowledge_md=knowledge_md, draft_md=draft_md)
    (workspace / "review.md").write_text(review_md, encoding="utf-8")
    log(f"review.md written ({len(review_md)} chars)")
    update_todo(workspace, "review", "B", detected_type, args.task)

    # Phase 5: executor round 2 (apply review)
    if "No issues found" in review_md and "[HIGH]" not in review_md and "[MED]" not in review_md:
        log("Review reports no significant issues; skipping round 2.")
        (workspace / "final.md").write_text(draft_md, encoding="utf-8")
    else:
        final_md = run_executor(
            plan_md=plan_md, knowledge_md=knowledge_md, context_blocks=context_blocks,
            user_requirements=args.user_requirements, round_num=2,
            prior_draft=draft_md, review_md=review_md,
        )
        (workspace / "final.md").write_text(final_md, encoding="utf-8")
        log(f"final.md written ({len(final_md)} chars)")
    update_todo(workspace, "final", "B", detected_type, args.task)

    # Print the path so the calling Claude (orchestrator) knows where to find the result
    print(str(workspace / "final.md"))


if __name__ == "__main__":
    main()
