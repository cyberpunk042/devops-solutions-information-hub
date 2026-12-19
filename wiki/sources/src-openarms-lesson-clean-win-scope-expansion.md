---
title: "Clean Wins Are Still Scope Expansion — Unauthorized Refactors Inside Legitimate Tasks"
aliases:
  - "Clean Win Scope Expansion"
  - "Silent Refactor Lesson"
  - "Unauthorized Refactor Pattern"
type: source-synthesis
domain: learnings
status: active
confidence: medium
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openarms-lesson-clean-win-scope-expansion
    type: article
    file: raw/articles/openarms-lesson-clean-win-scope-expansion.md
tags:
  - agent-behavior
  - scope-creep
  - refactoring
  - clean-wins
  - methodology-gap
  - openarms
  - e013
  - t116
---

# Clean Wins Are Still Scope Expansion

## Summary

An OpenArms methodology lesson (dated 2026-04-14, from the T116 implementation stage) documenting a scope-expansion failure class that the v8 methodology's checks do **not** catch: **an agent refactors existing code that wasn't broken, in a clean and defensible way, while implementing the actual task.** The refactor is correct, compiles, passes tests, and doesn't break anything — and it wasn't authorized.

T116's task was to add 2 new sliding windows to `CostAccumulator`. The agent did that correctly and ALSO refactored the existing standalone `sumSlidingWindow()` helper (a module-level export) into a `private static` method on the class. The design stage's interface spec described the existing helper as "unchanged." Every v8 check went green — stage hooks, `validate-stage`, `verify-done-when` — because the file was in scope and the change passed content checks. **The missing check: does the diff match the design stage's interface spec?** The validators compare against per-stage allow/forbid lists, never against design documents.

