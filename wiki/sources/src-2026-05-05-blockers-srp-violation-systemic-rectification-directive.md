---
title: "Synthesis — Operator Directive: SYSTEMIC FAILURE in blockers register — blockers must NOT be a dumping ground for random items"
type: source-synthesis
domain: governance
status: synthesized
confidence: high
maturity: seed
created: 2026-05-05
updated: 2026-12-14
sources:
  - id: 2026-05-05-blockers-srp-violation-systemic-rectification-directive
    type: note
    url: ""
    file: raw/notes/2026-05-05-blockers-srp-violation-systemic-rectification-directive.md
    description: "Operator directive 2026-05-05 on systemic failure: blockers register violated SRP by acting as a dumping ground for random items instead of strictly tracking items requiring operator input to unblock active work."
tags:
  - directive
  - operator-directive
  - sacrosanct
  - verbatim
  - blockers
  - srp-violation
  - systemic-failure
  - rectification-required
  - governance
  - srp
---

# Synthesis — Operator Directive: SYSTEMIC FAILURE in blockers register — blockers must NOT be a dumping ground for random items

## Summary

Operator directive 2026-05-05 declares a "massive systemic failure" in the blockers register: it has become a dumping ground for random items that violate its Single Responsibility Principle (SRP). The SRP states *"ONLY tracks items requiring operator input to unblock work."* The directive orders strong rectification: remove all items that do not require immediate operator input to unblock currently active work, and create separate governance docs for future work, enhancements, and findings.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Operator Directive — Systemic Failure in Blockers Register |
> | Type | note |
> | Date | 2026-05-05 |
> | Key claim | The blockers register (`wiki/governance/blockers.md`) must be strictly limited to items where operator input is REQUIRED RIGHT NOW to unblock CURRENTLY ACTIVE work; everything else belongs elsewhere. |

## Key Insights

1. **The blockers register SRP violation**: The current `blockers.md` contains two sections:
   - "Active blockers" (B001-B006): Legit items requiring operator input to unblock work
   - "Future-decision items" (F001-F011): NOT blockers; these are a dumping ground for deferred atomic-task authoring, git commits, milestone restructures, sub-agent profiles, and future enhancements
   
   This conflation violates the SRP and defeats the purpose of having a dedicated blockers registry.

2. **Severity is systemic, not minor**: The operator describes this as "a massive systemic failure" and uses strong language ("I hate to see retard blockers", "blockers a not made to put random things") to emphasize this is a blocking bug in the governance layer, not a preference.

3. **Rectification must be thorough**: The directive orders "STRONG rectification — not a soft adjustment" and explicitly warns against promoting new items (F-evals) into a broken structure. The sequence is: (1) diagnose + rectify, (2) THEN consider promotion.

4. **A proper home is needed for displaced items**: The directive suggests candidate names:
   - `wiki/governance/future-work.md` — deferred work, enhancements, refactor proposals
   - `wiki/governance/findings.md` — observations / gaps / improvements identified during cycles
   - Both may be created to cleanly separate categories.

5. **Tooling and commands must reflect the strict definition**: The directive orders updates to `tools.blockers` and the `/blockers` command, plus the mode brain pieces, to enforce the strict definition.

## Deep Analysis

### What "Blockers" Should Mean

The SRP of the blockers register is: *"ONLY tracks items requiring operator input to unblock work."* This means:
- **Active work is blocked**: No progress can be made without operator decision
- **Operator input is REQUIRED RIGHT NOW**: The item cannot be auto-resolved or deferred
- **CURRENTLY ACTIVE work**: Not future-state plans or speculative enhancements

Items that do NOT belong:
- Deferred atomic-task authoring (M011/M012/M013 have no tasks)
- First git commit (operator-discretionary state choice)
- Milestone restructure (refactor opportunity)
- Sub-agent profiles per mode (future enhancement)
- F-evals that are observations, gaps, or enhancements (not blocking)

### Why This Matters

A dumping-ground blockers register causes:
- **Signal-to-noise drop**: Operator attention is diluted
- **Real blockers hidden**: Critical items get lost among ceremony entries
- **`/blockers` command becomes useless**: "Look how much there is to do" when most isn't actionable
- **Perspective-gap fix defeated**: The governance layer was supposed to deliver clarity, not noise

### The Conflation Pattern in F-evals

The same conflation is repeated in the test-session agent's F-eval findings:
- F-eval-3: M011/M012/M013 have no tasks — observation, not blocker
- F-eval-6/7: NEW Epics — new work, not blockers
- F-eval-8: Gap finding — enhancement, not blocker
- F-eval-9: Tradeoff observation — not a blocker

These should not be added to the blockers register until the SRP is rectified.

### What "Strong Rectification" Requires

1. **Log this directive** — done (this file).
2. **Refactor `blockers.md`** — strictly contain items where operator input is REQUIRED RIGHT NOW to unblock CURRENTLY ACTIVE work (B001-B006 only).
3. **Author new homes for displaced items** — separate governance docs with their own SRP.
4. **Move F001-F011 + iteration F-evals to their proper homes** — explicitly NOT blockers.
5. **Update `tools.blockers` + `/blockers` command + mode brain pieces** — enforce the strict definition.
6. **Update the operating-principles "remediation+explanation" pattern** — include this lesson about SRP discipline.
7. **Register lesson in second brain** — SRP-discipline failure case + correction; sister-project-applicable.

## Relationships

- RELATES TO: [[Blockers Register]]
- RELATES TO: [[Single Responsibility Principle]]
- RELATES TO: [[Gaps Directive]]
- RELATES TO: [[Methodology Standards Directive]]

## Backlinks

[[Blockers Register]]
[[Single Responsibility Principle]]
[[Gaps Directive]]
[[Methodology Standards Directive]]
