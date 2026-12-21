---
title: "Synthesis — Operator Directive (2026-05-05): Governance Layer Origins — Blockers Channel + Progress Tracker + Decisions Logbook (Three SRP-Separated Registers) and the Tools-vs-Commands-vs-MCP Discipline"
aliases:
  - "Synthesis — Governance Layer Blockers Channel Progress Tracker Decisions Logbook"
  - "Operator Directive — Governance Layer and Tools/MCP Discipline"
  - "Synthesis — Blockers Surfacing + Journey View + Decisions Logbook + MCP Non-Overflow"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: operator-directive-2026-05-05-governance-and-tools-discipline
    type: directive
    file: raw/notes/2026-05-05-blockers-channel-progress-tracker-decisions-logbook-tools-mcp-discipline.md
    title: "Operator directive — 2026-05-05 — governance layer (blockers channel + progress tracker + decisions logbook with SRP) + tools-vs-commands-vs-MCP discipline"
    description: "Verbatim operator directive (sacrosanct) founding the project's governance layer: a clear cumulative channel of blockers requiring operator input ('with enough context and explanation so I can answer and so I dont receive dumb questions too'), a progress/journey view ('the tracking of the progress and the view of journey and current position and planning' — fixing the agent's lack-of-perspective regression), and a decisions logbook ('similar to a kind of progress trackin but with its own SRP'). Plus the tools discipline (deterministic non-model invocations, 'a bit like commands but obviously thats the deeper level', built '(when needed)') and the MCP non-overflow discipline ('MCP we must not overflow especially with things that are useless or confusing or useless or we dont even refer to anywhere so will never be used'). The note carries the agent's SRP table (blockers ≠ decisions ≠ progress), the six-step action plan (three governance docs + /blockers /progress /decisions commands + mode integration), and a no-conflate guard."
    ingested: 2026-05-05
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - governance-layer
  - blockers-channel
  - progress-tracker
  - journey-view
  - decisions-logbook
  - srp-discipline
  - tools-vs-commands
  - mcp-discipline
  - non-overflow
  - observability
  - perspective-gap
  - source-synthesis
relationships:
  - verb: EVIDENCE FOR
    targets:
      - "[[systemic-bugs-tracker-as-dedicated-governance-register-distinct-from-blockers-decisions-findings|Lesson — Systemic-bugs tracker as a dedicated governance register (distinct from blockers/decisions/findings)]]"
      - "[[fake-blockers-vs-real-blockers-empirical-verification-required|Lesson — Fake blockers vs real blockers: every 'blocker' claim requires empirical verification, not assumption]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-05-blockers-srp-violation-systemic-rectification|Synthesis — Operator Directive (2026-05-05): Blockers-Register SRP Violation — Systemic Rectification]]"
      - "[[src-2026-05-05-loop-cron-lifecycle-and-blocker-tools|Synthesis — Operator Directive (2026-05-05): Loop/Cron Auto-Management Policy, Lifecycle Scenario Taxonomy, Blocker-Operations Tools]]"
---

# Synthesis — Operator Directive (2026-05-05): Governance Layer — Blockers Channel + Progress Tracker + Decisions Logbook + Tools/MCP Discipline

## Summary

This raw note captures the sacrosanct verbatim operator directive of 2026-05-05 that **founds the project's governance layer** — the three-operator-facing registers plus the tools/MCP discipline that govern how they get built. The operator opens by naming the gap the whole layer exists to close: *"there should be a clear channel of the blockers that cummulate that require my inputs and the tracking of the progress and the view of journey and current position and planning.. we need to solve the lack of perspective / view of the planning the that act seem to have even regress arround."* — the agent visibly regresses when it lacks the planning view, and the perspective gap, not the agent's capability, is the root cause to fix.

