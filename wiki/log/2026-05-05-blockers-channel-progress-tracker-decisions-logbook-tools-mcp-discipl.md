---
title: "2026-05-05 — Operator directive: governance layer (blockers channel + progress tracker + decisions logbook with SRP) + tools-vs-commands-vs-MCP discipline"
type: note
domain: cross-domain
note_type: directive
status: synthesized
confidence: high
created: 2026-05-05
updated: 2026-12-14
sources:
  - id: operator-directive-2026-05-05-governance-and-tools-discipline
    type: directive
    file: raw/notes/2026-05-05-blockers-channel-progress-tracker-decisions-logbook-tools-mcp-discipline.md
tags:
  - note
  - operator-directive
  - sacrosanct
  - verbatim
  - governance
  - blockers
  - progress-tracker
  - decisions-logbook
  - srp
  - tools
  - commands
  - mcp-discipline
  - observability
  - planning-perspective
---

# 2026-05-05 — Operator directive: governance layer (blockers channel + progress tracker + decisions logbook with SRP) + tools-vs-commands-vs-MCP discipline

> [!warning] Verbatim directive
> "there should be a clear channel of the blockers that cummulate that require my inputs and the tracking of the progress and the view of journey and current position and planning.. we need to solve the lack of perspective / view of the planning the that act seem to have even regress arround. so yeah like I said I really need a way to have the blockers surfacing and with enough context and explanation so I can answer and so I dont receive dumb questions too. There can also be a tracking of the decisions like a logbook that I can look at, similar to a kind of progress trackin but with its own SRP... like we aspire to have in general. important note. (when needed a bit like with in the second-brain we can do tool for the things that have no need to be done by a model but mostly empower or interact or exploit it.) a bit like commands but obviously thats the deeper level and yes a command can make use a tools or MCP depending on the case / needs. those been complimentary but MCP we must not overflow especially with things that are useless or confusing or useless or we dont even refer to anywhere so will never be used..."

## Summary

Operator mandated a governance layer architecture with three separate Single Responsibility Principle (SRP) artifacts — blockers channel, progress tracker, and decisions logbook — plus strict discipline on tools/MCP usage to avoid context bloat and confusion.

## Operator Directive

> [!warning] Verbatim directive
> "there should be a clear channel of the blockers that cummulate that require my inputs and the tracking of the progress and the view of journey and current position and planning.. we need to solve the lack of perspective / view of the planning the that act seem to have even regress arround. so yeah like I said I really need a way to have the blockers surfacing and with enough context and explanation so I can answer and so I dont receive dumb questions too. There can also be a tracking of the decisions like a logbook that I can look at, similar to a kind of progress trackin but with its own SRP... like we aspire to have in general. important note. (when needed a bit like with in the second-brain we can do tool for the things that have no need to be done by a model but mostly empower or interact or exploit it.) a bit like commands but obviously thats the deeper level and yes a command can make use a tools or MCP depending on the case / needs. those been complimentary but MCP we must not overflow especially with things that are useless or confusing or useless or we dont even refer to anywhere so will never be used..."

## Interpretation

The directive identifies three core operator pain points: (1) blockers accumulating without clear surfacing; (2) lack of planning perspective causing regression; and (3) decisions without an audit trail. The solution is three distinct artifacts — not combined or conflated — each with its own SRP. Tools are deterministic non-model invocations; commands compose tools and MCPs; MCPs must be used sparingly to avoid context overflow and confusion.

## Action Items

1. Create `/wiki/governance/` directory with three SRP-separated docs: `blockers.md` (operator-facing blockers register), `progress.md` (journey view), `decisions.md` (audit trail)
2. Author three slash commands: `/blockers`, `/progress`, `/decisions` to read and present each doc
3. Update mode `/cycle` sequences to invoke these as appropriate per mode
4. Update `wiki/CONTEXT.md` to point at the governance layer
5. Log this directive in MEMORY.md for cross-session persistence

## Relationships


## Sources

- [[2026-05-05-blockers-channel-progress-tracker-decisions-logbook-tools-mcp-discipline]]

## Tags

#note #operator-directive #sacrosanct #verbatim #governance #blockers #progress-tracker #decisions-logbook #srp #tools #commands #mcp-discipline #observability #planning-perspective
