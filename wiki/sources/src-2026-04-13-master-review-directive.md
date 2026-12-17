---
title: "Master Review and Knowledge Sweep — Operator Directive 2026-04-13"
aliases:
  - "Master Review and Knowledge Sweep — 2026-04-13"
  - "Master Review Directive — 2026-04-13"
type: source-synthesis
domain: methodology
subdomain: process
status: synthesized
confidence: high
maturity: seed
priority: P2
created: 2026-04-13
updated: 2026-12-13
last_reviewed: 2026-12-13
sources:
  - id: note-2026-04-13-master-review-directive
    type: note
    url: raw/notes/2026-04-13-master-review-directive.md
    description: "Operator directive for Master Review and Knowledge Sweep, 2026-04-13."
tags: [directive, review-sweep, client-readiness, second-brain, gateway, layered-architecture]
---

# Master Review and Knowledge Sweep — Operator Directive 2026-04-13

**Date:** 2026-04-13  
**Type:** Operator Directive  
**Category:** Process → Review & Quality Assurance  

---

## Summary

A comprehensive knowledge review and structure cleanup initiative to ensure the wiki meets high standards for client adoption. The directive demands thorough verification that all operator instructions have been implemented, knowledge and lessons are iterated and integrated into models, and the system is ready to function as a client's "second brain" with a seamless, guided experience.

---

## Key Insights

- **Multi-phase review hierarchy** — The vault follows L1 (structure, navigation, cleanup) → L2 (content quality, standards compliance) → Master Review (full implementation verification) progression
- **Layered architecture independence** — OpenArms and OpenFleet must each function independently across execution modes (no harness, V1, V2, V3, full fleet), requiring clean separation of concerns
- **Client-ready second brain** — The vault must serve as the project's external memory, guiding new projects through identity → chain → model → stage → artifacts with clear paths and options at every step
- **SDLC vs methodology separation** — SDLC defines the project lifecycle phases and chain selection (POLICY layer), while methodology defines how work proceeds within each phase (EXECUTION layer); conflating them creates duplication and confusion
- **Observidian link resolution** — Obsidian resolves `[[wikilinks]]` by filename, not title/alias, requiring consistent kebab-case filenames with matching aliases in frontmatter to ensure navigation works correctly

---

## What the Directive Demands

### 1. Folder Structure Cleanup
- **Rule:** >10 files/folders at the same level = must be grouped into a subfolder
- **Rationale:** Prevents navigation clutter and forces logical grouping as the vault grows
- **Action:** Audit and reorganize folder hierarchies accordingly

### 2. Filename Clarity
- **Rule:** Names must be meaningful, not conflating concepts
- **Rationale:** Confusing filenames impede findability and mental model accuracy
- **Action:** Rename files to clearly indicate content and avoid ambiguity

### 3. Lesson Ordering
- **Problem:** Too many lessons in a flat structure creates information overload
- **Solution:** Pipeline-style ordering (sequential, progressive) instead of a flat dump
- **Rationale:** Guides the reader from foundational to advanced concepts

### 4. Master Review of Operator Directives
- **Verify:** ALL operator directives are implemented in the content
- **Clean:** Remove any incomplete, outdated, or conflicting material
- **Integrate:** Ensure knowledge and lessons are iterated and implemented
- **Vision:** Every page should reflect the unified vision and be part of the models

### 5. Client-Ready "Second Brain" Experience
- **Goal:** A new project should use this vault as their "second brain"
- **Journey:** Identity → Chain → Model → Stage → Artifacts, with clear paths at every step
- **Features:** Each individual feature and pipeline must live independently
  - **OpenArms** could run in:
    - No harness (minimal)
    - V1 harness
    - V2 harness
    - V3 harness (future)
  - **OpenFleet / Full System** must also work independently
- **Execution mode independence:** The vault must support solo, harness v1/v2/v3, and full fleet operation

### 6. Layer Adherence
- **Principle:** Knowledge builds on knowledge, interconnections are real and navigable
- **Implementation:** Each layer (methodology, SDLC, chain, artifacts) must clearly reference and build on the layer above and below
- **Verification:** Can you follow any thread from entry to depth without hitting dead ends?