The directive decomposes into five moves. **A — Blockers channel:** blockers accumulate over time and need one centralized, operator-facing surface, *"with enough context and explanation so I can answer and so I dont receive dumb questions too"* — the context bar is set by the operator's answer budget: a blocker presented without sufficient context costs twice (reading it + asking for clarification). **B — Progress tracker / journey view:** three coordinates at once — where the project IS, where it's HEADED (planning), and the journey traveled. **C — Decisions logbook:** *"tracking of the decisions like a logbook that I can look at, similar to a kind of progress trackin but with its own SRP... like we aspire to have in general"* — an audit trail of decisions with rationale, deliberately kept as its own artifact even though it resembles progress tracking; the SRP aspiration is stated as a general project doctrine, not a one-off. **D — Tools discipline:** tools are deterministic non-model invocations — *"we can do tool for the things that have no need to be done by a model but mostly empower or interact or exploit it"* — *"a bit like commands but obviously thats the deeper level"*, where commands compose tools + MCPs; critically the qualifier *"(when needed)"* bounds the whole move: build tools when complexity warrants, never pre-emptively. **E — MCP non-overflow discipline:** *"MCP we must not overflow especially with things that are useless or confusing or useless or we dont even refer to anywhere so will never be used"* — an unreferenced, unused MCP still consumes context budget and adds confusion; registration requires actual reference and use.

The note's SRP table is the structural heart: `blockers.md` = what requires operator input (cumulative pending decisions with full context); `progress.md` = position + heading + journey; `decisions.md` = chronological audit trail with rationale and downstream effects. *"Don't conflate. Blockers ≠ decisions made; progress ≠ blockers; progress ≠ decisions log."* The action plan operationalizes this: the three SRP-separated docs under the project's governance directory, three slash commands (`/blockers`, `/progress`, `/decisions`) that read and present each doc, mode-`/cycle` integration, CONTEXT.md pointer, and — for the two disciplines — principle capture with NO implementation ("when needed" respected). The no-conflate guard closes the note with three readings the directive does NOT authorize: the "(when needed)" tool clause is not a build-now order, the MCP clause is a discipline not a refactor order, and "the agent seems to have even regress around" is an operator observation whose cure is the perspective gap fix, not an agent-capability verdict.

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Source type** | Raw note — sacrosanct verbatim operator directive, with agent decomposition |
> | **Raw file** | `raw/notes/2026-05-05-blockers-channel-progress-tracker-decisions-logbook-tools-mcp-discipline.md` (81 lines, read in full before synthesis) |
> | **Arc** | 2026-05-05 governance/readiness arc (same day as the loop-cron-lifecycle and blockers-SRP-violation directives) |
> | **Registers founded** | blockers (operator-input-required, cumulative) · progress (position + heading + journey) · decisions (chronological audit trail) |
> | **Disciplines stated** | tools = deterministic non-model, built "(when needed)" · MCPs must be referenced and used — never overflow |
> | **Status in vault** | Founding document of the governance-register family; superseded in part by later SRP-tightening directives the same day |

## Key Insights

- **The perspective gap is a root cause, not a symptom.** The operator ties observed agent regression directly to the missing planning view: *"the agent seem to have even regress arround"* because it cannot see *"where we are + where we're going + how we got here."* The governance layer is therefore an agent-performance intervention — the registers exist to keep any agent (or session restart) aligned to the same state, not merely to inform the operator. This prefigures the later second-brain / brain-files work: continuity artifacts are runtime necessities for a fresh-context agent.

- **"So I dont receive dumb questions too" sets the operator-attention budget.** The blockers channel's context requirement is an economic rule, not a politeness rule: every blocker must carry enough explanation that the operator can answer in one pass. This is the same economics the same-day SRP-violation directive later sharpens into signal-to-noise terms — a register spends a scarce resource (operator attention), and under-contexted or non-actionable entries tax it twice.

- **SRP separation is stated as aspiration before it is enforced.** The operator volunteers the SRP rule for the logbook unprompted — *"with its own SRP... like we aspire to have in general"* — establishing the three-registers-distinct doctrine (blockers ≠ progress ≠ decisions) as general design law. The later same-day rectification directive (F-items dumped into the blockers register) proves the doctrine right: the founding SRP table is the contract whose violation triggered the systemic rectification.

- **Commands sit above tools; tools sit below commands — and both are optional by qualifier.** The stack is: MCP (capability) ← tools (deterministic non-model invocations, the "deeper level") ← commands (operator-typed workflows that compose tools + MCPs). The parenthetical *"(when needed)"* is load-bearing: it converts the tools move from a build order into a standing option. The no-conflate guard preserves this reading explicitly.

