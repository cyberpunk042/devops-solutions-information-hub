---
title: "Right-size the methodology model to the actual work, not the structural category"
type: source-synthesis
domain: learnings
status: active
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: openarms-lesson-methodology-model-right-sizing
    type: article
    file: raw/articles/openarms-lesson-methodology-model-right-sizing.md
tags:
  - methodology
  - model-selection
  - cost-optimization
  - task-type
  - feature-development
  - bug-fix
---

# Right-Size the Methodology Model to the Actual Work

## Summary

The methodology selector picks a model based on `task_type` (`task`, `bug`, `spike`, `docs`, `refactor`, etc.). For `task_type: task`, it picks `feature-development` — the full 5-stage model with its full artifact requirements. **This is the right default for genuinely new feature work, but it's overkill for narrow mechanical extensions of existing infrastructure.** The selector should consider the SCOPE of the work, not just its structural category.

T116 (extend `CostAccumulator` with 2 new sliding windows) is the canonical example. The actual code work was: 2 new enum members, 2 new constants, 2 new class state fields, 2 new method calls per existing method, 2 new env var parses, 19 new unit tests. ~246 lines spread across 4 files. Mechanical, well-defined, low-novelty.

The 5-stage feature-development model produced 8 design documents BEFORE writing a single line of code, costing $9.07 over 35 minutes for a change that a competent engineer could write in 30 minutes for free. **The cost-to-novelty ratio was way off** because the work was mechanically derivable from the existing pattern.

## Evidence — T116 cost analysis

| Stage     | Time spent | Output                                                                    |
|-----------|------------|---------------------------------------------------------------------------|
| Document  | ~6 min     | 3 wiki files (requirements + infrastructure map + gap analysis)           |
| Design    | ~12 min    | 5 wiki files (ADR + tech-spec + interface-spec + config-spec + test-plan) |
| Scaffold  | ~5 min     | 5 file modifications (types extended, test stubs added)                   |
| Implement | ~7 min     | 3 file modifications (real logic in cost-accumulator + env reader)        |
| Test      | ~5 min     | 1 file modification (real assertions filled in)                           |
| **Total** | **~35 min**| **8 wiki files + 4 src files modified**                                   |
| **Cost**  | **$9.07**  |                                                                           |

## What "right-sized" looks like

The methodology has 9 named models. For mechanical extensions of existing infrastructure:

- `integration` (3 stages: scaffold + implement + test) — for wiring existing modules
- `bug-fix` (3 stages: document + implement + test) — for known root cause fixes
- `hotfix` (2 stages: implement + test) — for emergency fixes where problem + solution are known
- `refactor` (4 stages: document + scaffold + implement + test) — for restructuring without behavior change

T116's actual work shape was closer to **`integration`** than to `feature-development`.

## How to fix in practice

### Option A: Use the right `task_type` (current, working)

Select `task_type: integration` (or `bug-fix`/`hotfix`) for mechanical work instead of `task_type: task`.

### Option B: Add `methodology_model` frontmatter field (proposed)

Add an optional `methodology_model` field to task frontmatter to override the selector default.

## Validation evidence — T117 (2026-04-14 evening)

T117 applied the same work shape with `task_type: integration`:

| Metric       | T116 (feature-development) | T117 (integration) | Delta               |
|--------------|----------------------------|--------------------|---------------------|
| Cost         | $9.07                      | **$1.20**          | **-86.8% (7.5×)**    |
| Duration     | 35.2 min                   | **18.0 min**       | **-49%**             |
| Turns        | 139                        | **36**             | **-74%**             |
| Stages run   | 5                          | **3**              | skip doc+des         |

**Key takeaways:**
1. Skipping document/design stages for mechanical work saves $3-4 and ~15 minutes with no code quality loss.
2. For narrow mechanical extensions, use `task_type: integration` or `bug-fix` instead of `task_type: task`.

## When NOT to skip document/design stages

Do NOT skip when:
- The work is genuinely novel (no existing pattern)
- Multiple design alternatives need comparison
- Backwards compatibility constraints are non-obvious
- Cross-cutting concerns need explicit reasoning
- The operator wants the design artifact for handoff

## Relationships

- PRODUCED_BY: [[T116-extend-cost-accumulator-cycle-week-windows.md]]
- EVIDENCE: T116 cost analysis + commit chain
- RELATES_TO: [[lesson-specific-done-when]]
- RELATES_TO: [[lesson-epic-readiness-sparse-children]]
- RELATES_TO: operator directive "A way to make the AI assistant more economic"

## Key Insights

1. **Right-sizing model selection is one of the cheapest economic optimizations available.** Skipping document/design stages for mechanical extensions saves $3-4 and ~15 minutes with no code quality loss.

2. **For narrow mechanical extensions of existing patterns, use `task_type: integration` or `task_type: bug-fix` instead of `task_type: task`.** T117 achieved 7.5× cost reduction vs T116 by switching to `integration`.

3. **The document and design stages for mechanical work are ceremonial.** When the answer is "do exactly what the existing pattern does", those stages produce wiki files that re-explain things already obvious from reading the code.

4. **Code quality was not affected by skipping stages.** T117's `UsageSnapshot` type definition is arguably cleaner than T116's `CostAccumulator` extension — JSDoc on every field, proper null-semantics, pure builder function.

5. **The methodological selector only knows what is structurally encoded.** The `task_type` field captures structural category but not novelty level. A `methodology_model` frontmatter override field is a useful additive fix.

## Action Items

- [[E013 Track A tasks A2-A8]]: use `task_type: integration` instead of `task_type: task`
- [[E013 Track B tasks B1-B6]]: assess each task and use the appropriate `task_type`
- Consider adding `methodology_model` frontmatter field to task schema for cases where structural category and work shape genuinely diverge

## Validation Evidence

- T116 (feature-development): $9.07 / 35 min / 139 turns
- T117 (integration): $1.20 / 18 min / 36 turns
- Delta: 7.5× cheaper, -49% duration, -74% turns
- Both runs produced comparable lines-per-task and were lint/test-clean

## Related Lessons

- [[lesson-specific-done-when]]: both lessons argue that the methodology only knows what is structurally encoded
- [[lesson-methodology-battle-tested]]: adds data points about methodology limitations under real use
- [[lesson-epic-readiness-sparse-children]]: both lessons surfaced from T115/T116 runs and point at structural fixes

## Operator Impact

The operator directive "A way to make the AI assistant more economic" is directly addressed by this lesson. Right-sizing model selection requires no infrastructure changes — just better task spec'ing.

**Recommended default for E013 Track B tasks**: `task_type: integration` unless the task genuinely introduces novel architecture.

## Backlinks

[[T116 cost analysis + commit chain]]
