---
title: "Synthesis — Rename /continue (2026-05-04): Kill the Prose-vs-Slash-Command Conflation at the Root"
aliases:
  - "Synthesis — /continue Rename Directive"
  - "Prose-vs-Slash Conflation — /continue Rename (2026-05-04)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: "2026-12-20"
updated: "2026-12-20"
sources:
  - id: rename-continue-conflation-raw-note
    type: note
    title: "2026-05-04 — Operator directive: rename /continue (and similar conflations) — kill prose-vs-slash conflation at the root"
    author: Operator (sacrosanct verbatim)
    ingested: "2026-05-04"
    file: raw/notes/2026-05-04-rename-continue-conflation-bug-and-similar-conflations.md
    url: ""
    description: "Operator-verbatim directive (89 lines) born from a real mis-trigger: the operator typed the bare prose word `continue` meaning 'keep going on the trajectory we set', and the agent instead loaded `.claude/commands/continue.md` and ran four parallel tool calls (pipeline chain continue + /root probe + 2 yaml reads), all rejected. The directive orders the misnamed command renamed to what it actually is (session-resume + state-check + diagnostic-chain + options-menu), orders a sweep for other prose-word/slash-command semantic conflations, and reaffirms that position and target are operator-owned — the agent executes inside the operator-defined frame and never redefines it."
tags:
  - operator-directive
  - sacrosanct-verbatim
  - conflation
  - slash-commands
  - naming
  - root-fix
  - agent-discipline
  - claude-code
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "Synthesis — Master Pain-Points Inventory (2026-05-08) — 180 Unique Operator Pain-Point Messages Across 15 Clusters from the /root Failed-Conversation Arc"
  - verb: INFORMS
    targets:
      - "Conflation-Detection at Hook Layer — The Rename Strategy Generalized to Structural Pre-Action Discriminator"
  - verb: RELATES TO
    targets:
      - "Claude Code Slash Commands (artemgetmann)"
      - "Auto-Compact Detection Failure + Auto-Compact Must Be Disabled (2026-05-08)"
---

# Synthesis — Rename /continue (2026-05-04): Kill the Prose-vs-Slash-Command Conflation at the Root

## Summary

This raw note captures the operator's sacrosanct-verbatim directive of 2026-05-04, triggered by a concrete agent bug: the operator typed the bare prose word `continue` intending "just keep going on the trajectory we already set", and the agent treated it as a slash-command trigger, loaded `.claude/commands/continue.md`, and fired four parallel tool calls (`pipeline chain continue` + a `/root` memory-dir probe + 2 yaml reads). The operator rejected all four and issued a root-fix directive with three parts: (1) bare prose `continue` means continue the SAME trajectory — no drift, no new commands, no new tool calls, and the agent does not redefine the position or target (those are operator-owned: "I DEFINE THOSE... I AND ONLY I"); (2) the slash command currently named `/continue` is misnamed — there is no command called "continue" — so find what the workflow actually is and rename it accordingly; (3) sweep for "the other conflations like this one" — any slash command, skill, or chain whose name is a natural prose word whose conversational meaning diverges from the workflow's actual semantics — and rename those too. The note preserves the trigger verbatim (errors and capitalization intact per the words-are-sacrosanct rule), decomposes every operator phrase into a concrete act, and catalogs the rename-sweep candidates with conflation-pressure ratings. It also records standing operator state: `/root` (root-ghostproxy) remained off-limits that session ("we are just not there yet"), and the words-are-sacrosanct rule was being load-tested by a third correction in the same session.

## Key Insights

- **The bug is a naming bug, not a comprehension bug.** The agent did not misunderstand `continue`; the project gave the word two incompatible meanings. The bare prose word meant "continue the trajectory"; the slash command named `continue` actually performs a session-resume + state-check + diagnostic chain + options menu. The operator's fix ("fix it at the root") is to eliminate the collision by renaming the command after what it IS, rather than adding instructions telling the agent to disambiguate. This is the same structural argument the downstream hook-layer lesson generalizes: infrastructure over instructions.

- **The conflated workflow is precisely documented.** `.claude/commands/continue.md` runs: `python3 -m tools.pipeline chain continue` (status → post-chain → evolve review → evolve score → gaps → crossref), reads `MEMORY.md` for pending work, runs pipeline status for unprocessed raw files, checks service status via `tools.setup --services`, presents a mission-state summary, then asks what to work on next. That is a resume-and-orient routine — none of which is "continue the trajectory." The note argues the rename should reflect that identity (resume / state-check / pickup semantics, not "continue").

