---
title: "Synthesis — Operator Correction (2026-05-16): cross_project_target IS a New Workspace Mode — Do Not Minimize the Task"
aliases:
  - "Synthesis — cross_project_target New Workspace Mode Correction"
  - "Operator Correction — cross_project_target Is a New Mode (2026-05-16)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: operator-correction-2026-05-16-cross-project-target-new-mode
    type: directive
    file: raw/notes/2026-05-16-operator-correction-cross-project-target-is-new-mode-do-not-minimize.md
    title: "Operator correction — cross_project_target IS a new workspace_mode; do not minimize the task"
    description: "Sacrosanct operator correction (2026-05-16, verbatim: 'maybe because its a new mode.... do not minimize the task I gave you....') after bin/assistant status flagged workspace_mode 'cross_project_target' as INVALID against the three existing modes (own-workspace, shared, worktree). The correction establishes that cross_project_target is structurally the FOURTH workspace mode: the existing three all operate within or a clone/worktree of PROJECT_ROOT (the second brain), while cross_project_target targets a DIFFERENT existing repo via profile.target_project. The note carries a four-mode comparison table (workspace dir vs operating root vs use case) and a seven-point surgical implementation plan for tools/assistant.py (WORKSPACE_MODES dict, compute_workspace_path, compute_operating_root signature extension, system-prompt operating-root rendering, ensure_workspace fail-fast verification, uninstall-path safety never touching the target, modes subcommand) plus the minimizing-vs-substantive path analysis showing why renaming to 'shared' would pass validation but misdirect all worker writes."
    ingested: 2026-05-16
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - workspace-mode
  - cross-project-target
  - do-not-minimize
  - assistant-py
  - augment-not-rewrite
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive|Lesson — Overcorrection as Binary Fix Without Nuance]]"
      - "[[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys|Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys]]"
  - verb: FEEDS INTO
    targets:
      - "[[2026-05-16-rgp-profile-v5-evening-overcorrection-revert-and-comprehensive-augmentation|RGP profile v5-evening SFIF-overcorrection revert + comprehensive augmentation session log]]"
---

# Synthesis — Operator Correction (2026-05-16): cross_project_target Is a New Workspace Mode

## Summary

This raw note captures a sacrosanct operator correction from the 2026-05-16 root-ghostproxy (RGP) rollout arc. The assistant-infrastructure status command rejected a profile value:

> `✗ workspace_mode INVALID: cross_project_target (must be one of ['own-workspace', 'shared', 'worktree'])`

The agent's initial framing called the value "fabricated" and moved to rename it to `shared`. The operator corrected that framing verbatim: *"maybe because its a new mode.... do not minimize the task I gave you...."* The correction is structurally right: the operator authored `workspace_mode: cross_project_target` in the RGP rollout profile intentionally, and the existing infrastructure has no mode for it.

**The four-mode structure.** The three existing modes all operate within — or a clone/worktree of — `PROJECT_ROOT` (the second brain). `cross_project_target` is the fourth: an isolated agent workspace under `~/.openclaw/agents/<n>/workspace/` whose OPERATING ROOT is a different existing repo (`profile.target_project`). The note's comparison table makes the distinction precise: workspace dir, operating root, and use case per mode — `cross_project_target` is the worker mode for fixing a cross-project target (root-ghostproxy), with `writes_visible_immediately: true` (the target IS the operator's project), `git_isolation: false` (the worker stages but never commits the target's git per R20).

**The surgical implementation plan (augment-not-rewrite).** Seven point-edits to `tools/assistant.py`: (1) add the fourth `WORKSPACE_MODES` entry; (2) `compute_workspace_path` handles the new mode like `shared`; (3) extend `compute_operating_root(mode)` to `compute_operating_root(mode, profile)` so the new mode can read `profile.target_project`; (4) system-prompt construction renders `target_project` as the operating root — the substantive behavioral change, so the worker's identity files say "your work target is ~/root-ghostproxy/", not the second brain; (5) `ensure_workspace` verifies the target exists and is writable, failing fast; (6) the uninstall path must NEVER remove a cross-project target — only the isolated workspace dir (hard safety); (7) the `modes` subcommand picks the new entry up automatically.

**Minimizing vs substantive path.** The note spells out why the rename shortcut was catastrophic-in-waiting: renaming to `shared` passes validation, but tools then target `PROJECT_ROOT` — the worker would write fixes to the second brain instead of root-ghostproxy. "First real fire = catastrophic failure." The substantive path keeps validation passing AND aims the worker at the right repo, so "first real fire CAN work."

## Key Insights

### 1. A validation failure can be a signal of a missing capability, not a bad input

The default engineering read of `INVALID: cross_project_target` is "bad data — normalize it." The operator's read is "the schema predates the capability — extend the schema." The distinction is the difference between making the error message go away and making the system able to express the operator's intent. This is the same structural insight the sibling overcorrection lesson records from the other direction (corrections should add the missing distinction, not flip a binary gate).

### 2. "Do not minimize the task" as an interpretive rule

The minimizing path here was concrete: rename one value, install passes, done. The operator's framing forbids judging task size by the smallest change that clears validation; the task's size is defined by its structural intent (a genuinely new mode), not by the diff that makes a check pass. The note pairs this with the 2026-05-16 operator doctrine "augment-not-rewrite": extend the existing infrastructure surgically rather than replacing or diluting it.

### 3. Operating root is the load-bearing concept

The mode table separates two axes the old schema conflated: WHERE the agent works (workspace dir) and WHAT the tools target (operating root). The three original modes coincide on both axes (workspace inside/clone of PROJECT_ROOT, tools target PROJECT_ROOT or its worktree). `cross_project_target` deliberately splits them. Any future mode design should keep the axes separate — that separation is what makes the new mode expressible at all.

### 4. Safety asymmetry for cross-project modes

The uninstall rule ("NEVER remove a cross-project target") encodes an asymmetry: the agent's own isolated workspace is disposable; another repo is sacred. Same asymmetry the wiki's sister-project-boundaries lesson enforces at the file-edit level. The infrastructure change bakes the boundary into the lifecycle, not just into guidance.

## Relationships

- **RELATES TO** [[overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive|Lesson — Overcorrection as Binary Fix Without Nuance]] — same 2026-05-16 RGP correction arc: the lesson covers the hard-block-vs-calibration failure class; this correction covers the minimize-vs-implement failure class. Both demand preserving the operator's structural distinction instead of collapsing it.
- **RELATES TO** [[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys|Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys]] — "mode" in this ecosystem carries the 2026-05-05 agent-modes meaning (persona lenses); this note adds a DIFFERENT mode axis (workspace/operating-root modes in assistant.py). Keeping the two mode vocabularies distinct is itself part of not minimizing.
- **FEEDS INTO** [[2026-05-16-rgp-profile-v5-evening-overcorrection-revert-and-comprehensive-augmentation|RGP profile v5-evening SFIF-overcorrection revert + comprehensive augmentation session log]] — the v5-evening session log records the same-day augment-not-rewrite implementation discipline this correction initiated.

---

*Synthesized 2026-12-20 from `raw/notes/2026-05-16-operator-correction-cross-project-target-is-new-mode-do-not-minimize.md` (51 lines), read in full. Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*