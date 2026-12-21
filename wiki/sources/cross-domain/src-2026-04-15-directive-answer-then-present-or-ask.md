---
title: "Synthesis — Operator Directive (2026-04-15): Answer Then Present-For-Confirmation, or Just Ask — the No-Floating-Questions Rule and the Open-Questions Resolution Convention"
aliases:
  - "Synthesis — Operator Directive (2026-04-15): Answer Then Present, or Just Ask"
  - "Answer-Then-Present Directive (2026-04-15)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: directive-2026-04-15-answer-then-present-or-ask
    type: directive
    file: raw/notes/2026-04-15-directive-answer-then-present-or-ask.md
    title: "Operator directive — answer questions then present for confirmation, or just ask (2026-04-15)"
    description: "Verbatim operator directive establishing a standing process rule for every question the agent meets during work: either (1) answer it myself first and present the answer with rationale for operator confirmation, or (2) ask the operator directly when I genuinely cannot derive an answer. Explicitly invalid: leaving a question floating unresolved in output or notes, presenting an answerable question as 'open', or deferring to the operator by default when there is enough evidence to propose an answer. Applies to wiki Open Questions (attempt an answer and mark RESOLVED with reasoning where fresh context or cross-references exist), mid-work design decisions (propose answer + rationale, then confirm), edge cases (bring a shaped question with analysis, not a raw 'what should we do?'), and ambiguous instructions (propose interpretation + confirm, don't hedge). Logged per the verbatim-always feedback rule as a standing process directive."
    ingested: 2026-04-15
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - process-rule
  - open-questions
  - confirmation
  - no-floating-questions
  - decision-making
  - agent-discipline
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-15-directive-no-caps-no-compact-read-full|Synthesis — Operator Directive (2026-04-15): No Caps, No Compact, No Conflate, Read Full]]"
      - "[[src-2026-04-13-obsidian-zero-coverage-directive|Synthesis — Operator Directive (2026-04-13): Obsidian Near-Zero Link Coverage]]"
---

# Synthesis — Operator Directive (2026-04-15): Answer Then Present-For-Confirmation, or Just Ask

## Summary

