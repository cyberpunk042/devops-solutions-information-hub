---
title: "Projects Folder Design Directive — 2026-04-13"
aliases:
  - "Projects Folder Design"
  - "2026-04-13-projects-folder-design"
type: source-synthesis
domain: knowledge-systems
subdomain: information-architecture
status: synthesized
confidence: high
maturity: seed
priority: P3
created: 2026-04-13
updated: 2026-12-13
last_reviewed: 2026-12-13
sources:
  - id: 2026-04-13-projects-folder-design
    type: note
    url: ""
    file: raw/notes/2026-04-13-projects-folder-design.md
    description: "Operator directive on the purpose and scope of the projects folder in the knowledge hierarchy."
tags:
  - directive
  - folder-structure
  - information-architecture
  - knowledge-management
---

# Projects Folder Design Directive — 2026-04-13

## Summary

The operator directive (2026-04-13) clarifies that the `projects/` folder is **not** a mirror of each project's official wiki/documentation. Instead, it serves as the second brain's UNDERSTANDING and PERSPECTIVE on each project — capturing what matters to the knowledge system, not what the project itself documents.

## Core Principle

> "yes and it will be important to make clear that this folder is not about reproducing the entire wiki base of the other project, its for what we need it to be."

The `projects/` folder contains the second brain's **perspective** on each project:

- What identity does this project have (Goldilocks profile)?
- What execution mode does it use (solo, harness v1/v2/v3, fleet)?
- What SDLC chain does it follow?
- What artifact chain does it produce at each stage?
- What lessons has it taught the second brain?
- What patterns emerged from its operation?
- What decisions were made and why?

This is the second brain's PERSPECTIVE on each project — not the project's own documentation.

## Project Artifact Spectrum

> "I am not saying we wont be having the 24 artifacts of OpenArms but if I am not wrong there is actually more like a 100+ potential artifacts.... based of the sdlc level."

The `projects/` folder should show the **full spectrum** of possible artifacts across all SDLC levels:

- **OpenArms as one example** — 24 artifacts represent ONE SDLC level's output
- **Full spectrum** — Up to 100+ artifacts across all SDLC levels
- **Chain representation** — Show how artifacts evolve through maturity levels

## Folder Structure Intent

> "I think its the way, I dont know if it should have a parent name or be same something else... what is this information gonna be about, the identified informations and models and ?"

The projects folder organizes around **identified information and models**, with these dimensions:

| Dimension | Purpose |
|-----------|---------|
| **Project identity** | Goldilocks profile (model, mode, scope) |
| **Execution mode** | Solo, harness v1, harness v2, harness v3, fleet |
| **SDLC chain** | The sequence of stages the project follows |
| **Artifact chain** | The specific artifacts produced at each stage |
| **Learnings** | What the second brain learned from this project |
| **Patterns** | Recurring themes across projects |
| **Decisions** | Key choices and their rationale |

## Relationship to Other Folders

| Folder | Purpose | Relationship |
|--------|---------|--------------|
| `raw/` | Source material (articles, papers, transcripts) | Input layer |
| `notes/` | Raw notes, directives, meeting logs | Working memory |
| `projects/` | Second brain's perspective on each project | Synthesis layer |
| `lessons/` | Distilled insights with evidence | Output layer |
| `patterns/` | Recurring solutions across contexts | Abstraction layer |
| `decisions/` | Governance choices and rationales | Decision layer |

## Key Insights

1. **Perspective over replication** — Document what matters to the second brain, not what the project documents
2. **Full spectrum** — Show all possible artifacts, not just a subset
3. **Execution mode clarity** — Specify how each project operates (solo vs harness vs fleet)
4. **SDLC alignment** — Map artifacts to the project's actual development stages
5. **Learnings first** — Prioritize insights the second brain gained over project self-description
6. **Dimensional organization** — Projects are indexed by identity, mode, SDLC chain, artifacts, learnings, patterns, and decisions
7. **Layered architecture** — The folder structure integrates with raw/notes (input), projects/ (synthesis), and lessons/patterns/decisions (output)

## Application Guidance

When adding a project to the knowledge system:

1. Identify the project's **Goldilocks profile** (model, mode, scope)
2. Document its **execution mode** (solo, harness v1/v2/v3, fleet)
3. Map its **SDLC chain** (stages it actually follows)
4. List the **artifact chain** (what it produces at each stage)
5. Capture **learnings** (what the second brain learned)
6. Note **patterns** (what this reveals across projects)
7. Record **decisions** (what choices were made and why)

## Relationships

- RELATES TO: [[2026-04-13-master-review-directive|2026-04-13-master-review-directive]]
- RELATES TO: [[2026-04-12-folder-structure-maturity-directive|2026-04-12-folder-structure-maturity-directive]]

## Backlinks

[[2026-04-13-master-review-directive]]
[[src-2026-04-12-folder-structure-maturity-directive|2026-04-12-folder-structure-maturity-directive]]
