---
title: "Source — OpenArms Harness turnCount Variable Counts Streaming Events, Not Conversational Turns"
type: source-synthesis
domain: learnings
status: synthesized
confidence: high
maturity: seed
created: 2026-04-15
updated: 2026-04-15
sources:
  - id: openarms-lesson-harness-turncount-misnamed
    type: article
    url: https://github.com/openarms-pipeline/openarms/blob/main/lessons/openarms-lesson-harness-turncount-misnamed.md
    author: OpenArms team
    outlet: OpenArms internal documentation
tags:
  - methodology
  - harness
  - session-lifecycle
  - metrics
  - naming-bug
  - turn-count
  - multi-task-run
  - streaming-events
---

# Source — OpenArms Harness turnCount Variable Counts Streaming Events, Not Conversational Turns

## Summary

In `src/commands/agent-run-harness.ts`, a variable named `turnCount` was intended to track **conversational turns** (user-facing assistant responses) but actually counts **streaming `message_start` events** — which fire dozens of times per assistant turn during stream-json output. This causes session lifecycle decisions (compact/fresh) to trigger ~20× earlier than designed. A multi-task run observed `turnCount` reaching 3352 while only ~158 actual conversational turns occurred. The bug was invisible in single-task runs because the session lifecycle decision path using `turnCount` never executed; it surfaced only in multi-task scenarios. Two valid fixes exist: (A) rename the variable and adjust thresholds to preserve current behavior, or (B) count actual conversational turns and adjust thresholds appropriately.

## Key Insights

1. **Metric semantics mismatch.** The `turnCount` variable increments on `type: "stream_event"` with `"message_start"` — not on `type: "result"` events. Each conversational turn produces multiple message_start events (thinking + text + tool_use + handler), inflating the count by ~20-50×.

2. **Session lifecycle thresholds fire prematurely.** Original intent: `turnCount > 150` → compact; `turnCount >= 200` → fresh (meaning ~150-200 conversational turns). Reality: with ~20-50 message_start events per turn, compact/fresh triggers after only ~3-10 actual turns. In a 2026-04-14 multi-task run, the fresh threshold fired mid-T119, forcing a fresh session for T120.

3. **Fresh sessions are expensive.** Each fresh session reloads the codebase context (~$0.50-$1), causing cost inflation. The bug explains unexpectedly high per-task costs in multi-task runs.

4. **Diagnostic logs mislead operators.** A log line `SESSION fresh — turn limit: 3352 >= 200` suggests the agent did 3352 turns of work, when it actually did ~158. The metric misrepresents reality to both the operator and future debuggers.

5. **Code path untested in production.** Single-task runs only call `decideSessionLifecycle` once with `sessionId: undefined`, always taking the "fresh — no existing session" branch. The `turnCount` check is only reachable in multi-task or continuation scenarios. This is an untested code path bug similar to `lesson-verify-all-code-paths`.

## Deep Analysis

### Evidence from Multi-Task Run 2026-04-14

Run command: `pnpm openarms agent run --tasks 3 --filter E013` with T118 → T119 → T120.

Log extract:
```
DISPATCH  T118  stage=scaffold  model=integration
SESSION   fresh        — no existing session
COMPLETE  T118  dur=1121.6s

DISPATCH  T119  stage=scaffold  model=integration
SESSION   continue     — turn count 0 within limits
COMPLETE  T119  dur=1014.0s

DISPATCH  T120  stage=scaffold  model=integration
SESSION   fresh        — turn limit: 3352 >= 200
COMPLETE  T120  dur=1117.7s
```

The `turn limit: 3352 >= 200` line implies 3352 conversational turns for T120's session — but the run cost was $9.29 across 158 user-facing turns total. 158 turns ≈ 3160-7900 message_start events (depending on tool use intensity), matching the 3352 count.

### Root Cause Code Pattern

```typescript
let turnCount = 0;  // meant: conversational turns
const maxTurns = 200;

const stdoutLineHandler = (line: string) => {
  if (line.includes('"type":"stream_event"') && line.includes('"message_start"')) {
    turnCount++;  // WRONG: increments on every message_start event
  }
};

function decideSessionLifecycle(
  sessionId: string | undefined,
  turnCount: number,  // receives inflated value
  maxTurns: number,
): LifecycleDecision {
  if (turnCount >= maxTurns) {
    return { action: "fresh", reason: `turn limit: ${turnCount} >= ${maxTurns}` };
  }
  if (turnCount > 150) {
    return { action: "compact", reason: `turn count ${turnCount} > 150` };
  }
  // ...
}
```

