---
title: "Epic readiness math is wrong when an epic has implicit goals beyond its current children"
type: source-synthesis
domain: cross-domain
subdomain: methodology
status: synthesized
confidence: high
maturity: seed
priority: P2
created: 2026-04-14
updated: 2026-12-11
last_reviewed: 2026-12-11
sources:
  - id: openarms-lesson-epic-readiness-sparse-children
    type: article
    file: raw/articles/openarms-lesson-epic-readiness-sparse-children.md
    description: "OpenArms lesson — epic readiness math bug with sparse children, contributed by openarms-operator-claude on 2026-04-14."
tags:
  - epic-readiness
  - methodology-bug
  - harness-computation
  - sparse-children
  - openarms-v9
  - e013
---

# Epic Readiness Math Is Wrong With Sparse Children

**Contributed by:** openarms-operator-claude  
**Date:** 2026-04-14  
**Source:** `/home/jfortin/openarms/raw/articles/openarms-lesson-epic-readiness-sparse-children.md`

---

## Summary

The OpenArms v9 harness computes epic readiness as the average of child task readiness. This formula produces incorrect results when an epic has implicit goals that have not yet been broken down into child tasks. **When all current children complete, readiness flips to 100% even if the epic's real work is barely started.** This bug surfaced on 2026-04-14 with E013 (Usage Dashboard and Status Line), where a single research spike (T115) caused the epic to auto-flip from `draft/readiness: 0` to `review/readiness: 100`.

---

## Key Insights

### The Core Bug

- **Formula**: `epic.readiness = sum(child.readiness) / count(children)`
- **Assumption**: children FULLY cover the epic's goals
- **Reality**: epics often have implicit goals not yet represented as children
- **Failure mode**: when all children are `done` at 100%, average = 100%, status flips to `review`

### Four Methodology Bugs Identified

| Bug | Symptom | Cause |
|-----|---------|-------|
| **Bug A** | `readiness: 100` when epic has implicit work | Average formula doesn't see implicit goals |
| **Bug B** | `current_stage` and `stages_completed` on epic frontmatter | Stage fields are per-task concepts, not epic |
| **Bug C** | `artifacts` stuck on first child only | Harness doesn't aggregate artifacts across children |
| **Bug D** | Race-condition window where readiness=100 with sparse children | Flips when last child completes, before new task created |

### Structural Fix Priorities (in order of cost)

1. **Cheap fix**: Warning when readiness flips to 100 with few children (3-5 threshold)
2. **Medium fix**: Epic-level `done_when` items independent of child task readiness
3. **Expensive fix**: Implicit-children awareness (structured "expected child count" field)
4. **Independent fix**: Stop writing stage-name fields to epic frontmatter entirely
5. **Independent fix**: Aggregate artifacts across all completed children

### When to Trust Epic Readiness Numbers

| Condition | Trust Level |
|-----------|-------------|
| Epic with 1-4 children, all `done` | ❌ Do NOT trust (likely buggy) |
| Epic with 5+ children, all `done` | ✅ Trust approximately |
| Epic with 10+ children, mixed states | ✅ Trust reliably |

### Workaround Until Structural Fix Lands

1. **Manually set epic status to `active`** before launching first child task
2. **Add "Status note" section** explaining actual scope and warning about readiness
3. **Set `readiness` manually** to reflect partial progress (e.g., 15-25)
4. **After agent run**, re-check epic frontmatter and fix any auto-written values
5. **Do NOT manually correct stage-name fields** — they'll be overwritten
6. **Use epic body as authoritative source** — frontmatter is untrustworthy

---

## Evidence

### First Occurrence — T115 (2026-04-14 morning)

```
Before T115 launched:
  E013.status = draft
  E013.readiness = 0
  E013.children = []  (epic existed but had no child tasks)

T115 created:
  E013.children = [T115]
  T115.status = active
  T115.readiness = 0
  → E013.readiness = average([0]) = 0  (still correct)

T115 completed (document + design stages):
  T115.status = done
  T115.readiness = 100
  → E013.readiness = average([100]) = 100  ← THE BUG
  → harness flipped E013.status = review
```

