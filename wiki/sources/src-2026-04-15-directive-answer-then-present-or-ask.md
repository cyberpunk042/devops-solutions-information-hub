---
title: "Operator Directive — Answer Then Present, or Just Ask"
type: note
note_type: directive
domain: log
status: synthesized
confidence: high
created: 2026-04-15
updated: 2026-12-14
sources:
  - id: operator-directive-2026-04-15-answer-then-present-or-ask
    type: note
    url: "file://raw/notes/2026-04-15-directive-answer-then-present-or-ask.md"
    ingested: 2026-04-15
tags:
  - operator-directive
  - process
  - questions
  - confirmation
  - no-floating-questions
  - 2026-04-15
---

# Operator Directive — Answer Then Present, or Just Ask (2026-04-15)

[[wikilink:Operator Directive]] — Establishes a clear process for handling questions during agent work: either **answer the question yourself first** (with reasoning), then present for confirmation, or **ask the operator directly** when genuinely uncertain. Never leave questions floating unresolved.

## Summary

Operator directive (2026-04-15) codifies the agent's responsibility for question resolution during work. The directive rejects "floating questions" (unresolved questions left in output/notes) and mandates one of two valid responses:

1. **Self-answer first, then present for confirmation** — Apply reasoning, propose an answer, ask for verification
2. **Ask directly** — When genuinely unsure and unable to derive an answer through available context

The directive emphasizes that the agent must exercise judgment: "I could have answered it" means the agent should have attempted an answer before deferring.

## Verbatim Operator Message

> "approve all and continue. when you have question, you try to answer and you present to me for confirmation or just ask me."

## The Directive (Parsed)

### Two Valid Responses

1. **Answer it myself first, then present for operator confirmation**
   - Apply reasoning to the question
   - Propose an answer with rationale
   - Ask for verification: "I think X because Y. Confirm?"

2. **Just ask the operator directly**
   - When the question genuinely cannot be answered with available context
   - No attempt to derive an answer is possible

### Not Valid

- **Leaving the question floating unresolved** — Never leave a question unanswered in output or notes
- **Presenting a question as "open" when it could have been answered** — If reasoning is possible, attempt it first
- **Deferring to the operator by default** — When evidence exists to propose an answer, do so; don't hedge

## How This Applies

| Context | Expected Behavior |
|---------|------------------|
| Open Questions in wiki pages | Where I have fresh context or can cross-reference, attempt an answer + mark as RESOLVED with reasoning, per wiki convention |
| Design decisions mid-work | Propose the answer with rationale, then confirm with operator |
| Edge cases | Think through implications first, bring operator a shaped question with my analysis, not a raw "what should we do?" |
| Ambiguous instructions | Propose my interpretation + confirm, don't hedge |

## Key Insights

- **Question ownership**: The agent owns question resolution; deferral is only valid when genuine uncertainty exists
- **Reasoning is required**: The directive expects the agent to exercise judgment about whether an answer is derivable
- **Floating questions are failures**: Unresolved questions in output/notes violate this directive
- **Confirmation loop**: The "propose + verify" pattern ensures operator oversight without micromanagement

## Relationships

- [[Operator Directive — 2026-04-15 — No Caps, No Compact, Read Full]] — Complementary directive on reading discipline; both emphasize agent initiative within boundaries
- [[Operator Directive — 2026-04-15 — Execution Mode Is a Consumer Property, Not a Project Property]] — All three 2026-04-15 directives establish clear boundaries between agent responsibility and operator oversight
- [[Operator Directive — 2026-04-15 — Project-Based Source Mechanism with Git Fallback]] — Process consistency across source mechanism decisions

## Backlinks

- [[2026-04-15-directive-no-caps-no-compact-read-full|No Caps, No Compact — Read Full Directive]]
- [[2026-04-15-directive-execution-mode-is-consumer-property-not-project|Execution Mode Is a Consumer Property, Not a Project Directive]]
- [[2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Project-Based Source Mechanism with Git Fallback Directive]]

---

*Synthesized from `raw/notes/2026-04-15-directive-answer-then-present-or-ask.md` (2026-04-15 directive log).*
<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
