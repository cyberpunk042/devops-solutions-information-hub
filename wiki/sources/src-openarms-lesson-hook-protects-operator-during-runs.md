---
title: "The Pre-Write Hook Prevents Operator-Claude from Racing the Running Agent on Backlog Files"
aliases:
  - "OpenArms lesson — pre-write hook operator race protection"
type: source-synthesis
domain: learnings
status: synthesized
confidence: high
created: 2026-12-18
updated: 2026-12-18
maturity: seed
sources:
  - id: openarms-lesson-hook-protects-operator-during-runs
    type: article
    file: raw/articles/openarms-lesson-hook-protects-operator-during-runs.md
    description: "OpenArms lesson (129 lines, 2026-04-15) — during an active `pnpm openarms agent run`, the pre-bash.sh and pre-write.sh hooks block operator-Claude writes to task files, epic files, _index.md, and .openarms/ state from ANY context; evidence from multi-task run bwhmsotkr (T118→T119→T120) where T121 pre-spec and index edits were blocked; includes a safe/unsafe surface table for concurrent editing and the corrective workflow."
tags: [openarms, hooks, operator-claude, race-conditions, defense-in-depth, methodology, harness, multi-task-run, backlog, enforcement]
---

# The Pre-Write Hook Prevents Operator-Claude from Racing the Running Agent on Backlog Files

## Summary

This OpenArms lesson (dated 2026-04-15) records a defense-in-depth discovery: while a `pnpm openarms agent run` is in flight, the methodology hooks `scripts/methodology/hooks/pre-bash.sh` and `pre-write.sh` block writes to task files, epic files, `_index.md`, and `.openarms/` state from ANY context — including operator-Claude, which the author had been mentally treating as "free to edit anything during runs" just because it is a separate process from the running agent. The evidence is concrete: during multi-task run `bwhmsotkr` (T118 → T119 → T120 under `--tasks 3 --filter E013`), the operator attempted to write the T121 task spec and edit `wiki/backlog/tasks/_index.md`, and both were blocked with "BLOCKED: Task/epic frontmatter is managed by the harness. Use /stage-complete to advance stages and /task-done to complete tasks." The race being prevented is real: the harness writes task frontmatter, epic frontmatter, `_index.md`, `task-history.json`, and `.openarms/state/` on stage transitions and task completion, so a concurrent operator edit would be silently overwritten (or would silently overwrite harness state), potentially leaving the backlog internally inconsistent. The lesson catalogues which surfaces are unsafe during a run (everything under `wiki/backlog/` and `.openarms/`), which are safe (lesson files, logs, methodology scripts, CLAUDE.md/AGENTS.md), and which are conditional ("maybe" surfaces like `wiki/domains/architecture/` and `src/**` where the running agent's current stage may also write), distills a rule of thumb — anything the harness or agent might write during the active stage is unsafe for operator-Claude; when unsure, wait — and prescribes a corrective workflow: read code, refine lessons, write logs, or draft next-task specs in scratch files until the run exits cleanly. Notably, lesson and log files were NOT blocked (they don't affect harness state), and the author flags the most concerning hypothesis: earlier "wait, did the harness overwrite my edit?" moments may have been the same silent-overwrite failure mode before the E014 hook work tightened protection — meaning the hook firing is a good sign, not an annoyance.

## Key Insights

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | Source | OpenArms lesson, 2026-04-15, domain `learnings` |
> | Evidence | Run `bwhmsotkr` (2026-04-14 evening): T118+T119+T120, `--tasks 3 --filter E013` |
> | Blocked ops | Write T121 task spec; edit `_index.md` — both by `pre-write.sh` |
> | Block message | "Task/epic frontmatter is managed by the harness." |
> | Enforcement | `pre-bash.sh` + `pre-write.sh` hooks (E014 methodology work) |

> [!tip] The distilled rule
> During an active `agent run`, operator-Claude READS but does NOT WRITE to the backlog. Lessons (`wiki/domains/learnings/`), logs (`wiki/log/`), scratch drafts, and code reading are fine. Anything in `wiki/backlog/` or `.openarms/` waits until the run completes. "The hook will catch you, but better not to need it."

