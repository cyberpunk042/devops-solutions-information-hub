---
title: "Synthesis — OpenArms Lesson — Per-Task Cost Grows Monotonically in Multi-Task Runs (Context Accumulation)"
aliases:
  - "Synthesis — OpenArms Lesson — Multi-Task Cost Growth"
  - "OpenArms Lesson — Multi-Task Cost Growth"
type: source-synthesis
domain: learnings
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openarms-lesson-multi-task-cost-growth
    type: article
    file: raw/articles/openarms-lesson-multi-task-cost-growth.md
    title: "Per-task cost grows monotonically across multi-task runs (context accumulation)"
    description: "OpenArms methodology lesson (2026-04-15, confidence: medium) from the T118→T119→T120 multi-task run: per-result cost grew $1.46→$2.18→$2.69→$2.94 monotonically; the run cost $9.29 vs a naive $3.60 extrapolation (2.6× the single-task baseline), driven by codebase context growth, session-resumption cost, and eager fresh-session reloads."
tags:
  - openarms
  - lesson
  - cost-optimization
  - multi-task-run
  - context-accumulation
  - session-lifecycle
  - budget-planning
  - harness
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-openarms-lesson-harness-turncount-misnamed|OpenArms Lesson — Harness 'turnCount' Counts Streaming Events, Not Conversational Turns]]"
      - "[[src-openarms-lesson-methodology-model-right-sizing|Right-size the methodology model to the actual work]]"
  - verb: COMPLEMENTS
    targets:
      - "[[src-openarms-lesson-epic-readiness-sparse-children|Synthesis — Epic Readiness Math Is Wrong With Sparse Children]]"
      - "[[src-openarms-first-run-and-integration-sprint-2026-04-09|Synthesis — OpenArms First Run and Integration Sprint]]"
---

# Synthesis — OpenArms Lesson — Per-Task Cost Grows Monotonically in Multi-Task Runs (Context Accumulation)

## Summary

This raw capture is a full OpenArms methodology lesson page (146 lines, dated 2026-04-15, `confidence: medium`, domain `learnings`) documenting that running multiple tasks in sequence within a single harness invocation (`pnpm openarms agent run --tasks N`) makes each successive task cost MORE than the previous one, even for similarly-scoped tasks. The mechanism is accumulating codebase context: every task's output becomes startup context for the next task. Evidence from the 2026-04-14 evening run (E013 Track A, T118→T119→T120, three integration-model tasks touching overlapping files in `src/infra/` and `src/cli/`): per-result costs of $1.46 → $2.18 (+49%) → $2.69 (+23%) → $2.94 (+9%), totaling $9.29 — versus a T117 single-task baseline of $1.20, so the per-task average ($3.10) was 2.6× the baseline and the run cost +158% over the naive "3 × baseline" prediction of $3.60.

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | Raw file | `raw/articles/openarms-lesson-multi-task-cost-growth.md` (146 lines) |
> | Type | Lesson (domain `learnings`, `confidence: medium`, maturity `seed`) |
> | Evidence run | 2026-04-14, `bwhmsotkr`, E013 Track A T118/T119/T120 |
> | Observed growth | $1.46 → $2.18 → $2.69 → $2.94 per result event (monotonic) |
> | Naive vs actual | $3.60 predicted vs $9.29 actual (+158%) |
> | Rule of thumb | Budget multi-task ≈ 2 × naive prediction until more data exists |

## Key Insights

> [!tip] Don't budget `N × baseline` — budget `N × baseline × ~2` for multi-task runs
> The single most actionable claim: multi-task cost grows super-linearly, and naive extrapolation from a single-task baseline underestimates by 2-3×. The lesson's fitted model `cost(N) ≈ baseline × N × (1 + growth_factor × N/2)` matched the data at growth_factor ≈ 1.0 ($9.00 predicted vs $9.29 actual) but is explicitly "fitted to one data point and should not be treated as predictive without more runs."

- **Three compounding root causes.** (1) Codebase context grows after each task — the "understand what exists" startup cost rises linearly with shipped work. (2) Session resumption is not free — `decideSessionLifecycle: continue` reloads accumulated state (~$0.50-0.70 extra observed on T119). (3) Fresh sessions reload the entire codebase — and by the time the eager fresh decision fires, the codebase contains ALL prior tasks' work, so later fresh runs (T120) still cost more than the earlier baseline (T117).
- **The dollars-vs-attention tradeoff.** Single-task runs are cheaper per task; multi-task runs cost less operator overhead (one launch, one monitoring session, one evaluation batch). When operator time is worth more than $5-10, multi-task is the right call; for cheap asynchronous overnight runs, single-task is more economical.
- **A three-layer cost-optimization stack, additive not either/or.** First-order: pick the right `task_type` to skip unnecessary stages (~5-10× per task, from [[src-openarms-lesson-methodology-model-right-sizing|the right-sizing lesson]]). Second-order: prefer single-task runs when operator time is cheap (~2× vs multi-task, this lesson). Third-order: minimize cross-task context bloat by avoiding unnecessary file changes (behavioral discipline). "Don't apply only one and assume it's enough."
- **Linked to the turn-count bug — a falsifiable prediction.** Part of the growth factor is attributed to the [[src-openarms-lesson-harness-turncount-misnamed|harness turnCount misnaming bug]], which fires fresh sessions too eagerly and forces cumulative context reloads. The lesson predicts: fixing the bug and re-running a similar multi-task shape should drop the growth factor — offered as empirical confirmation that the two artifacts are causally linked.
- **Honest caveats preserved.** Growth factor may depend on epic scope (disjoint epics might not show the pattern), task shape (mechanical vs research), and E013 Track A specifics (overlapping infra files); and the bug interaction may be inflating it. A few more runs across epics would justify `confidence: high`.

## Source Notes

- The lesson cross-references `wiki/domains/learnings/lesson-methodology-model-right-sizing.md`, `lesson-harness-turncount-misnamed.md`, and `lesson-epic-readiness-sparse-children.md`; the sibling lessons already have wiki syntheses (linked above), and this one completes the six-lesson contribution set from the same multi-task batch.
- Evidence provenance in the raw page: `/tmp/agent-run.log` result events; the raw author notes result events do not cleanly map to task boundaries (multiple result events per task), so the signal is the monotonic growth, not the exact per-task splits.
- Per hub governance, maturity promotion (seed → reviewed) is left to human review; this synthesis does not promote it.
## Relationships

- RELATES TO: [[src-openarms-lesson-harness-turncount-misnamed|OpenArms Lesson — Harness 'turnCount' Counts Streaming Events, Not Conversational Turns]] — partial cause of the cost growth; the fix is predicted to lower the growth factor.
- RELATES TO: [[src-openarms-lesson-methodology-model-right-sizing|Right-size the methodology model to the actual work]] — first-order cost optimization; this lesson is the second-order layer.
- COMPLEMENTS: [[src-openarms-lesson-epic-readiness-sparse-children|Synthesis — Epic Readiness Math Is Wrong With Sparse Children]] — surfaced from the same multi-task run.
- COMPLEMENTS: [[src-openarms-first-run-and-integration-sprint-2026-04-09|Synthesis — OpenArms First Run and Integration Sprint]] — earlier integration-run cost context.

## Backlinks

[[src-openarms-lesson-harness-turncount-misnamed|OpenArms Lesson — Harness 'turnCount' Counts Streaming Events, Not Conversational Turns]]
[[Right-size the methodology model to the actual work]]
[[Synthesis — Epic Readiness Math Is Wrong With Sparse Children]]
[[Synthesis — OpenArms First Run and Integration Sprint]]
