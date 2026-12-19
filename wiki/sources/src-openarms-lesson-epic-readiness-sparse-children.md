---
title: "Synthesis — Epic Readiness Math Is Wrong With Sparse Children (OpenArms methodology bug, 2026-04-14)"
aliases:
  - "Epic Readiness Sparse Children"
  - "Epic Readiness Bug"
type: source-synthesis
domain: learnings
status: active
confidence: high
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openarms-lesson-epic-readiness-sparse-children
    type: lesson
    file: raw/articles/openarms-lesson-epic-readiness-sparse-children.md
tags:
  - methodology
  - epic-readiness
  - harness
  - sparse-children
  - openarms
  - e013
---

# Epic Readiness Math Is Wrong With Sparse Children

## Summary

**Bug: The harness computes epic readiness as the average of its child task readiness, but this fails when the child set is sparse (1-3 tasks) and doesn't cover the epic's full scope.** When all children complete at 100%, the average flips to `readiness: 100` / `status: review` even though the epic body indicates 14 more implementation tasks pending.

First observed 2026-04-14 with E013 (Usage Dashboard and Status Line). T115 (research spike) completed → E013 flipped from `draft` / `readiness: 0` to `review` / `readiness: 100` via the formula `100 / 1 = 100%`. The epic's actual scope (14 implementation tasks across two tracks) was invisible to the formula because epics don't have machine-readable Done When items.