- **MCP non-overflow is a context-budget rule.** *"useless or confusing or ... we dont even refer to anywhere so will never be used"* — an unused MCP is not free; it registers in every session's tool surface and burns context. The discipline generalizes the token-efficiency doctrine to the capability layer: registration requires actual reference. This anticipates the 2026-08-19 verified state of this host's own stack, where unconfigured MCP placeholders are documented rather than wired.

## Deep Analysis

### How the three registers became a validated family

This directive is the origin point of the four-register governance family. Within days the blockers register suffered its SRP violation (F001-F011 dumped in), producing the rectification directive and the tightened SRP ("operator input REQUIRED RIGHT NOW to unblock CURRENTLY ACTIVE work"), and the family gained its fourth member (systemic-bugs tracker) when a new category had no honest home. The through-line is visible from this founding note: the operator's original framing already contained the fix — "with its own SRP... like we aspire to have in general" — and the validated lessons ([[fake-blockers-vs-real-blockers-empirical-verification-required|fake vs real blockers]] and [[systemic-bugs-tracker-as-dedicated-governance-register-distinct-from-blockers-decisions-findings|systemic-bugs tracker]]) are the family's later, hardening chapters. Reading this note first shows the doctrine arriving complete before any implementation stress-tested it.

### The loop-cron connection: surfaces need operators, not just writers

The same-day loop-cron directive adds the operations side (blocker tools: add / look / operate); this note adds the content side (what the registers must contain, per SRP). Together they form the full governance contract: correctly-scoped registers (this note) + an operations surface that respects the scope (the loop-cron directive + its tooling). The `/blockers`, `/progress`, `/decisions` command trio proposed in this note's action plan is the read-and-present layer that later state-surface work (the `.cursor/` common cross-project surface, 2026-05-09 turn 8) extends into a regenerable runtime cache.

### Why the disciplines are stated without implementation

Both the tools clause and the MCP clause are deliberately principle-only, and the note says so ("no implementation — 'when needed'"). That restraint matters: the directive distinguishes registers that must exist NOW (blockers, progress, decisions — the perspective gap is active) from capabilities that earn their existence through need (tools, additional MCPs). A synthesis that flattened this would over-read the directive; the no-conflate guard is the primary protection, and this synthesis honors it by treating D and E as standing doctrine, not backlog items.

## Relationships

- **EVIDENCE FOR** [[systemic-bugs-tracker-as-dedicated-governance-register-distinct-from-blockers-decisions-findings|Lesson — Systemic-bugs tracker as a dedicated governance register]] — the founding SRP doctrine (one artifact per responsibility, stated as general aspiration) is exactly the lesson the four-register family later validated.
- **EVIDENCE FOR** [[fake-blockers-vs-real-blockers-empirical-verification-required|Lesson — Fake blockers vs real blockers]] — the "blockers channel" SRP defined here (items requiring operator input, with enough context to answer) is the definition every later blocker claim is measured against.
- **RELATES TO** [[src-2026-05-05-blockers-srp-violation-systemic-rectification|Synthesis — Blockers-Register SRP Violation — Systemic Rectification]] — same-day follow-on: the register founded in this directive was violated within days; the rectification tightened the SRP this note established.
- **RELATES TO** [[src-2026-05-05-loop-cron-lifecycle-and-blocker-tools|Synthesis — Loop/Cron Lifecycle + Blocker-Operations Tools]] — same-day companion: the operations/tooling half of the governance contract whose content half is this note.

## Provenance

- Raw note captured 2026-05-05 during the governance/readiness arc (verbatim-first logging per the project's Hard Rules).
- Synthesized 2026-12-21 by the unattended research pipeline from the full 81-line raw note (read in full before writing).
- This synthesis registers the raw note as a `wiki/sources` page; the note was previously referenced only from the wiki log and manifest.
- Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.

## Backlinks

[[Lesson — Systemic-bugs tracker as a dedicated governance register]]
[[Lesson — Fake blockers vs real blockers]]
[[Synthesis — Blockers-Register SRP Violation — Systemic Rectification]]
[[Synthesis — Loop/Cron Lifecycle + Blocker-Operations Tools]]