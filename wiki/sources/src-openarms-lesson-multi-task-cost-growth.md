---
title: "Per-task cost grows monotonically across multi-task runs (context accumulation)"
type: source-synthesis
domain: learnings
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: openarms-lesson-multi-task-cost-growth
    type: article
    url: "file://raw/articles/openarms-lesson-multi-task-cost-growth.md"
    ingested: 2026-04-15
tags:
  - methodology
  - cost-optimization
  - multi-task-run
  - context-accumulation
  - session-pressure
  - harness
---

# Source — Per-Task Cost Grows Monotonically in Multi-Task Runs

## Summary

When `pnpm openarms agent run --tasks N` runs multiple tasks in sequence within a single harness invocation, each successive task pays MORE than the previous task—even when the tasks are similar in scope. The cost growth comes from accumulating codebase context: each task adds new files and modifies existing ones, and the next task's "read the codebase" startup cost is higher because there's more state to absorb.

The pattern is monotonic across `--tasks N` runs and predictable: extrapolating from a single-task baseline UNDERESTIMATES the cost of the multi-task version by 2-3×.

## Key Insights

1. **Monotonic cost growth across multi-task runs.** In a 2026-04-14 evening multi-task run on E013 Track A (T118 → T119 → T120), the per-result cost grew monotonically: $1.46 → $2.18 (+49%) → $2.69 (+23%) → $2.94 (+9%), totaling $9.29. The per-task average ($3.10) is 2.6× the T117 single-task baseline ($1.20), and 158% higher than naive extrapolation ($6.00).

2. **Three compounding root causes.** (1) Codebase context grows after each task—T118 created `src/infra/usage-collector.ts`, which T119 must read when assembling context. (2) Session resumption is not free—the harness uses `decideSessionLifecycle` to `continue`, which must load accumulated state (cache-read, replay, re-orientation). (3) Fresh sessions reload the entire codebase—by the time a fresh decision fires, the codebase contains ALL work from prior tasks.

3. **Single-task runs are cheaper per task than multi-task runs.** Multi-task runs cost ~2× naive prediction, but multi-task runs have less operator overhead (one launch, one monitoring session, one batch of evaluation). The tradeoff is dollars vs operator attention: when operator time is more expensive than $5-10, multi-task is the right call.

4. **The cost optimization stack has three layers.** (1) First-order: pick the right `task_type` to skip unnecessary stages (saves ~5-10×). (2) Second-order: prefer single-task runs when operator time is cheap (saves ~2×). (3) Third-order: minimize cross-task context bloat by avoiding unnecessary file changes (behavioral discipline). The `~5-10× × ~2×` total savings is real and additive.

5. **Session lifecycle bug (`lesson-harness-turncount-misnamed.md`) inflates cost growth.** The fresh-session-too-eager bug forces context reloads that wouldn't happen if `turnCount` were measured correctly. Fixing the turn-count bug should reduce the growth factor.

## Evidence — Multi-Task Run 2026-04-14 Evening

Three task runs in sequence on E013 Track A (T118 → T119 → T120), all using the integration model (3 stages each):

| Result event # | Per-result cost | Per-result delta vs prior |
|---------------|-----------------|---------------------------|
| 1 (T118 portion) | $1.46 | baseline |
| 2 (T118 portion or T119 start) | $2.18 | +49% |
| 3 (T119 portion or T120 start) | $2.69 | +23% |
| 4 (T120 portion) | $2.94 | +9% |
| **Total** | **$9.29** | — |

For comparison:

| Reference run | Cost | Notes |
|---------------|------|-------|
| T117 single-task integration | $1.20 | the baseline |
| Multi-task per-task average | $3.10 ($9.29/3) | **2.6× the baseline** |
| 3 hypothetical separate single-task runs | $3.60 ($1.20 × 3) | what you'd predict from naive extrapolation |
| Actual multi-task run | $9.29 | **+158% over naive extrapolation** |

## Root Cause Analysis

### 1. Codebase Context Grows After Each Task

T118 created `src/infra/usage-collector.ts` and `src/infra/usage-collector.test.ts`. T119 starts with those files in the repo and has to read them when assembling context for the new work. By T120, both T118's and T119's outputs are in the codebase. The agent's "understand what exists" cost grows linearly with the work that's already shipped.

### 2. Session Resumption Is Not Free

When the harness uses `decideSessionLifecycle` to `continue` (resume the same claude session for the next task), the session has to load its accumulated state. This includes cache-read of prior context, replay of prior conversation history, and re-orientation to the new task. The resumption cost is small per turn but compounds over multiple turns.