The `turnCount` increment fires on `message_start`, but thresholds are set for conversational turns.

### Why Compact Threshold Is Dead Code

The `turnCount > 150` → compact branch is theoretically reachable but never selected in practice because the `turnCount >= 200` → fresh branch fires first (since 150 and 200 thresholds correspond to ~3-10 actual turns, both fire nearly simultaneously). The "compact then continue" path exists in code but not in behavior.

### Two Valid Fixes

#### Fix A: Rename and Preserve Behavior

- Rename `turnCount` → `streamMessageCount`
- Adjust thresholds: `streamMessageCount > 3000` → compact; `>= 4000` → fresh
- Benefits: minimal change (~5 lines), preserves current behavior
- Cost: diagnostic log still reflects stream events, not semantics

#### Fix B: Count Actual Conversational Turns

- Add `conversationalTurnCount` that increments on `type: "result"` events
- Update `decideSessionLifecycle` to take BOTH metrics
- Use `conversationalTurnCount` for lifecycle decisions
- Keep `streamMessageCount` as debug-only metric
- Adjust thresholds to sensible values for actual turns (~30-50 for compact, ~80-100 for fresh)
- Benefits: metric semantics match intent; lifecycle behavior aligns with design
- Cost: changes runtime behavior (sessions live longer), requires validation

### Recommended Bug-Fix Task

- **Task type**: `bug` (3-stage `bug-fix` model)
- **Scope**: Rename + restructure turn-count metrics in `agent-run-harness.ts`
- **Deliverables**:
  1. Rename `turnCount` → `streamMessageCount`
  2. Add `conversationalTurnCount` that increments on `type: "result"`
  3. Update `decideSessionLifecycle` to take BOTH metrics, decide on conversational
  4. Adjust thresholds (e.g., compact > 40, fresh >= 80)
  5. Keep `streamMessageCount` in debug logs only
  6. Add unit test for `decideSessionLifecycle` covering all 4 branches
- **Estimated effort**: ~1 hour agent work, ~$2-3 cost
- **Epic placement**: Solo-agent infrastructure task on E001 or E014

### Why It Surfaced Now

Previous runs were single-task (`--tasks 1`). In single-task mode, `decideSessionLifecycle` is called once at task start with `sessionId: undefined`, always returning "fresh — no existing session". The buggy `turnCount` branch is never reached.

The bug was first observed in a multi-task run when `decideSessionLifecycle` was called for the second task with a non-undefined `sessionId`, allowing the `turnCount` check to execute. The 2026-04-14 multi-task run is the first observation in the post-phase-2/3 fix chain era.

### Connection to Other Lessons

- `lesson-verify-all-code-paths` — same root cause: a code path that compiled and unit-tested fine but had never been exercised in production multi-task scenarios.
- `lesson-methodology-model-right-sizing` — relevant to cost analysis. Multi-task runs have higher per-task cost partly because of fresh-session triggering, which is partly because of this bug.
- `lesson-epic-readiness-sparse-children` — both lessons surfaced from running real multi-task or sparse-epic scenarios, both expose methodology-infrastructure bugs that single-task runs hide.

## Open Questions

1. Were the original thresholds (150/200) tuned for `streamEventCount` semantics or `conversationalTurnCount` semantics? If tuned for streams (likely, since the bug was present during v8/v9 evolution), then Fix B + adjusted thresholds is the correct path.

2. Does the ecosystem's AICP or AICP deployment track model versions against longevity guarantees to detect upcoming deprecations?

3. Should this 27-question framework (or a simplified variant) be formalized as a reusable evaluation template in `wiki/config/templates/`?

## Relationships

- FEEDS INTO: [[openarms-lesson-methodology-model-right-sizing|Lesson — OpenArms Methodology Model Right Sizing]]
- FEEDS INTO: [[openarms-lesson-verify-all-code-paths|Lesson — OpenArms Lesson Verify All Code Paths]]
- FEEDS INTO: [[openarms-lesson-epic-readiness-sparse-children|Lesson — OpenArms Lesson Epic Readiness Sparse Children]]
- RELATES TO: [[openarms|OpenArms]]
- RELATES TO: [[agent-run-harness|OpenArms agent-run-harness]]
- RELATES TO: [[session-lifecycle|Session Lifecycle Decisions]]

## Backlinks

[[Lesson — OpenArms Methodology Model Right Sizing]]
[[Lesson — OpenArms Lesson Verify All Code Paths]]
[[Lesson — OpenArms Lesson Epic Readiness Sparse Children]]
[[openarms|OpenArms]]
[[OpenArms agent-run-harness]]
[[Session Lifecycle Decisions]]
