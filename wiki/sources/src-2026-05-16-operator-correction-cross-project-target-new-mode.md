---
title: "2026-05-16 — Operator correction: cross_project_target IS a new workspace_mode; do not minimize the task"
type: source-synthesis
domain: log
status: synthesized
confidence: high
created: 2026-05-16
updated: 2026-12-15
sources:
  - id: operator-correction-2026-05-16-cross-project-target-new-mode
    type: raw-note
    file: raw/notes/2026-05-16-operator-correction-cross-project-target-is-new-mode-do-not-minimize.md
tags:
  - operator-correction
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - workspace-mode
  - cross-project-target
  - do-not-minimize
  - assistant-py
  - infrastructure-gap
  - "2026-05-16"
---

# Synthesis: 2026-05-16 Operator Correction — cross_project_target IS a New workspace_mode

## Key Insights

- **Structural 4th mode**: `cross_project_target` is not a rename of `shared`; it is a genuinely new workspace_mode that targets a DIFFERENT REPO (`profile.target_project`) instead of `PROJECT_ROOT`.
- **Safety-critical implementation**: Wrongly mapping it to `shared` would cause tools to target the second-brain (`~/devops-solutions-information-hub`) instead of the actual target (`~/root-ghostproxy/`), leading to catastrophic failure on first real write.
- **Surgical augmentation mandate**: Per operator doctrine 2026-05-16, add `cross_project_target` via SURGICAL EDITS to `tools/assistant.py`, NOT a rewrite — augment-not-rewrite.

## Summary

Operator correction (2026-05-16) clarifies that `workspace_mode: cross_project_target` in `.assistant/root-ghostproxy-rollout.yaml` is INTENTIONAL and structurally the 4th workspace_mode, not a bug or misconfiguration. The existing three modes (`shared` / `worktree` / `own-workspace`) all operate within OR a clone/worktree of `PROJECT_ROOT` (`~/devops-solutions-information-hub`). `cross_project_target` is distinct: it targets a DIFFERENT existing project (`profile.target_project`), currently `~/root-ghostproxy/`. Implementing this requires surgical edits to `tools/assistant.py` (6 locations: `WORKSPACE_MODES` dict, `compute_workspace_path`, `compute_operating_root`, system-prompt construction, `ensure_workspace`, uninstall path) to render `target_project` as the operating root for this mode.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | 2026-05-16 — Operator correction: cross_project_target IS a new workspace_mode; do not minimize the task · sacrosanct verbatim |
> | Type | raw-note |
> | Ingested | 2026-05-16 |
> | Domain | log |
> | Key claim | cross_project_target is the 4th workspace_mode; implement via surgical edits to tools/assistant.py |

## Workspace_mode Matrix

| Mode | Workspace dir | Operating root | Use case |
|------|---------------|----------------|----------|
| `shared` | `~/.openclaw/agents/<n>/workspace/` | `PROJECT_ROOT` (same project) | Live observable work on second-brain |
| `worktree` | `~/.openclaw/agents/<n>/worktree/` (git worktree branch) | the worktree dir | Long autonomous runs on second-brain |
| `own-workspace` | `~/.openclaw/agents/<n>/own-workspace/` (clone) | the clone | Remote / sandboxed second-brain work |
| **`cross_project_target`** (NEW) | `~/.openclaw/agents/<n>/workspace/` (isolated empty) | `profile.target_project` — A DIFFERENT REPO | Worker fixing a cross-project target (root-ghostproxy) |

## Implementation Plan (surgical edits to `tools/assistant.py`)

### 1. `WORKSPACE_MODES` dict (line ~104)

Add 4th entry with description, `writes_visible_immediately: true`, `git_isolation: false`.

### 2. `compute_workspace_path(name, mode)` (line ~181)

Handle `cross_project_target` → returns `~/.openclaw/agents/<name>/workspace/` (same pattern as `shared`).

### 3. `compute_operating_root(mode)` (line ~194)

Extend signature to `(mode, profile)` so `cross_project_target` can read `profile.target_project`. Update the 0 current callers (used inside system-prompt construction only).

### 4. System-prompt construction (lines ~407, ~418, ~453, ~455-457)

Render `target_project` as operating root for `cross_project_target` (instead of always-PROJECT_ROOT). This is the SUBSTANTIVE behavioral change: the agent's IDENTITY.md / BOOTSTRAP.md must say "your work target is `~/root-ghostproxy/`", not the second-brain.

### 5. `ensure_workspace(name, mode, dry_run)` (line ~206)

For `cross_project_target`, same as `shared` (create isolated workspace dir) PLUS verify `target_project` exists + is writable (fail fast if not).

### 6. Uninstall path (line ~1947)

`cross_project_target` SHOULD NOT touch `target_project` (same as `shared`); only remove the isolated workspace dir. Hard safety: NEVER remove a cross-project target.

### 7. `modes` subcommand (lines ~3457-3466)

`cross_project_target` appears automatically once added to `WORKSPACE_MODES` dict.

## Why This Matters (Operator Concern)

> "do not minimize the task I gave you"

**Minimizing path**: rename to `shared` → install passes validation but tools target `PROJECT_ROOT` instead of `target_project` → worker tries to write fixes to the second-brain instead of root-ghostproxy → wrong shape entirely → first real fire = catastrophic failure.

**Substantive path**: implement the new mode in `tools/assistant.py` → install passes validation with `cross_project_target` → workspace dir is isolated under `~/.openclaw/` → tools target `~/root-ghostproxy/` (per `profile.target_project`) → worker writes fixes to the right place → first real fire CAN work.

## Status

Logged. Implementation pending.

## Forward Chain

- [[root-ghostproxy-rollout]] → [[cross_project_target-mode]]
- [[assistant-py]] → [[augment-not-rewrite]]
- [[sacrosanct-R20-holds]] → [[target-project-protected]]

## Relationships

- [[workspace-mode-cross_project_target]]
- [[assistant-py-surgical-edits]]
- [[cross-project-target-safety]]

## Implementation Status

**Recorded status (2026-05-16)**: "Logged. Implementing tools/assistant.py edits next."

**Note for future review**: Verify implementation completed per the 7 surgical-edit checklist; if not, surface blockers.
