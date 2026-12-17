---
title: "2026-05-16 — Operator correction: cross_project_target IS a new workspace_mode"
aliases:
  - "cross_project_target workspace mode implementation directive"
type: source-synthesis
domain: devops
status: synthesized
layer: 1
confidence: authoritative
maturity: seed
created: 2026-05-16
updated: 2026-05-16
sources:
  - id: operator-correction-2026-05-16-cross-project-target-new-mode
    type: directive
    file: raw/notes/2026-05-16-operator-correction-cross-project-target-is-new-mode-do-not-minimize.md
    description: "Operator directive clarifying that cross_project_target is a new 4th workspace mode, not a bug or naming error. Documents the 4 modes and implementation plan for tools/assistant.py."
    ingested: 2026-05-16
tags:
  [workspace-mode, assistant-py, infrastructure, operator-directive, root-ghostproxy, cross-project-target, augmentation-not-rewrite]
related:
  - [[wiki/domains/devops/concept-dual-ccd-cache-partitioning-9900x.md]]
  - [[wiki/domains/learnings/lesson-specific-done-when.md]]
---

# Synthesis — cross_project_target: the 4th workspace mode

## Summary

The `cross_project_target` workspace mode is a **new, intentional mode** in the OpenClaw/assistant system, not a naming error or placeholder. It extends the existing three modes (`shared`, `worktree`, `own-workspace`) to support AI workers that operate on a DIFFERENT project than the second-brain itself.

## The Four Workspace Modes

| Mode | Workspace dir | Operating root | Use case |
|------|---------------|----------------|----------|
| `shared` | `~/.openclaw/agents/<n>/workspace/` | `PROJECT_ROOT` (same project) | Live observable work on second-brain |
| `worktree` | `~/.openclaw/agents/<n>/worktree/` (git worktree branch) | the worktree dir | Long autonomous runs on second-brain |
| `own-workspace` | `~/.openclaw/agents/<n>/own-workspace/` (clone) | the clone | Remote/sandboxed second-brain work |
| **`cross_project_target`** (NEW) | `~/.openclaw/agents/<n>/workspace/` (isolated empty) | `profile.target_project` — a DIFFERENT REPO | Worker fixing cross-project targets (e.g., root-ghostproxy) |

## The Gap in Existing Infrastructure

The existing three modes all operate **within** or **as a clone of** `PROJECT_ROOT` (the second-brain at `~/devops-solutions-information-hub`). None of them can target a DIFFERENT project.

The `cross_project_target` mode solves this by:
- Setting `operating_root` to `profile.target_project` (e.g., `~/root-ghostproxy/`)
- Keeping the workspace dir isolated under `~/.openclaw/agents/<name>/workspace/`
- Never touching or removing the target project (safety constraint)
- Using the target project's existing git repository (not cloning it)

## Implementation Plan (surgical edits to tools/assistant.py)

Per operator doctrine "augment-not-rewrite", the changes are surgical:

1. **`WORKSPACE_MODES` dict** (line 104) — add 4th entry with git_isolation:false
2. **`compute_workspace_path(name, mode)`** (line 181) — handle cross_project_target → same pattern as shared
3. **`compute_operating_root(mode, profile)`** (line 194) — extend signature to pass profile; cross_project_target reads `profile.target_project`
4. **System-prompt construction** (line 407+) — render `target_project` as operating root for cross_project_target
5. **`ensure_workspace(name, mode, dry_run)`** (line 206) — for cross_project_target, create isolated workspace dir AND verify target_project exists
6. **Uninstall path** (line 1947) — cross_project_target must NOT remove target_project

## Why Not "shared"?

Minimizing path (rename to `shared`) would pass validation but tools would target `PROJECT_ROOT` instead of `target_project` → worker writes to second-brain instead of root-ghostproxy → wrong shape entirely.

Substantive path (implement the new mode) → tools target `target_project` → worker writes fixes to the right place.

## Status (as of 2026-05-16)

- Logged verbatim
- Investigation phase complete
- Implementation (tools/assistant.py edits) in progress

## Key Insights

- **New mode is intentional, not accidental** — operator authored `workspace_mode: cross_project_target` intentionally for root-ghostproxy work
- **Safety constraint: never remove target project** — cross_project_target workspace is isolated; target project is sacred
- **Surgical edits only** — per operator doctrine, augment existing structure rather than rewrite
- **Pattern: target_project as operating root** — differs from shared/worktree/own-workspace which target PROJECT_ROOT

## Related

- [[2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite.md]] — augmentation-not-rewrite doctrine
- [[2026-05-16-operator-directive-why-rgp-not-working-on-200-plus-epics-tasks.md]] — context: RGP not working on epics

## Relationships

- PRODUCED_BY: 2026-05-16-operator-correction-cross-project-target-is-new-mode-do-not-minimize.md
- RELATES_TO: [[wiki/domains/devops/execution-modes-and-end-conditions.md]]
- RELATES_TO: [[wiki/domains/learnings/lesson-specific-done-when.md]]
- RELATES_TO: [[wiki/domains/learnings/lesson-epic-readiness-sparse-children.md]]
- RELATES_TO: [[wiki/config/methodology.yaml]]
