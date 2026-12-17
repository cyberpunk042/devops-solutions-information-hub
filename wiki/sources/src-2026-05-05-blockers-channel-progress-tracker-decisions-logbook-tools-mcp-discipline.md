---
title: "2026-05-05 — Operator directive: governance layer (blockers channel + progress tracker + decisions logbook with SRP) + tools-vs-commands-vs-MCP discipline"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
created: 2026-05-05
updated: 2026-12-14
sources:
  - id: operator-directive-2026-05-05-governance-and-tools-discipline
    type: directive
    file: raw/notes/2026-05-05-blockers-channel-progress-tracker-decisions-logbook-tools-mcp-discipline.md
tags: [note, operator-directive, sacrosanct, verbatim, governance, blockers, progress-tracker, decisions-logbook, srp, tools, commands, mcp-discipline, observability, planning-perspective]
---

# 2026-05-05 — Operator directive: governance layer + tools/MCP discipline

## Summary

This directive establishes a **governance layer** composed of three SRP-separated artifacts (blockers channel, progress tracker, decisions logbook) and defines discipline for tools vs. commands vs. MCP usage. The operator identified a lack of planning perspective as a regression vector; the governance layer addresses this by surfacing context-rich blockers, providing a journey view (where + headed + how), and maintaining an auditable decisions log.

## Verbatim directive

> "there should be a clear channel of the blockers that cummulate that require my inputs and the tracking of the progress and the view of journey and current position and planning.. we need to solve the lack of perspective / view of the planning the that act seem to have even regress arround. so yeah like I said I really need a way to have the blockers surfacing and with enough context and explanation so I can answer and so I dont receive dumb questions too. There can also be a tracking of the decisions like a logbook that I can look at, similar to a kind of progress trackin but with its own SRP... like we aspire to have in general. important note. (when needed a bit like with in the second-brain we can do tool for the things that have no need to be done by a model but mostly empower or interact or exploit it.) a bit like commands but obviously thats the deeper level and yes a command can make use a tools or MCP depending on the case / needs. those been complimentary but MCP we must not overflow especially with things that are useless or confusing or useless or we dont even refer to anywhere so will never be used..."

## Decomposition

### A — Blockers channel
- **Purpose:** Clear channel of blockers that cumulate and require operator input.
- **Characteristics:**
  - Centralized, surfaced channel (not agent-internal).
  - Each blocker must carry "enough context and explanation so I can answer".
  - Prevents operator from receiving "dumb questions" by ensuring sufficient pre-contexted information.

### B — Progress tracker / journey view
- **Purpose:** Track progress, view journey, current position, and planning.
- **Goal:** Solve the "lack of perspective / view of the planning the that act seem to have even regress arround".
- **View components:** where we are + where we're going + how we got here.

### C — Decisions logbook
- **Purpose:** Audit trail of decisions made, with rationale and downstream effects.
- **SRP:** Its own artifact, distinct from progress tracking and blockers.
- **Nature:** Chronological log with decision rationale.

### D — Tools layer (deeper than commands)
- **Definition:** Deterministic non-model invocations.
- **Use case:** "things that have no need to be done by a model but mostly empower or interact or exploit it."
- **Relationship to commands:** Commands COMPOSE tools + MCPs; tools are the deeper level.
- **Qualifier:** "when needed" — build tools when complexity warrants, not pre-emptively.

### E — MCP discipline
- **Principle:** "MCP we must not overflow especially with things that are useless or confusing or useless or we dont even refer to anywhere so will never be used".
- **Guideline:** Only register MCPs that are referenced and actually used.
- **Rationale:** Useless/unreferenced MCPs consume context budget and confuse.

## Action plan (operator's plan)

1. Log this directive verbatim — done.
2. Create `/root/wiki/governance/` with three SRP-separated docs:
   - `blockers.md` — operator-facing blockers register (with context + explanation per blocker).
   - `progress.md` — journey view (where + headed + how).
   - `decisions.md` — decisions logbook (chronological, with rationale).
3. Author 3 slash commands: `/blockers`, `/progress`, `/decisions` — read + present each doc.
4. Update mode `/cycle` sequences to invoke these as appropriate per mode.
5. Update CONTEXT.md to point at the governance layer.
6. Capture tools discipline as principle (no implementation — "when needed"). MCP discipline same.

## SRP for the three governance docs

| Doc | Single Responsibility |
|-----|-----------------------|
| `blockers.md` | What requires operator input; cumulative; current state of pending decisions with full context. |
| `progress.md` | Where the project IS (current position) + where it's HEADED (planning) + journey traveled. |
| `decisions.md` | Audit trail of decisions made; rationale; downstream effects; chronological. |

## Key Insights

- **Governance layer structure:** The directive proposes three distinct artifacts (blockers, progress, decisions) with strict SRP separation to avoid conflation. This pattern should be replicated in other domains requiring independent tracking (e.g., tool status, MCP inventory).
- **Tools vs. MCP vs. Commands hierarchy:**
  - Tools: deterministic, non-model invocations.
  - Commands: higher-level operations that compose tools and MCPs.
  - MCPs: model-compatible protocols; should be used sparingly to avoid context bloat.
- **MCP discipline is anti-accumulation:** Only register MCPs that are actively used and referenced; otherwise, they waste context and create noise.

## Relationships

- [[governance]]
- [[tools-vs-commands-vs-MCP]]
- [[SRP (Single Responsibility Principle)]]
- [[blocking-operator-input]]
- [[journey-view]]
- [[operator-directive-2026-05-05]]