### 3. Fresh Sessions Reload the Entire Codebase

When `decideSessionLifecycle` decides `fresh` (start a new claude session because the current one is "too long"), the new session has to read the codebase from scratch. This is expensive because by the time the fresh decision fires, the codebase contains ALL the work from the prior tasks. T120 cost more than T117 (despite both being fresh integration-model runs) specifically because T120's "fresh" started against a codebase that had T118 + T119's work already landed.

## Prediction Model

Based on the single data point of 2026-04-14:

```
multi_task_cost(N) ≈ baseline × N × (1 + growth_factor × N / 2)
```

For N=3 with `baseline = $1.20` and `growth_factor ≈ 1.0`:

```
≈ 1.20 × 3 × (1 + 0.5 × 3) = 1.20 × 3 × 2.5 = $9.00
```

That matches actual $9.29 within margin.

## Implications for Budget Planning

For a planned E013 Track A completion (8 tasks total, ~5 still to do = T118-T122), the cost forecast:

- **Naive 5-task budget**: 5 × $1.20 = $6.00
- **Multi-task 5-run budget**: 5 × $1.20 × ~2.5 = $15.00 (if all 5 in one run)
- **Five separate single-task runs**: 5 × $1.20 = $6.00 (no growth factor because each run starts fresh)

**Single-task runs are cheaper per task than multi-task runs**, but multi-task runs are LESS operator overhead (one launch, one monitoring session, one batch of evaluation). The tradeoff is dollars vs operator attention.

When operator time is more expensive than $5-10, multi-task is the right call. When operator time is cheap (e.g. asynchronous overnight runs), single-task is more economical.

## Why the Right-Sizing Lesson Is Still Right (Just Incomplete)

`lesson-methodology-model-right-sizing.md` claims that `task_type: integration` (3 stages) is dramatically cheaper than `task_type: task` (5 stages) for mechanical extension work. That claim is correct and validated. **What this lesson adds**: even with the right-sized model, multi-task runs are not linearly cheaper than N single-task runs.

The cost optimization stack:

1. **First-order optimization**: pick the right `task_type` to skip unnecessary stages (lesson-methodology-model-right-sizing.md). Saves ~5-10× per task.
2. **Second-order optimization**: prefer single-task runs when operator time is cheap. Saves ~2× compared to multi-task.
3. **Third-order optimization**: minimize cross-task context bloat by avoiding unnecessary file changes (a behavioral discipline, not a methodology setting).

The `~5-10× × ~2×` total savings is real and additive. Don't apply only one and assume it's enough.

## Caveats — What This Lesson Is NOT Yet

This lesson is `confidence: medium` because it's based on a single multi-task run. Things I don't yet know:

- **Does the growth factor depend on epic scope?** A multi-task run that touches 3 unrelated epics might NOT show this pattern because each task's context is largely disjoint from the others.
- **Does the session lifecycle bug (`lesson-harness-turncount-misnamed.md`) artificially inflate the cost?** The fresh-session-too-eager bug forces context reloads that wouldn't happen if `turnCount` were measured correctly. If the bug were fixed, multi-task cost growth might be lower.
- **Is the growth factor task-shape dependent?** Mechanical Track A tasks (this run's data) might have higher growth than research tasks (which read more, write less).
- **Is this specific to E013 Track A?** The growth might be amplified because all 3 tasks were related and modified overlapping infrastructure.

A few more multi-task runs on different epics would let us upgrade to `confidence: high` and refine the formula. Until then, **use the rule of thumb "multi-task cost ≈ 2 × naive prediction" and plan accordingly.**

## Related to the Harness Turn-Count Bug

The growth factor is partially driven by `lesson-harness-turncount-misnamed.md`. That bug causes fresh sessions to fire much earlier than intended, which forces cumulative context reloads. **Fixing the turn-count bug should reduce the growth factor**, because sessions would survive longer and amortize their startup cost across more tasks.

If the turn-count fix lands and we re-run a multi-task scenario with similar shape, expect the growth factor to drop. That would be the empirical confirmation that this lesson and that bug are linked.

## Relationships

- PRODUCED_BY: 2026-04-14 multi-task run `bwhmsotkr` — first observation of the growth pattern
- RELATES_TO: [[openarms-lesson-methodology-model-right-sizing]]
- RELATES_TO: [[openarms-lesson-harness-turncount-misnamed]]

## See Also

- [[openarms-lesson-methodology-model-right-sizing]]
- [[openarms-lesson-harness-turncount-misnamed]]

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