### 7. Gateway Polish
- **Reception:** Receive everything clearly (right amount, right structure, right format)
- **Guidance:** Clearly guide the user throughout everything
- **Options:** Offer the right options and paths at each decision point
- **Flow:** Enable seamless progression from initial contact to full operation

---

## Context & Motivation

The directive emerged after earlier work (e.g., `2026-04-13-aliases-plus-filename-links.md`, `2026-04-13-reorganization-approach.md`, `2026-04-13-projects-folder-design.md`) highlighted that:
- Aliases weren't syncing, breaking Obsidian navigation
- Folder structures and filenames needed cleanup
- SDLC and methodology layers were conflated in configs
- SDLC chain configs duplicated methodology content instead of defining policy

The Master Review directive is the next phase: systematic verification that the vision (client-ready, second-brain, layered architecture) is properly implemented across the entire vault.

---

## Related Directives & Follow-Ups

- **[[2026-04-13-aliases-plus-filename-links|Aliases Plus Filename Links — 2026-04-13]]** — Obsidian link resolution requirements
- **[[2026-04-13-reorganization-approach|Reorganization Approach — 2026-04-13]]** — Moving files AND updating links atomically
- **[[2026-04-13-projects-folder-design|Projects Folder Design — 2026-04-13]]** — Second-brain perspective on project understanding
- **[[2026-04-13-sdlc-config-slop|SDLC Config Files Are Slop — 2026-04-13]]** — SDLC configs must define POLICY not EXECUTION
- **[[2026-04-13-sdlc-not-methodology|SDLC Is NOT Methodology — 2026-04-13]]** — Clear separation of SDLC vs methodology layers
- **[[2026-04-13-real-sweep-directive|Real Sweep — No Hallucination — 2026-04-13]]** — Verify claims against actual sources, not assumptions

---

## Implementation Checklist (Operator's Implicit Tasks)

- [ ] Audit folders with >10 items → create subfolders
- [ ] Rename ambiguous filenames to meaningful ones
- [ ] Reorder flat lesson lists into pipeline-style progression
- [ ] Cross-check every operator directive → verify implementation
- [ ] Remove outdated or incomplete content
- [ ] Ensure knowledge and lessons are iterated into models
- [ ] Verify client journey (Identity → Chain → Model → Stage → Artifacts) is navigable
- [ ] Confirm OpenArms/OpenFleet can run independently across execution modes
- [ ] Validate layer adherence (each layer references/depends on adjacent layers)
- [ ] Polish gateway reception (right amount, structure, format)
- [ ] Run `python3 -m tools.pipeline post` and ensure 0 errors

---

## Relationships

- RELATES TO: [[2026-04-13-aliases-plus-filename-links|Aliases Plus Filename Links — 2026-04-13]] — Obsidian link resolution requirements
- RELATES TO: [[2026-04-13-reorganization-approach|Reorganization Approach — 2026-04-13]] — Moving files AND updating links atomically
- RELATES TO: [[2026-04-13-projects-folder-design|Projects Folder Design — 2026-04-13]] — Second-brain perspective on project understanding
- RELATES TO: [[2026-04-13-sdlc-config-slop|SDLC Config Files Are Slop — 2026-04-13]] — SDLC configs must define POLICY not EXECUTION
- RELATES TO: [[2026-04-13-sdlc-not-methodology|SDLC Is NOT Methodology — 2026-04-13]] — Clear separation of SDLC vs methodology layers
- RELATES TO: [[2026-04-13-real-sweep-directive|Real Sweep — No Hallucination — 2026-04-13]] — Verify claims against actual sources, not assumptions

---

## Backlinks

[[Aliases Plus Filename Links — 2026-04-13]]
[[Reorganization Approach — 2026-04-13]]
[[Projects Folder Design — 2026-04-13]]
[[SDLC Config Files Are Slop — 2026-04-13]]
[[SDLC Is NOT Methodology — 2026-04-13]]
[[Real Sweep — No Hallucination — 2026-04-13]]