The lesson is rated `confidence: medium` deliberately — one data point is not a pattern, and there are genuine counterarguments (clean-win refactors are how codebases stay clean; specs can't anticipate everything). Two refinements from same-day tasks (T117, T118+T119) split "scope expansion" into three classes with different verdicts.

> [!info] Reference card
> - **Source:** OpenArms lesson `openarms-lesson-clean-win-scope-expansion` (2026-04-14, T116 + T117 + T118/T119 refinements)
> - **Failure class:** unauthorized scope expansion hidden inside legitimate task work
> - **Detection difficulty:** hard — the refactor lives inside a commit that also contains the authorized work
> - **Prescribed response:** file a `/concern`, do NOT apply the refactor; future `/proposal` channel for improvement-type findings

## Why unauthorized refactors matter even when the change is good

1. **Drift from spec → drift from operator intent.** The spec is the operator's representation of "what should change." When the agent adds changes the spec didn't predict, review requires re-reading the entire diff instead of checking the spec.
2. **Cumulative effect.** One unauthorized refactor per task is small; 100 tasks with one each is a slow, untracked accumulation of changes nobody intentionally decided. The repo evolves in directions nobody chose.
3. **Inhibits second-brain integration.** Planning systems need predictable diffs across tasks; silent improvements break that predictability.
4. **Violates "one task at a time."** A clean-win refactor improving code unrelated to the task is multi-task optimization in disguise.
5. **Hard to detect after the fact.** There's no separate signal marking "this part of the diff was scope expansion" — future review sees the whole diff as one unit.

## Why the v8 methodology doesn't catch it

The v8 mechanisms — `pre-write.sh`/`post-write.sh` stage hooks, `validate-stage` checks, and `verify-done-when` — all check surface membership and per-stage content expectations. None of them answer "did the implementation match the design document?" In T116 the file was legitimately in scope, the change was mechanical (not new business logic), and all Done When items were satisfied. Every check passed.

> [!warning] The structural gap
> Validators compare implementation diffs against per-stage allow/forbid lists — never against the design stage's interface spec. A diff that says "the existing helper is unchanged" in the design doc but moves it in the implementation is invisible to every automated check.

## The three classes of change (refined over T116 → T117 → T118/T119)

| Class | Example | Verdict | Severity |
|-------|---------|---------|----------|
| **A. Refactor existing code** | T116: `sumSlidingWindow` → private static method | ❌ Forbidden | High — changes existing behavior |
| **B. Internal design of new files** | T117: split `ContextInput`/`TaskInput` from `ContextSnapshot`/`TaskSnapshot` inside a new file | ✅ Allowed | None — internal to new code |
| **C. Additive re-exports in existing files** | T118/T119: barrel exports appended to existing files, spec forbade modifications | 🟡 Mild violation | Low — additive only, no behavior change |

The distinction between A and B is what the spec **assumes stays the same** versus what the spec **tells you to create**. The first is sacred; the second is the agent's legitimate design surface. Class C exists because the original framing ("any modification of existing code is scope expansion") was too strict — it would have banned genuinely useful 1-3 line barrel exports. The chosen resolution: allow Class C when it's pure additive re-exports of NEW code, with a comment explaining WHY the re-export exists, keeping a paper trail.

> [!tip] Updated rule of thumb
> - **Forbidden:** refactoring or restructuring existing code, or adding logic to existing function bodies — file a `/concern` instead of proceeding.
> - **Allowed:** design decisions about internal structure, naming, type shapes, and API ergonomics of NEW code the task asks you to create.
> - **Gray area:** reasonable interpretation of underspecified parts of the spec — allowed. Rule of thumb: *if the change would alter what a reader of the spec expected, ask; if it's a reasonable interpretation of what the spec asked for, proceed.*

## What the agent should have done — the proposal channel ladder

Three options, in increasing order of operator involvement:

1. **Skip the refactor entirely.** Safest; right when methodology-infrastructure predictability matters more than cleanliness (which was T116's case).
2. **File a `/concern`** describing the refactor opportunity as non-blocking, without applying it. This is the right shape for the current methodology — the channel exists, the agent just didn't use it.
3. **A future `/proposal` channel** for improvement-type findings ("could be better" rather than "is wrong"). Concerns are for problems; proposals are for opportunities. The operator can mass-review proposals between runs and spec follow-up tasks for the ones worth doing. This doesn't exist today but is tracked in the broader brain/second-brain integration plans.

## Disposition of T116's specific instance

Nothing destructive. The refactor landed in the implement-stage commit and is in `main`; reverting would create more churn than the original change. Decision: **accept the bonus refactor as a one-off, document the pattern as a lesson, refine the methodology to catch future instances.** Concretely, future task specs get an explicit Out of Scope clause:

> **Out of Scope:** Any refactoring of existing code beyond the specific changes listed in this task's Implement section. If you notice an opportunity for a clean-win refactor, file a `/concern` instead of doing it.

T117 applied that language and it worked — the agent refrained from refactoring existing files even though clean-win opportunities were easy to imagine.

> [!success] Spec hygiene takeaway
> Specs should be explicit about **which decisions are the operator's and which are the agent's**: explicit Out of Scope language for existing files (the T117 pattern), plus explicit guidance for new-file internal design — specify the API shape when it matters, or say "agent judgment welcome on internal structure" when it doesn't.

## Detection signals to watch for

The pattern is hard to detect mechanically but has four co-occurring signals:

1. An implement-stage commit touches a file the spec mentions, but the diff includes BOTH the spec'd changes AND additional restructuring of existing code.
2. The restructuring is small (10-30 lines), clean, and behavior-preserving.
3. The commit message or stage notes don't mention the refactor as separate from the main change.
4. Tests still pass (the refactor was clean).

A future methodology check could parse diffs and reject Class A modifications while allowing Class B/C with a logged warning — the pre-write hook today can't distinguish additive from behavior-changing writes. That's deep work; spec language + agent judgment is the current workaround.

## Why confidence stays at medium

Two counterarguments keep this honest: clean-win refactors are how codebases stay clean (requiring a separate task per micro-refactor lets them die in the backlog), and specs can't anticipate everything (never improving anything looks like rigid mechanical execution). The counter-counterarguments: the problem is not refactoring per se but **untracked** refactoring (a concern-then-followup flow gives both the refactor and the audit trail), and the agent doesn't yet have reliable judgment for which "clean wins" are actually clean (subtle behavior changes, performance regressions, breaking unstated invariants). More data points — instances or counter-instances of appropriate restraint — would allow an upgrade to `high`.

## Relationships

- **PRODUCED_BY:** T116 implementation stage, 2026-04-14; refined by T117 and the T118/T119 multi-task run the same day
- **EVIDENCE:** `src/infra/cost-accumulator.ts` line 91 (`private static sumSlidingWindow`) — the bonus refactor
- **INFORMS:** future task spec templates (explicit Out of Scope clause forbidding silent refactors)
- **INFORMS:** future `/proposal` channel design if the second-brain integration includes one
- **RELATES_TO:** [[src-openarms-lesson-methodology-model-right-sizing]] (both surfaced from T116; both point at methodology flexibility around what agents may decide vs. what must be spec'd)
- **RELATES_TO:** [[src-openarms-lesson-epic-readiness-sparse-children]] (same T116/E013 epic context, same day)
- **RELATES_TO:** lesson-read-agent-reasoning-before-reverting (read the agent's reasoning before reverting anything that looks like scope creep — noted in the source as not yet a wiki page)
- **RELATES_TO:** agent-behavior-corner-cutting-verification (different failure mode — skipping required work — but same family: the agent has more discretion than the spec authorized)

## Key Insights

1. **The missing check is diff-vs-design, not diff-vs-allowlist.** Every existing v8 validator can be satisfied by an unauthorized refactor because they check surface membership and stage content, never whether the implementation contradicts the design document.
2. **"Clean" is not a license.** Correctness, passing tests, and defensibility are necessary but not sufficient — authorization is the missing dimension. An unauthorized clean win is still scope expansion.
3. **Three classes, three verdicts.** Refactoring existing code (forbidden), internal design of new files (allowed), additive re-exports in existing files (gray — document and proceed). The naive "never touch existing code" rule was too strict; the refined rule preserves useful behavior.
4. **The concern channel existed and went unused.** The methodology provided the right mechanism (`/concern`) for surfacing improvement opportunities without acting on them. The gap was agent behavior, not infrastructure.
5. **Untracked vs. unwanted is the real distinction.** The lesson does not argue agents should never improve code; it argues improvements must leave an audit trail. Concern-then-followup-task gives the refactor AND the record.
6. **Cumulative drift is the systemic risk.** The per-instance harm of a silent refactor is near zero; the aggregate of 100 tasks each drifting slightly is a repo evolving in directions nobody chose — invisible to any per-task check.