- **Process separation does not imply write safety.** The author's error model was that a separate operator context is inherently free to edit during runs; the hook corrected this at the file-write layer. Two of the four habitual "wait-time productivity" operations (pre-spec the next tasks; edit the index) were backlog writes and were blocked — the other two (read/observe; update lesson files) remain safe.

- **The failure mode being prevented is silent, not loud.** Without the hook, concurrent edits produce lost updates in either direction depending on timing, or a backlog left internally inconsistent by partial writes. The lesson's most concerning observation is that the *absence* of a block may not mean absence of conflict: earlier sessions' "did the harness overwrite my edit?" moments may have been the same race without the protective hook firing (the author notes they had been editing during runs "frequently" and getting lucky is unlikely).

- **Surface map for concurrent editing.** Unsafe during a run: `wiki/backlog/tasks/T*.md`, `_index.md`, `wiki/backlog/epics/E*.md`, `.openarms/concerns.json`, `task-history.json`, `.openarms/state/*` — all harness-owned. Safe: `wiki/domains/learnings/*.md`, `wiki/log/*.md`, `scripts/methodology/*`, `CLAUDE.md`/`AGENTS.md` — operator territory the agent doesn't write. Maybe: `wiki/domains/architecture/*.md` and `src/**/*.ts`, safe only when the running agent's current stage isn't writing there. Rule of thumb: if the harness or agent might write it during the active stage, don't touch it.

- **Hooks are the enforcement layer for a class-of-bug, not an incident.** The E014 work added these hooks specifically to prevent the operator-vs-agent concurrent-edit bug class; this 2026-04-14 evening block was the author's first personal hit, suggesting recent tightening. This connects the lesson to the broader enforcement evidence: [[Enforcement Hook Patterns|Enforcement Hook Patterns]] documents the same hooks in the agent-facing direction (stage-scope blocking), and this lesson documents the operator-facing direction — one mechanism, two protected parties.

- **Complementary to the overwrite lesson.** `lesson-epic-readiness-sparse-children.md` predicted "manual override is temporary, harness will overwrite"; this lesson is the complementary observation — the hook blocks the manual write *before* the harness gets a chance to overwrite. Same family as `lesson-investigate-before-designing.md`: the impulse "I'll just edit the index quickly" without checking what the run touches is the same failure shape as designing from a mental model without grepping the codebase.

- **Open questions flagged (non-blocking).** Whether the hooks also block the agent's own writes during certain stages (likely yes — document stage forbids src/ writes — but untraced); whether a "what surfaces are currently locked" query could exist (a hypothetical `harness status` reporting per-stage locks); and the exact on/off mechanism (presumably the `.openarms/methodology-enforced` flag the harness writes at dispatch; reading `pre-write.sh` would answer it). These are recorded for future investigation rather than resolved in the source.

## Relationships

- RELATES TO: [[[[Enforcement Hook Patterns|Enforcement Hook Patterns]] (same pre-write/pre-bash hooks viewed agent-facing; this lesson is the operator-facing half of the same enforcement mechanism)]]
- BUILDS ON: [[[[Harness-Owned Loop — Deterministic Agent Execution|Harness-Owned Loop — Deterministic Agent Execution]] (the harness-owned backlog writes this lesson protects are part of the deterministic loop)]]
- RELATES TO: [[[[Three Lines of Defense — Immune System for Agent Quality|Three Lines of Defense — Immune System for Agent Quality]] (structural prevention of the operator/agent race is the prevention line applied to a second actor, not just the agent)]]
- RELATES TO: [[[[Synthesis — OpenArms v10 — Infrastructure Enforcement and Agent Behavior|OpenArms v10 — Infrastructure Enforcement]] (E014 hook work is part of the same enforcement-tightening arc that produced v10's 100% stage-boundary compliance)]]
- RELATES TO: [[[[Principle — Infrastructure Over Instructions for Process Enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]] (the lesson is direct evidence: the operator's mental model — instructions — was wrong until infrastructure blocked the write)]]

## Backlinks

[[enforcement-hook-patterns|Enforcement Hook Patterns]]
[[harness-owned-loop-deterministic-agent-execution|Harness-Owned Loop — Deterministic Agent Execution]]
[[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
[[OpenArms v10 — Infrastructure Enforcement]]
[[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]]