A sacrosanct verbatim operator directive issued 2026-04-15 that converts the agent's handling of questions into a two-option standing rule: **"when you have question, you try to answer and you present to me for confirmation or just ask me."** The raw note expands the directive into an explicit validity table. Valid responses to a question met during work: (1) **answer it myself first, then present the answer for operator confirmation** — "I think X because Y. Confirm?"; (2) **ask the operator directly** when the agent genuinely does not know and cannot derive an answer. Explicitly invalid: leaving the question floating unresolved in output or notes; presenting a question as "open" when the agent could have answered it; and deferring to the operator by default when there is enough evidence to propose an answer. The note grounds four application domains: Open Questions in wiki pages (where fresh context or cross-references exist, attempt an answer and mark it RESOLVED with reasoning, per wiki convention), design decisions mid-work (propose the answer with rationale, then confirm), edge cases (think through implications first; bring the operator a shaped question with analysis, not a raw "what should we do?"), and ambiguous instructions (propose the interpretation and confirm — don't hedge). The directive was logged per the standing `feedback_verbatim_always` rule (verbatim in `raw/notes/` BEFORE acting) and is framed in the note as a standing process rule going forward, not a one-off correction.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/notes/2026-04-15-directive-answer-then-present-or-ask.md` (44 lines, read in full) |
> | Type | Operator directive (verbatim, logged BEFORE acting per the verbatim-always rule) |
> | Date | 2026-04-15 |
> | Precondition | "approve all and continue." — issued mid-work with standing approval already given |
> | Key claim | A question is never allowed to float: derive the answer and present it for confirmation, or ask directly — default-deferral is explicitly invalid |

## Verbatim Operator Directive (Sacrosanct)

> "approve all and continue. when you have question, you try to answer and you present to me for confirmation or just ask me."

## The Two Valid Responses (and the Three Invalid Ones)

> [!success] What the directive makes valid
>
> 1. **Answer it myself first, then present the answer for operator confirmation.** The agent does the reasoning work, states its proposed answer with rationale, and asks for confirmation.
> 2. **Ask the operator directly.** Reserved for genuine ignorance — the agent cannot derive an answer from available evidence.

> [!warning] What the directive makes invalid
>
> - Leaving the question **floating unresolved** in output or notes.
> - Presenting a question as "open" **when the agent could have answered it**.
> - **Deferring to the operator by default** when there is enough evidence to propose an answer.

## Key Insights

1. **The rule is about where reasoning effort lands, not about who decides.** The operator keeps final confirmation; the agent keeps the reasoning. The failure mode the directive names is not wrong answers — it is *unattempted* answers: questions parked as "open" that the agent had enough evidence to resolve. The confirmation loop stays intact; what dies is default-deferral.

> [!tip] The Durable Rule
>
> When a question arises during work and the agent has enough evidence to propose an answer, it must propose one — answer-then-confirm or direct-ask are the only valid moves. A floating unresolved question is a process violation even if every other deliverable is correct.

2. **The wiki's Open Questions convention gets a resolution obligation.** The directive's most concrete application: wiki pages carry `> [!question]` Open Questions blocks, and the directive requires that where fresh context or cross-references exist, the agent attempts an answer and marks the question RESOLVED with reasoning rather than leaving it parked. This is the same resolution posture this vault's later syntheses adopt (e.g., the answered-open-questions sections in the knowledge-linting and domain-chains pages): an open question is a research todo, not a permanent state, whenever the evidence to close it is already in hand.

3. **Shaped questions are the edge-case contract.** For genuine ambiguity, the directive does not permit either extreme — silent hedging or raw deferral. The agent must "think through implications first" and bring the operator a **shaped question with analysis**: the options, the trade-offs, and the agent's leaning. The operator's job is to confirm or redirect a shaped proposal, not to originate the analysis.

4. **Ambiguous instructions get proposed interpretations, not silence.** When an instruction is ambiguous, the valid move is to state the agent's interpretation and confirm it — the directive explicitly forbids hedging. This pairs with the 2026-04-15 content-integrity charter ("no caps, no compact, no conflate"): an unasked-for interpretation silently applied is a cap; a proposed interpretation confirmed is transparency.

5. **The directive is itself logged per the rule it references.** The raw note closes by citing `feedback_verbatim_always.md` — operator directives are logged verbatim in `raw/notes/` BEFORE acting. The note is therefore both a directive and an instance of the logging discipline, making it a clean example of the vault's directive-capture convention for future synthesis.

## Deep Analysis

### Why "floating questions" is a distinct failure class

Most agent-quality rules target wrong outputs. This one targets *missing* outputs: the question that was answered by nobody. In a supervised workflow, deferral feels safe — the operator is in the loop, so pushing a question upward cannot be wrong. The directive names why it is: it converts the operator from a confirmer into an originator, and at scale (dozens of small questions per session) it stalls the work and taxes the operator's attention with questions the agent was positioned to answer. The two-option rule restores the division of labor: the agent originates answers, the operator confirms or redirects.

### Relationship to the surrounding directive family

Issued the same day as the content-integrity charter ([[src-2026-04-15-directive-no-caps-no-compact-read-full|No Caps, No Compact, No Conflate, Read Full]]), the two directives are complementary halves of one operating doctrine. The no-caps charter forbids silent unilateral decisions (caps applied without asking); the answer-then-present rule forbids the opposite failure — questions deferred without attempting. Together they define the supervised-agent contract: **never decide silently, never defer lazily.** The obsidian-zero-coverage directive of two days earlier ([[src-2026-04-13-obsidian-zero-coverage-directive|Obsidian Near-Zero Link Coverage]]) supplies the third element visible in this note's application section: questions about the wiki's own state (are aliases resolving? is the vault navigable?) must be answered from measured reality, not assumed — the same evidence-first posture the directive demands of every open question.

### Provenance and maturity

This synthesis captures a 44-line raw note verbatim-in, synthesis-out. The directive's long-run adoption (whether the Open Questions resolution obligation was systematically applied across the vault's `> [!question]` blocks) is not verifiable from the note alone and is left as an open question for human review. Per the unattended-run contract this page stays at `maturity: seed`, `layer: 1` — no promotion, no distillation; lesson/pattern promotion decisions belong to human review.

## Open Questions

> [!question] Open Questions
>
> - Was the answer-then-present rule applied systematically to the vault's existing `> [!question]` Open Questions blocks, or does a backlog of answerable-but-unresolved questions remain? (Requires: a sweep of Open Questions blocks across `wiki/domains/` and `wiki/sources/` comparing each against available in-vault evidence.)

## Relationships

- [[src-2026-04-15-directive-no-caps-no-compact-read-full|Synthesis — No Caps, No Compact, No Conflate, Read Full]] [[RELATES TO]]: same-day companion directive; together they define the supervised-agent contract — never decide silently (no caps), never defer lazily (no floating questions).
- [[src-2026-04-13-obsidian-zero-coverage-directive|Synthesis — Obsidian Near-Zero Link Coverage]] [[RELATES TO]]: the evidence-first diagnosis posture this directive generalizes — answer questions from measured reality (coverage counts, resolution mechanism), not assumption or re-run-and-hope.
- [[automated-knowledge-validation-prevents-wiki-decay|Automated Knowledge Validation Prevents Wiki Decay]] [[RELATES TO]]: the vault's Open Questions blocks are the human-review surface; the answer-then-present rule is the agent-side obligation that keeps that surface from accreting answerable-but-parked questions.

---

*Synthesized 2026-12-20 from `raw/notes/2026-04-15-directive-answer-then-present-or-ask.md` (44 lines, read in full). Verbatim operator quotes preserved as captured in the raw note. Source-synthesis only — no maturity promotion; lesson/pattern promotion decisions belong to human review.*

## Backlinks

[[src-2026-04-15-directive-no-caps-no-compact-read-full|Synthesis — Operator Directive (2026-04-15): No Caps, No Compact, No Conflate, Read Full]]