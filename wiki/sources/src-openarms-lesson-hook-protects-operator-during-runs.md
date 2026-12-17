---
title: "The pre-write hook prevents operator-Claude from racing the running agent on backlog files"
type: source-synthesis
domain: learnings
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: openarms-lesson-hook-protects-operator-during-runs
    type: article
    url: "file://raw/articles/openarms-lesson-hook-protects-operator-during-runs.md"
    ingested: 2026-04-15
tags:
  - methodology
  - hooks
  - operator-claude
  - defense-in-depth
  - race-conditions
  - harness
  - multi-task-run
---

# Source — The Pre-Write Hook Prevents Operator-Claude from Racing the Running Agent

## Summary

While a `pnpm openarms agent run` is in flight, the `scripts/methodology/hooks/pre-bash.sh` and `scripts/methodology/hooks/pre-write.sh` hooks block writes to task files, epic files, and `_index.md` from ANY context—including operator-Claude. The hook correctly prevents race conditions between the operator and agent when both attempt to edit the same backlog files concurrently.

Before discovering this hook protection, the workflow included writing to backlog files during active runs. The hook taught that the methodology enforcement layer correctly prevents these race conditions at the file-write layer.

## Key Insights

1. **Race condition prevention at file-write layer.** The hooks (`pre-bash.sh` and `pre-write.sh`) block writes to task files, epic files, and `_index.md` from ANY context—including operator-Claude. This is defense-in-depth working as designed: the methodology infrastructure (`E014` work) added these hooks specifically to prevent class-of-bug failures where operator and agent both edit the same files.

2. **Safe vs unsafe surfaces during active runs.** Anything the harness or agent might write during the active stage is unsafe for operator-Claude to touch. Safe surfaces include `wiki/domains/learnings/`, `wiki/log/`, `scripts/methodology/*`, and static directive files like `CLAUDE.md` and `AGENTS.md`. Unsafe surfaces include `wiki/backlog/tasks/`, `wiki/backlog/epics/`, and `.openarms/` directories.

3. **Corrective workflow during active runs.** When operator-Claude wants to make progress while a run is in flight, only do work that reads code/files, writes to lesson or log files, or drafts the next task spec in a temporary file that won't be committed until the run completes.

4. **First observed protection firing.** The hook fired for the first time personally on 2026-04-14 evening during a multi-task run (`bwhmsotkr`, T118 + T119 + T120). This suggests recent E014 work tightened the protection, which is good.

## Evidence (2026-04-14 evening, multi-task run `bwhmsotkr`)

While `pnpm openarms agent run --tasks 3 --filter E013` was running T118 → T119 → T120 in the background, operator-Claude attempted to:

1. Write `wiki/backlog/tasks/T121-wire-status-line-agent-watch-live.md` — **BLOCKED** by `pre-write.sh`
2. Edit `wiki/backlog/tasks/_index.md` to add T121 to the Active section — **BLOCKED** by `pre-write.sh`

Both with the same message: `BLOCKED: Task/epic frontmatter is managed by the harness.`

Lesson and learning files (`wiki/domains/learnings/`, `wiki/log/`) were NOT blocked — those are not under the hook's protection because they don't affect harness state.

## What is Safe vs Unsafe During an Active Run

| Surface | Safe to edit during active run? | Why |
|---------|----------------------------------|-----|
| `wiki/backlog/tasks/T*.md` | ❌ NO | Harness writes frontmatter on stage transitions |
| `wiki/backlog/tasks/_index.md` | ❌ NO | Harness writes when tasks complete |
| `wiki/backlog/epics/E*.md` | ❌ NO | Harness writes epic readiness on recompute |
| `.openarms/concerns.json` | ❌ NO | Agent writes via `/concern` command |
| `.openarms/task-history.json` | ❌ NO | Harness writes on task completion |
| `.openarms/state/*` | ❌ NO | Harness owns this directory |
| `wiki/domains/learnings/*.md` | ✅ YES | Lessons are operator territory |
| `wiki/log/*.md` (handoff, notes) | ✅ YES | Logs are operator territory |
| `wiki/domains/architecture/*.md` | 🟡 MAYBE | If the running agent is ALSO writing here (research/design stage artifacts), there's a race; otherwise safe |
| `src/**/*.ts` | 🟡 MAYBE | If the running agent's current stage is implement/test, the agent will write src files; otherwise safe |
| `scripts/methodology/*` | ✅ YES | Methodology infrastructure is operator territory and rarely touched by the agent |
| `CLAUDE.md`, `AGENTS.md` | ✅ YES | Static directive files; agent doesn't write them |

## Corrective Workflow During Active Runs

When operator-Claude wants to make progress while a run is in flight, only do work that:

1. **Reads code/files** (no writes)
2. **Writes to `wiki/domains/learnings/`** (lesson files)
3. **Writes to `wiki/log/`** (notes, handoff drafts)
4. **Drafts the next task spec in a temporary file or scratch buffer** that won't be committed until the run completes

Specifically, do NOT:

- Edit `_index.md` (even to add notes)
- Edit any task file even if it looks orphaned
- Edit any epic file
- Run `select-task` and rely on the result for backlog state (the state changes mid-run)
- Run `git commit` against backlog files

After the run completes and the harness exits cleanly, all of these become safe again.

## Why the Hook is Correct

This is defense-in-depth working as designed. The methodology infrastructure (`E014` work) added these hooks specifically to prevent class-of-bug failures where operator and agent both edit the same files. The fact that the hook DID fire on 2026-04-14 evening suggests recent E014 work tightened the protection, and that's good.

## Open Questions

1. **Does the hook also block the agent's own writes during certain stages?** I think yes (the document stage forbids src/ writes, the scaffold stage forbids business logic, etc.) — but I haven't traced the exact rules.
2. **Is there a way to query "what surfaces are currently locked" without trying to write to them?** A `pnpm openarms harness status` or similar that reports "T118 is in scaffold stage, locked: cost-accumulator.ts, usage-collector.ts, \_index.md" would let operator-Claude plan edits more safely.
3. **What's the exact mechanism that turns the protection on/off?** Is it the `.openarms/methodology-enforced` flag the harness writes at dispatch? If so, what clears it? Reading `pre-write.sh` would answer this.

These are non-blocking — flagging for future investigation when relevant.

## Relationships

- PRODUCED_BY: 2026-04-14 multi-task run `bwhmsotkr` (T118 + T119 + T120) — operator-Claude tried to write T121 spec mid-run and was blocked
- RELATES_TO: [[openarms-lesson-five-claude-contexts]]
- RELATES_TO: [[openarms-lesson-epic-readiness-sparse-children]]
- RELATES_TO: [[openarms-lesson-investigate-before-designing]]

## See Also

- [[openarms-lesson-five-claude-contexts]]
- [[openarms-lesson-epic-readiness-sparse-children]]
- [[openarms-lesson-investigate-before-designing]]

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
