---
title: "OpenArms Lesson — Harness 'turnCount' Counts Streaming Events, Not Conversational Turns"
aliases:
  - "Synthesis — openarms-lesson-harness-turncount-misnamed"
type: source-synthesis
domain: learnings
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: openarms-lesson-harness-turncount-misnamed
    type: article
    file: raw/articles/openarms-lesson-harness-turncount-misnamed.md
    title: "The harness turnCount variable counts streaming events, not conversational turns"
    ingested: 2026-04-15
tags:
  - openarms
  - harness
  - session-lifecycle
  - cost-optimization
  - observability
  - methodology
  - bug-fix
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-openarms-lesson-methodology-model-right-sizing|Right-size the Methodology Model]]"
  - verb: RELATES_TO
    targets:
      - "[[per-task-cost-grows-monotonically-across-multi-task-runs|Per-Task Cost Grows Monotonically Across Multi-Task Runs]]"
---

# OpenArms Lesson — Harness 'turnCount' Counts Streaming Events, Not Conversational Turns

## Summary

The OpenArms agent-run harness (`src/commands/agent-run-harness.ts`) tracks a `turnCount` variable meant to measure conversational turns for session-lifecycle decisions (`decideSessionLifecycle`: continue vs compact vs fresh). The variable actually increments on every `message_start` **stream event** — and each conversational turn emits ~20 message blocks (thinking + text + tool_use + tool_result). The result: on the 2026-04-14 multi-task run `bwhmsotkr` the harness logged `SESSION fresh — turn limit: 3352 >= 200` after a run that had produced only ~158 real conversational turns across 4 result events. The metric exaggerates by ~20×, the "compact" branch (>150) is dead code because the fresh branch (≥200) fires almost simultaneously, and fresh sessions are spawned far more eagerly than designed — each costing ~$0.50–$1 in context reload.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | OpenArms contributed lesson (`openarms-lesson-harness-turncount-misnamed.md`) |
> | Origin | 2026-04-14 multi-task run `bwhmsotkr` (T118 → T119 → T120), first post-fix-chain multi-task run |
> | Type | lesson (agent-authored, contributed) |
> | Evidence | harness event log; ~20 message_start events per conversational turn × 158 turns ≈ 3160 ≈ 3352 |
> | Recommended fix cost | ~1 hour agent work, ~$2–3, as a `bug`-type task (3-stage bug-fix model) |

> [!tip] Key insight
> The bug was invisible for weeks because single-task runs only call `decideSessionLifecycle` once, when `sessionId` is undefined — the first branch always returns `fresh` and the bugged `turnCount` check is never reached. Multi-task runs are the first place the corrupted metric can fire.

## Key Insights

1. **The diagnostic message lies to the reader.** An operator reading `SESSION fresh — turn limit: 3352 >= 200` reasonably concludes "the agent did 3352 turns." It actually did ~158; a future debugger chasing cost problems would chase the wrong cause.
2. **Two non-equivalent fixes.** Fix A (cheap): rename `turnCount` → `streamEventCount` and re-tune thresholds (~3000 compact / ~4000 fresh) — preserves current behavior, removes the misleading name. Fix B (correct): count real conversational turns by incrementing only on `type: "result"` events — fixes the metric but changes runtime behavior (sessions live much longer), so it needs separate validation.
3. **Recommended approach is a hybrid.** Rename the stream metric, add a NEW `conversationalTurnCount` incremented on result events, have `decideSessionLifecycle` take both, use the conversational count for the semantic "session is getting long" decision, keep the stream count as debug-only, and unit-test all 4 lifecycle branches with realistic counts.
4. **The threshold question matters.** If 150/200 were tuned under stream-event semantics (likely, since v8/v9 evolved with the bug present), Fix B alone would need threshold retuning (~30–50 compact / ~80–100 fresh based on T088 data) to be correct.
5. **Same family as `lesson-verify-all-code-paths`.** The lifecycle logic was unit-tested in isolation; the integration path (stdout handler increments → lifecycle decision reads → log displays) was never exercised end-to-end under multi-task conditions. Untested-path risk, again.

> [!warning] Cost linkage
> This bug is a partial root cause of the multi-task cost-growth pattern observed the same day: eager fresh-session spawns force full codebase context reloads (~$0.50–$1 each). Fixing the counter should reduce the growth factor — an empirical, falsifiable prediction.

## Relationships

- COMPLEMENTS: [[src-openarms-lesson-methodology-model-right-sizing|Right-size the Methodology Model]] — both surfaced from the same 2026-04-14 run window; right-sizing is first-order cost optimization, this bug is a hidden second-order inflator
- RELATES_TO: [[per-task-cost-grows-monotonically-across-multi-task-runs|Per-Task Cost Grows Monotonically Across Multi-Task Runs]] — the raw source explicitly links the two: "fixing the turn-count bug should reduce the growth factor"
- RELATES_TO: [[the-harness-turncount-variable-counts-streaming-events-not|The harness 'turnCount' variable counts streaming events, not conversational turns]] — the distilled contributed lesson in the wiki

## Backlinks

[[Right-size the Methodology Model]]
[[src-openarms-lesson-multi-task-cost-growth|Synthesis — OpenArms Lesson — Per-Task Cost Grows Monotonically in Multi-Task Runs (Context Accumulation)]]