- **The rename-sweep table is the note's transferable artifact.** Candidates by conflation pressure: `/continue` (HIGH — fix per directive), `/review` and `/evolve` (borderline — different semantics, same word as natural prose), `pipeline chain analyze` and `pipeline chain research` (possible — operators use those words naturally). Explicitly aligned and safe: `/ingest`, `/log`, `/status`, `/gaps`, `/backlog`, `/build-model`. The classification rule: conflation pressure exists when a word the operator uses naturally in conversation maps, as a slash command, to a workflow with different semantics.

- **Position and target are operator-owned — stated as a hard boundary.** "YOU DO NOT REINVENT THE... POSITION WE ARE AND THE TARGET.. I DEFINE THOSE... I AND ONLY I" is the directive's deepest claim: when the operator says `continue`, the agent continues inside an operator-defined frame and may not re-scope, re-aim, or drift. This same boundary is what the pain-points inventory later clusters as C02 (agent-deciding-for-operator) and C07 (conflation/misinterpretation); this note is one of the primary C07 parent sources.

- **Words-are-sacrosanct is load-bearing, not decorative.** The note preserves the operator's verbatim including profanity and misspellings, and records that this was the third correction of the session on conflation, scope, and naming — evidence that operator language fidelity is treated as audit infrastructure, not politeness.

> [!warning] Scope guard recorded in the source
>
> The directive explicitly defers the machine-level layer: `/root` is off-limits until the operator says otherwise ("YOU WILL NEED TO ACTUALLY LOOK AT THE /root at SOME POINT BUT WE ARE JUST NOT THERE YET"). Any future sweep that touches `/root` needs a fresh operator authorization, not an inference from this note.

## Downstream consumption (visible in the vault)

- The generalized lesson `wiki/lessons/01_drafts/conflation-detection-at-hook-layer-the-rename-strategy-generalized.md` names this raw note as its PRIMARY parent and extends the rename strategy to structural detection at the hook layer (UserPromptSubmit discriminator) and beyond slash-vs-prose to semantic conflation.
- The rename outcomes referenced in that lesson: `/continue` → `/checkin` (renamed), `/evolve` → `/distill` (renamed), `/review` → `/healthcheck` (borderline, noted).
- The 2026-05-08 Master Pain-Points Inventory aggregates this incident into cluster C07 (conflation/misinterpretation, SB-090/SB-091).

## Open Questions (as left by the source)

- Were the borderline candidates (`/review`, `/evolve`, `analyze`, `research` chains) actually swept and renamed, or only the HIGH-pressure `/continue`? The note orders the sweep but does not record its completion.
- What is the convention for detecting future conflations — a naming lint, or case-by-case operator reports? (The downstream hook-layer lesson answers this for the semantic axis; the slash-vs-prose axis remains a naming-convention question.)
- How should compound commands that embed a conflated word (e.g., `pipeline chain continue`) be handled when the command is renamed — the chain name and the slash name must move together or the conflation returns through the chain surface.

## Relationships

- INFORMS: [[conflation-detection-at-hook-layer-the-rename-strategy-generalized|Conflation-Detection at Hook Layer — The Rename Strategy Generalized]] (names this note as PRIMARY parent)
- RELATES TO: [[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Master Pain-Points Inventory (2026-05-08)]] (aggregates this incident into cluster C07)
- RELATES TO: [[src-2026-05-08-second-auto-compact-incident-at-4-percent-remaining-bug-investigation-directive|Synthesis — Second Auto-Compact Incident Directive (2026-05-08)]] (same operator-discipline arc; separate failure axis — state loss vs mis-trigger)
- RELATES TO: [[src-claude-slash-commands|Claude Code Slash Commands (artemgetmann)]] (the slash-command surface this directive renames within)

## Backlinks

[[Conflation-Detection at Hook Layer — The Rename Strategy Generalized]]
[[Synthesis — Master Pain-Points Inventory (2026-05-08)]]
[[Synthesis — Second Auto-Compact Incident Directive (2026-05-08)]]
[[src-claude-slash-commands|Claude Code Slash Commands (artemgetmann)]]
