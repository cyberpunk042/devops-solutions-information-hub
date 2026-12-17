---
title: "Execution Mode Is a Consumer Property, Not a Project Property — 2026-04-15 Operator Directive"
type: source-synthesis
domain: knowledge
status: synthesized
confidence: high
created: '2026-04-15'
updated: '2026-12-12'
sources:
  - id: src-2026-04-15-directive-execution-mode-is-consumer-property-not-project
    type: note
    url: null
    file: raw/notes/2026-04-15-directive-execution-mode-is-consumer-property-not-project.md
tags:
  - execution-mode
  - consumer-property
  - project-property
  - conflation
  - goldilocks
  - identity
  - methodology
  - mcp-config
---

# Execution Mode Is a Consumer Property, Not a Project Property — 2026-04-15 Operator Directive

Source [[wikilink:src-2026-04-15-directive-execution-mode-is-consumer-property-not-project.md]]

Operator directive on 2026-04-15 corrects a conflation where the wiki incorrectly "detects" execution mode (solo/harness/fleet) from within the project directory. The directive establishes that execution mode is a property of the CONSUMER's runtime, not the project itself.

## Summary

The operator identifies that `gateway what-do-i-need` incorrectly claims to "detect" execution mode as "solo is certain when no harness code found." This is a tautology dressed as detection: a project is always **solo by default**; a harness or fleet WRAPS a project from outside. The directive demands structural fixes to stop conflating consumer-property with project-property and to properly separate execution mode from methodology model, stage, and SDLC profile (which are per-task, not per-project).

## Key Insights

- **Solo is the zero state**: Any project without external wrapping is solo. Tools cannot detect harness/fleet usage from inside the project directory.

- **Consumer vs project property**: Execution mode is determined by the consumer's runtime (OpenArms harness, OpenFleet fleet, or solo Claude), not by the project's internal code.

- **Declared > detected**: All identity dimensions (type, second-brain, phase/scale, SDLC profile, methodology model, execution mode) must be **declared** in CLAUDE.md/CONTEXT.md; heuristics are sanity signals only.

- **Conflations decay**: Corrections written once in prose erode unless encoded structurally (schema, lint, tool behavior).

- **Cross-project signaling**: Genuine execution mode awareness requires the CONSUMER to signal its identity when connecting (e.g., MCP config declares `runtime: harness-openarms-v10`).

## Relationships

- RELATES TO: [[right-process-for-right-context-the-goldilocks-imperative|Right Process for Right Context — The Goldilocks Imperative]]
- RELATES TO: [[2026-04-15-directive-no-caps-no-compact-read-full|No Caps, No Compact — Read Full Directive]]
- RELATES TO: [[2026-04-15-directive-project-based-source-mechanism-with-git-fallback|Project-Based Source Mechanism with Git Fallback]]
- RELATES TO: [[2026-04-09-user-directive-domain-as-methodology-selector|Domain As Methodology Selector]]
- RELATES TO: [[agent-failure-taxonomy|Agent Failure Taxonomy — Class 7: Memory/Wiki Conflation]]

## Backlinks

[[Right Process for Right Context — The Goldilocks Imperative]]
[[No Caps, No Compact — Read Full Directive]]
[[Project-Based Source Mechanism with Git Fallback]]
[[Domain As Methodology Selector]]
[[Agent Failure Taxonomy — Class 7: Memory/Wiki Conflation]]