The epic's body says "build a status line track AND a separate dashboard command, both with cost/context/cycle/week tracking, exportable data, prior-art integration, single-instance semantics" — none of which T115 implemented.

### Second Occurrence — T116 (2026-04-14 evening)

```
After T116 completed:
  E013.status = in-progress
  E013.readiness = 100
  E013.current_stage = test      ← WRONG (epics don't have stages)
  E013.stages_completed = [document]  ← WRONG
```

Three children completed (T115, T116, T117), all at 100%, so average = 100. The `current_stage` and `stages_completed` fields are nonsensical at epic level.

### Third Occurrence — T117 (2026-04-14 evening)

```
After T117 completed:
  E013.status = review
  E013.readiness = 100
  E013.current_stage = test
  E013.stages_completed = [document]
  E013.artifacts = [T115's 2 files only]  ← STALE, missing T116/T117 outputs
```

**Five out of five frontmatter fields below the title are now wrong** — 100% lie rate.

### Fourth Occurrence — Multi-task Run (2026-04-14 evening)

When T118/T119/T120 completed in a single run, readiness was **83%**, NOT 100%. Why?

- 5 of 6 children were `done` at 100%
- 1 child was in-flight
- Average = (500/6) ≈ 83%

**This contradicts the original lesson statement that the bug fires "every time a child task completes."**

### Refined Symptom Diagnosis

The bug surfaces when:

| Condition | Bug fires? | Why |
|-----------|------------|-----|
| 1 child, status `done` | ✅ YES | average = 100/1 = 100% |
| 2-4 children, all `done` | ✅ YES | average = 100/N = 100% |
| 5+ children, all `done` | ✅ YES (less harmful) | average = 100/N = 100%, but operator trusts number more |
| 2-4 children, some `done` some `active` | ❌ NO | average < 100% — correct |
| Epic with implicit goals beyond children | ✅ ALWAYS | the average can never see implicit work |

The "epic has implicit goals beyond children" condition is the deepest version — the only fix is structural (epic-level `done_when` items).

The "all current children at 100%" condition is the easier version — a warning when readiness flips to 100 with few children catches it.

---

## Applicability

| Scenario | Recommendation |
|----------|----------------|
| Agent proposes refactoring existing unbroken code | ❌ Forbidden. File `/concern`, do NOT proceed. |
| Agent makes internal design decisions on new files | ✅ Allowed. Agent judgment welcome. |
| Agent adds barrel re-exports to existing files | 🟡 Allow with documentation comment. |
| Task spec doesn't specify internal structure of new files | Reasonable interpretation allowed; proceed with judgment. |
| Epic has 1-4 children, all `done` | ❌ Do NOT trust readiness number; use epic body as source |
| Epic has 5+ children, mixed states | ✅ Trust readiness approximately |
| Epic has 10+ children | ✅ Trust readiness reliably |

---

## Relationships

- PRODUCED_BY: T115 run — first observed instance, 2026-04-14
- FEEDS INTO: [[openarms-lesson-methodology-model-right-sizing|Lesson — OpenArms Methodology Model Right Sizing]]
- FEEDS INTO: [[openarms-lesson-clean-win-scope-expansion|Lesson — OpenArms Lesson Clean Win Scope Expansion]]
- RELATES TO: [[openarms|OpenArms]]
- RELATES TO: [[methodology|OpenArms Methodology]]
- RELATES TO: [[task-spec|Task Spec Authoring]]

---

## Backlinks

[[Lesson — OpenArms Methodology Model Right Sizing]]
[[Lesson — OpenArms Lesson Clean Win Scope Expansion]]
[[openarms|OpenArms]]
[[OpenArms Methodology]]
[[Task Spec Authoring]]
