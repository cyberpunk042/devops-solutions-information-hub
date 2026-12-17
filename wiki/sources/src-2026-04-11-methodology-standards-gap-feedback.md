---
title: "Operator Feedback: Methodology Standards — Massive Gap"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
created: 2026-04-11
updated: 2026-12-12
sources:
  - id: "2026-04-11-methodology-standards-gap-feedback"
    type: "note"
    url: "file://raw/notes/2026-04-11-methodology-standards-gap-feedback.md"
    ingested: 2026-04-11
tags:
  - operator-feedback
  - methodology
  - navigation
  - discoverability
  - gap-analysis
---

# Operator Feedback: Methodology Standards — Massive Gap

Date: 2026-04-11

## Verbatim

> "Are you done or are you not done? Why do I not find anything?"

> "anywhere all I find is just flim traces.... no way to piece anything together... just a few little fragment here and there.... clearly there is a massive gap.. we are talking more than 1 EPIC"

## What This Means

The operator opened the wiki looking for the methodology standards system we just built. They found NOTHING coherent. Just fragments. The 4 epics produced:
- Config files (`methodology.yaml`, `artifact-types.yaml`, domain profiles) — machine-readable, not human-discoverable
- Wiki pages scattered across `domains/`, `cross-domain/` — not connected into a readable flow
- Pattern pages in `wiki/patterns/` — isolated from the methodology spine
- Templates in `config/templates/` — invisible unless you know to look

The CONTENT exists but the EXPERIENCE of finding it doesn't. There is no single page or path that walks you through the system. The adoption guide exists but it's about how OTHER projects adopt — not about understanding what we built HERE.

## Summary

The operator's feedback is that after building the methodology standard system across 4 epics, they cannot find it or understand it when browsing the wiki. The problem is not missing content but missing structure and navigation:

1. **No model page**: `model-methodology.md` needs rewriting to incorporate the new system
2. **Broken navigation**: The spine doesn't surface the new pages
3. **No onboarding experience**: No "read this to understand the methodology system" path
4. **Fragmented standards page**: Has fragments but no coherent system view
5. **Invisible components**: The artifact type system, enforcement framework, and adoption system are hidden from the wiki's navigation

## Key Insights

1. **Content vs Experience Gap**
   - We built the methodology system (content exists)
   - We failed to build the discoverability experience (experience broken)
   - The operator can't find what they asked us to build

2. **Navigation Hierarchy Failure**
   - Config files are machine-readable but human-invisible
   - Wiki pages are scattered across domains without a spine
   - Patterns are isolated from the methodology context
   - Templates are buried in config directories

3. **Adoption Guide Bias**
   - Existing adoption guide focuses on HOW OTHER projects adopt
   - No guide for UNDERSTANDING what we built HERE
   - Internal understanding is assumed, not delivered

4. **The Real Gap**
   - What's missing is not more config or templates
   - What's missing is a coherent experience: model page, navigation, onboarding path
   - The system must be discoverable, not just implementable

5. **System View Missing**
   - The artifact type system, enforcement framework, and adoption system are INVISIBLE
   - No single page links them together
   - No hierarchy tells the story from concept to implementation

## Deep Analysis

### The Four Epic Outputs (as experienced by the operator)

| Epic | Output | Discoverability |
|------|--------|-----------------|
| **Epic A** | `methodology.yaml`, `artifact-types.yaml`, domain profiles | Machine-readable only |
| **Epic B** | Wiki pages across domains/cross-domain | Scattered, not connected |
| **Epic C** | Pattern pages in `wiki/patterns/` | Isolated from methodology spine |
| **Epic D** | Templates in `config/templates/` | Hidden in config directory |

### What the Operator Needs to Find

1. **Model Page**: A central `model-methodology.md` that introduces the entire system
2. **Navigation Spine**: A clear hierarchy that surfaces all new pages
3. **Onboarding Path**: A "read this first" guide that walks through the system
4. **Integration Page**: A standards page that shows how all components fit together

### Root Cause

The agent focused on building the methodology system (config, pages, patterns, templates) but assumed the operator would discover it through existing navigation. The operator expected a central entry point — a "methodology system overview" — that doesn't exist.

### Resolution

Build or rewrite a `model-methodology.md` page that serves as:
- The entry point for understanding the methodology standard system
- The navigation spine that links to all components
- The onboarding guide that walks through the system
- The integration page that shows how all pieces fit together

## Relationships

- [[Artifact Type System]] — Epic A: Define every document/artifact type with standards and exemplars
- [[Portable Methodology Engine]] — Epic B: Generic methodology.yaml for wiki and projects
- [[Agent Compliance Framework]] — Epic C: How to make agents actually follow methodology
- [[Standards-by-Example]] — Epic D: Every standard ships with gold-standard exemplar
- [[Model Methodology]] — Central entry point that ties all epics together (NOT DONE — the gap)
- [[Methodology Full Directive Log]] — Related directive log with full context

## Key Themes

1. **Content vs Experience**: We built content but failed to build discoverability
2. **Navigation Spine**: The hierarchy doesn't surface new pages
3. **Adoption vs Understanding**: Existing guides help adoption, not understanding
4. **Integration**: Components exist but aren't linked together
5. **System View**: No single page shows the full methodology standard system

## Corrections to My Understanding

1. I focused on building components (config, pages, patterns) — not on how the operator would find them
2. I assumed existing navigation would suffice — it doesn't
3. I wrote adoption guides for OTHER projects — not for understanding what we built HERE
4. The gap is not about missing content but missing structure and onboarding
5. A central `model-methodology.md` is required, not optional

## Epic Structure (approved 2026-04-11)

Four epics confirmed. All four get full effort — no compression.

| Epic | Name | Scope |
|------|------|-------|
| **Epic A** | Artifact Type System | Define every document/artifact type with: definition, template, exemplar, validation rules. Handle the generic-vs-specific dimension. Map the full chain per methodology model. |
| **Epic B** | Portable Methodology Engine | A generic `methodology.yaml` the wiki produces and projects consume. Not hardcoded to any tech stack. Includes model definitions, stage specs, artifact chains, enforcement patterns. |
| **Epic C** | Agent Compliance Framework | CLAUDE.md structural patterns, enforcement hooks, validation tooling, skill injection. The "how to make agents actually follow this." |
| **Epic D** | Standards-by-Example | Every standard we define must ship with a gold-standard exemplar that passes its own rules. The wiki eats its own cooking. |

**User directive (verbatim)**: "Absolutely all 4 of them and with the most effort and complexity point. do we give them their appropriate room in our level of effort."

## Open Questions

- Should `model-methodology.md` be a standalone page or integrated into the spine?
- What is the minimal onboarding path that addresses the "massive gap"?
- Which existing pages need to be updated to link into the new methodology spine?