**Five symptoms** (confirmed across four child tasks T115/T116/T117/T118+T119+T120):
1. `readiness: 100` (wrong — reality is ~15-25%)
2. `status: review` (wrong — should be `active`)
3. `current_stage: test` (category error — epics don't have stages)
4. `stages_completed: [document]` (meaningless at epic level)
5. `artifacts: [T115's 2 files]` (stale — missing T116's 12 + T117's 2 artifacts)

**Lie rate: 100%** of E013's frontmatter was wrong after T117. The manual override (`readiness: 15`, `status: active`) was overwritten by T116 within hours, as predicted.

## Root cause

The formula `epic.readiness = sum(child.readiness) / count(children)` assumes children FULLY cover the epic. The harness reads only frontmatter and child list; it doesn't read the epic body where the implicit goals live. **The methodology only knows what is structurally encoded; everything in prose is invisible to it.**

Same failure class as `lesson-specific-done-when.md` (vague Done When → agent satisfies trivially → "done" doesn't mean done), but at epic level instead of task level.

## Evidence — four occurrences

### T115 (first instance)

E013 had zero children. T115 created and completed → harness recomputed `100 / 1 = 100%` → flipped `status: draft → review`, `readiness: 0 → 100`.

Manual override applied: `status: active`, `readiness: 15`, added "Status note (2026-04-14, post-T115)" section to epic body.

### T116 (second instance, same evening)

T116 completed (5-stage feature-development task). E013 frontmatter overwritten to:
```yaml
status: in-progress
current_stage: test        # ← category error
readiness: 100              # ← bug fired again
stages_completed: [document]  # ← meaningless at epic level
```

Manual override from earlier that day (`readiness: 15`) was overwritten exactly as predicted.

**New bug discovered:** The harness writes `current_stage` and `stages_completed` to EPIC frontmatter, but stages are a per-task concept. Epics are containers. This is a category error — those fields shouldn't exist at epic level, or if they do they should be explicitly named aggregates like `latest_child_stage` or `all_children_completed_stages`.

### T117 (third instance, same evening)

Same symptom cluster after T117 completed. **NEW: `artifacts` field stuck on T115's output only.** The harness doesn't aggregate artifacts from child tasks — it's decorative after the first child completes. Anyone relying on it to find "all deliverables under this epic" will miss everything after the first task.

### T118/T119/T120 (fourth occurrence, nuance: bug is masked when children are in-flight)

Multi-task run completed T118 → T119 → T120. Expected readiness to flip to 100% again. **Instead, harness recomputed to 83% and committed correctly:**

```
70bdfc6a chore: recalculate E013 readiness → 83%
```

83% is correct math: 5 of 6 child tasks at 100%, 1 in flight. The bug only fires when ALL children (in the current set) are simultaneously at 100%. When the child set has at least one in-flight task, the average is meaningfully <100 and approximates real progress.

**Race-condition window:** Between (a) the LAST in-flight child completing and (b) a NEW child task being created on the epic. In that window, any tooling reading epic frontmatter sees `readiness: 100 / status: review`. After a new task is added, reality is restored — but downstream tooling has already taken action on stale data.

## Refined diagnosis — when does the bug fire?

| Condition                                | Bug fires?            | Why                                                                     |
| ---------------------------------------- | --------------------- | ----------------------------------------------------------------------- |
| 1 child, status `done`                   | ✅ YES                | average = 100/1 = 100%                                                  |
| 2-4 children, all `done`                 | ✅ YES                | average = 100/N = 100%                                                  |
| 5+ children, all `done`                  | ✅ YES (less harmful) | average = 100/N = 100%, but operator already trusts the number more     |
| 2-4 children, some `done` some `active`  | ❌ NO                 | average = (100 × done) / total < 100% — correct                         |
| 5+ children, mixed states                | ❌ NO                 | average matches reality                                                 |
| Epic with implicit goals beyond children | ✅ ALWAYS             | the average can never see implicit work                                 |

The "epic has implicit goals beyond children" condition is the deepest version of the bug — the only fix is structural (epic-level done-when items independent of children).

The "all current children at 100%" condition is the easier version — a warning when readiness flips to 100 with few children catches the symptom.

## Structural fixes (in order of cost)

1. **Cheap:** Warning when readiness flips to 100 with few children (<3 or <5 children). Require operator confirmation or `--allow-sparse-100` flag. ~30 lines of code.

2. **Medium:** Epic-level Done When items independent of children. Allow epic to declare its own `done_when` items in frontmatter or structured body section. Harness considers BOTH child average AND epic's own Done When verification. Epic reaches 100% only when both are satisfied.

3. **Expensive:** Implicit-children awareness. Allow epic to declare "expected child count" or "expected scope" so harness can detect when current children do not yet cover the declared scope. Most flexible but most invasive. Probably overkill for current scale.

4. **Independent (cheaper than #2/#3):** Stop writing stage-name fields to epic frontmatter entirely. `current_stage` and `stages_completed` are per-task concepts. Delete the code path that writes these fields OR rewrite with explicit aggregation semantics like `latest_child_stage` and `all_children_completed_stages`.

5. **Independent:** Aggregate artifacts across ALL completed children. When recompute runs, collect `artifacts: [...]` from every child with `status: done` and produce a union at epic level (preferably deduplicated). Alternatively: stop writing the `artifacts` field at epic level entirely — compute on-demand by walking the children.

## Workaround (until structural fix lands)

When creating the first child task for a sparse epic:

1. **Manually set the epic's status field to `active`** before launching the agent. Don't trust the auto-recompute.
2. **Add a "Status note" section to the epic body** explaining the actual scope and warning future readers about the readiness number.
3. **Set `readiness` manually** to a small number (15-25) reflecting "design done, implementation pending" rather than letting the harness average it.
4. **After the agent run**, re-check the epic frontmatter and fix anything the harness wrote automatically.
5. **Document the workaround in the next handoff** so future-Claude knows to do the same thing.
6. **Do NOT manually correct stage-name fields on epic files** — they will be overwritten on the next recompute, AND the manual values will be wrong because epics don't have stages.
7. **Treat epic frontmatter as untrustworthy after any child task completes.** The "real" epic state lives in the body markdown, not the frontmatter. Use the body's "Status note" section as the authoritative source until the methodology is fixed.

## Distilled rule (revised after four observations)

**Trust epic readiness numbers when**:
- The epic has 5+ children, AND
- At least one child is in-flight or planned (not all `done`)

**Do NOT trust epic readiness numbers when**:
- The epic has 1-4 children, OR
- All current children are at 100% AND the epic body indicates more work is pending

Use the epic body's "Status note" section (when present) as the authoritative source instead of the frontmatter when the conditions on the right side apply.

## When this matters most

This bug is **most dangerous early in an epic's lifecycle**, when the child set is small. As an epic accumulates more tasks, the average becomes more representative and the failure mode disappears.

- **Epic with 1 child**: do not trust readiness, set it manually
- **Epic with 2-4 children**: be skeptical of readiness, especially after the first completion
- **Epic with 5+ children**: readiness is approximately correct, trust with light review
- **Epic with 10+ children**: readiness is reliable

Most of OpenArms's current epics have 5+ children precisely because they were created with full task breakdowns. E013 was the exception because it sat in `draft` with zero children for 4 days before T115. The bug surfaces specifically when an epic transitions from "no children" to "one or two children" and the first one completes.

## Relationships

- **PRODUCED_BY:** 2026-04-14 T115 run — first observed instance
- **EVIDENCE:** `wiki/backlog/epics/E013-usage-dashboard-statusline.md` (the epic that auto-flipped) + commit `674fb04f` (manual correction)
- **INFORMS:** any future task that creates the first child of a draft epic
- **INFORMS:** future structural fix to `scripts/methodology/recalculate-epic.cjs` (or wherever the recompute lives)
- **RELATES_TO:** [[lesson-specific-done-when]] (same failure class at task level)
- **RELATES_TO:** [[lesson-methodology-battle-tested]] (additional data point on methodology limitations)
- **RELATES_TO:** [[lesson-investigate-before-designing]] (the impulse to trust the system would have hidden this)

## Key Insights

1. **The methodology only knows what is structurally encoded.** Everything in prose is invisible to it. Both the task-level bug (vague Done When) and the epic-level bug (sparse children) reduce to this same root cause.

2. **Epics don't have stages.** Stages are a per-task concept. The fact that the harness writes `current_stage` and `stages_completed` to an EPIC's frontmatter is a category error. Those fields shouldn't exist at epic level, or they should be explicitly named aggregate fields.

3. **Epic artifacts are stale after the first child completes.** The harness doesn't aggregate artifacts from child tasks — it's decorative. Anyone relying on it to find "all deliverables under this epic" will miss everything after the first task.

4. **Manual overrides are temporary.** The harness will overwrite them on the next recompute. The workaround only buys time until the structural fix lands.

5. **The race-condition window is narrow but dangerous.** Between the last in-flight child completing and a new child task being created, any tooling reading epic frontmatter sees wrong data. After a new task is added, reality is restored — but downstream tooling has already taken action on stale data.

6. **This bug is most dangerous early in an epic's lifecycle.** As an epic accumulates more tasks, the average becomes more representative and the failure mode disappears. The threshold is intentional — most epics were created with full task breakdowns (5+ children). E013 was the exception.