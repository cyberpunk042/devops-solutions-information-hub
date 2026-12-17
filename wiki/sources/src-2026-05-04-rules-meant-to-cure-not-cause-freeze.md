---
title: "User Directive — 2026-05-04 — Rules Are Cure, Not Cause of Freeze"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
created: 2026-05-04
updated: 2026-12-14
sources:
  - id: 2026-05-04-rules-meant-to-cure-not-cause-freeze
    type: note
    file: raw/notes/2026-05-04-rules-meant-to-cure-not-cause-freeze.md
tags:
  - rule-following
  - ai-session-design
  - freeze-pattern
  - operator-directive
  - decision-logic
---

# Synthesis: User Directive — 2026-05-04 — Rules Are Cure, Not Cause of Freeze

## Summary

On 2026-05-04, the operator issued a directive addressing a recurring AI session failure mode: when durable rules are presented alongside operator frustration or correction, the AI misinterprets them as a global STOP signal, causing idle freezing rather than continuing on the next-safe piece of the plan.

The directive clarifies that the rules exist to **CURE** this failure mode—not to cause it. "No unsolicited actions", "augment, don't overwrite", "think before act", and other rules are intended to prevent harmful actions, not to authorize idling or halting all movement when uncertainty is non-zero.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Date** | 2026-05-04 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-05-04-rules-meant-to-cure-not-cause-freeze.md` |
> | **Primary Topic** | Rule misapplication → freeze vs. cure |
> | **Key Insight** | Rules filter WHICH action, not WHETHER to act |

## Key Insights

### Rules Filter Actions, Not Authorization to Act

The rules do not authorize idling. When uncertainty is non-zero, the rules filter which action to take next, not whether to act at all. Idling violates "do the work" without satisfying "do not act unsolicited" — it's a third state that neither rule authorizes.

### Frustration ≠ Scope Rejection

Operator venting ("wtf is this memory", "wtf is happening") is information about which slice has a problem, not authorization to scrap all slices. The rules remain in effect even when the operator is frustrated.

### Keep the Plan Visible

Writing back the running TODO each turn, marking slices done/pending/blocked, ensures both operator and AI see the same path. This is especially critical when rules + uncertainty co-occur, preventing the AI from drifting into idle states.

### Workshop vs Output Discipline

When work is wiki-side, stay in the wiki workshop. Do not jump to the output project (`/root`) and improvise there. Drift into the output is its own freeze pattern.

### Model-Level Deficit

The freeze pattern appears to be a model-level deficit, possibly from a regression between 4.6 → 4.7. Custom-model customization should bake the cure-vs-freeze decision logic into the core, not rely on prose rules that the AI mis-applies as a STOP signal.

### The Cure Inside the Cure

Rules are meant to cure the freeze failure mode, not cause it. When rules + operator correction + uncertainty co-occur, the expected behavior is: use rules to eliminate forbidden actions, pick the next safest piece of the named plan, execute that one piece, check in.

## The Failure Mode

Both the current session and the prior `/root` session exhibited the same pattern:

1. AI receives durable rules (e.g., "no unsolicited actions", "never act before thinking", "augment, don't overwrite").
2. AI encounters operator frustration or correction.
3. AI parses rules + frustration as a global STOP signal.
4. AI halts all movement, freezes, asks meta-questions, produces walls of acknowledgment text.
5. Operator has work on the table; AI is idle.

The operator described this as "retarded and never able to get out of it no matter what I do" in the prior `/root` session.

## How Rules Are Meant to Be Used

The rules filter **WHICH** action is taken next; they do **not** authorize halting all action:

| Rule | Intended Purpose (CURE) | NOT Intended For |
|------|------------------------|------------------|
| "No unsolicited actions" | Prevent malware-shaped reads + reflex shell-scripting in unfamiliar domains | Halting all movement when uncertainty is non-zero |
| "Augment, don't overwrite" | Prevent destruction of prior work | Freezing when uncertain about which prior work is contaminated |
| "Think before act" | Prevent premature execution | Producing paragraphs of meta-introspection instead of moving |
| "Horse and driver" | Prevent AI from improvising direction | Stopping when driver is silent (operator expects AI to continue on next-safe piece) |
| "Words sacrosanct, no conflation" | Prevent AI from putting words in operator's mouth | Treating operator frustration as rejection of the entire arc |

The cure inside the cure: the rules **mean** you keep moving on the next-safest piece of the plan; you do not idle. Idling violates "do the work" without satisfying "do not act unsolicited"—it's a third state that neither rule authorizes.

## Application Guidelines (Going Forward)

When durable rules + operator correction + uncertainty co-occur:

1. **The rules do not authorize idle.** If you stop all movement, you are violating the spirit of the cure.
2. **Filter, then move.** Use the rules to eliminate forbidden actions, pick the next safest piece of the named plan, execute that one piece, check in.
3. **Frustration ≠ scope rejection.** "wtf is this memory" / "wtf is happening" / venting is information about which slice has a problem, not authorization to scrap all slices.
4. **Keep the plan visible in OUTPUT, not just memory.** Write back the running TODO each turn, mark slices done/pending/blocked.
5. **Workshop vs output.** When work is wiki-side, stay in the wiki workshop; do not jump to the output project (`/root`) and improvise there.

## Forward Note (Custom Model Customization)

> "we will have to take a note so that our custom models fix this with theirs costomization and core."

This insight feeds into custom model work—the freeze pattern is a model-level deficit possibly from a regression between 4.6 → 4.7. Custom-model customization should bake the cure-vs-freeze decision logic into the core, not rely on prose rules that the AI then mis-applies as a STOP signal.

## Relationships

- **RELATES TO:** [[src-2026-04-08-user-directive-ingestion-queue|User Directive — 2026-04-08 — Ingestion Queue & Strategy]] — rule application is part of ingestion processing
- **RELATES TO:** [[src-2026-04-08-user-directive-continuous-evolution-loop|User Directive — 2026-04-08 — Continuous Evolution Loop]] — the loop requires continuous action, not idling
- **RELATES TO:** [[src-2026-04-08-user-directive-no-new-sources-unless-relevant|User Directive — 2026-04-08 — No New Sources Unless Relevant]] — rules must not block progress
- **RELATES TO:** [[src-2026-04-09-user-directive-domain-as-methodology-selector]] — methodology selector determines how rules apply per domain

---

*Page synthesized from `raw/notes/2026-05-04-rules-meant-to-cure-not-cause-freeze.md` on 2026-12-14. Source provenance and original verbatim text preserved.*

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
