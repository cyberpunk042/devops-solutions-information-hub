---
title: "Synthesis — Wiki Navigation, Naming Hygiene, and Discoverability Directive"
aliases:
  - "Wiki Navigation, Naming Hygiene, and Discoverability Directive"
type: source-synthesis
domain: operations
status: synthesized
confidence: high
maturity: seed
created: 2026-04-10
updated: 2026-12-12
sources:
  - id: 2026-04-10-directive-wiki-navigation-hygiene
    type: note
    url: ""
    file: raw/notes/2026-04-10-directive-wiki-navigation-hygiene.md
    description: "User directive on wiki navigation, naming standards, and discoverability — guiding the evolution of the wiki as a second-brain research hub."
tags:
  - directive
  - wiki
  - navigation
  - hygiene
---

# Synthesis — Wiki Navigation, Naming Hygiene, and Discoverability Directive

## Summary

The user directive (2026-04-10) establishes foundational requirements for the wiki's usability as a second-brain research hub. The emphasis is on **intuitive navigation**, **consistent naming**, and **high discoverability**. The directive rejects the assumption that wikis are inherently easy to browse — instead, it calls for deliberate design to make the experience "even better" as an active knowledge and decision engine.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | User Directive — Wiki Navigation, Naming Hygiene, and Discoverability |
> | Type | note |
> | Date | 2026-04-10 |
> | Key claim | The wiki must be designed from first principles as a second-brain research hub, with navigation and naming as core quality gates |

## Key Insights

1. **Navigation as layered exploration**: The manual analogy — "opening a manual layers by layers looking at the biblioteque or the book cover and back or the pages themselves" — suggests a hierarchical, context-aware browsing experience where users can start high-level and drill down as needed.

2. **Instant locatability**: The phrase *"if I want to find the models I just do this... then I instantly find it"* indicates a need for predictable, learnable paths to common content categories (models, methods, patterns, etc.).

3. **Output-ready navigation**: Users should be able to navigate not just to a page, but to a specific excerpt or summary, with references back to the full context — implying deep-linking and contextual extraction capabilities.

4. **Naming as a quality gate**: Filenames, prefixes, suffixes, and labels all form part of a naming system that must be *designed*, not emergent. Inconsistent or confusing names are treated as anti-patterns to be prevented.

5. **Enforcement and auditing**: The repeated emphasis on "respect and enforce and audit it" signals that naming and navigation standards must be machine-verifiable and automatically enforced, not merely guidelines.

6. **Second-brain standard**: The wiki must ultimately serve as a reliable "second brain" — a system that users trust to surface the right information, at the right time, in the right format.

## Deep Analysis

### What "Proper Way to Find" Likely Entails

Based on the hub's existing structure and the directive's emphasis on quality, the "proper way" likely requires:

- **Category-first browsing**: A structured taxonomy (domains → categories → pages) where users orient themselves before drilling down.
- **Pattern-based discovery**: Users can browse by intent ("I want to learn about evaluation benchmarks") rather than by URL or filename.
- **Contextual navigation**: Each page should suggest related content based on functional similarity, not just tags or backlinks.
- **Metadata-driven indexing**: Rich frontmatter enables search and discovery beyond full-text — e.g., "show me all source-syntheses with confidence: high".

### Relationship to Existing Concepts

- **Folder structure maturity directive** (`2026-04-12-folder-structure-maturity-directive`): Navigation hygiene depends on a stable folder hierarchy. The folder-structure directive establishes the ground truth; navigation hygiene dictates how users traverse it.
- **Dual-perspective directive** (`2026-04-12-dual-perspective-directive`): Navigation must serve both *discovery* (what's in the hub?) and *consumption* (how do I use it?).
- **Wiki Navigation Hygiene**: This directive is the first explicit call for a **navigation layer** — not just a repository.

### Naming Standards as a System

The directive does not specify naming conventions, but implies they must:

- **Encode domain and type**: e.g., `src-*` for source syntheses, `dst-*` for distilled lessons, `pat-*` for patterns.
- **Prevent ambiguity**: A filename should make its purpose and content type obvious before opening.
- **Support tooling**: Filenames must be machine-parseable for automation (pipeline commands, CI checks, Obsidian sync).

## Open Questions

1. **Navigation UI**: What tooling should power the browse layer? Obsidian search? A custom web UI? Both?
2. **Layered manual**: How many "layers" should exist before reaching a page? (e.g., domain → category → subcategory → page?)
3. **Excerpt extraction**: Should navigation return summaries or full pages by default? How are references preserved?
4. **Enforcement mechanism**: How are naming violations caught and corrected? (Lint tools? CI gates? Pre-commit hooks?)

## Relationships

- RELATES TO: [[Folder Structure Maturity Directive]]
- RELATES TO: [[Dual Perspective Directive]]
- RELATES TO: [[Mega Vision Directive]]
- RELATES TO: [[Open Arms Methodology YAML]]

## Backlinks

[[Folder Structure Maturity Directive]]
[[Dual Perspective Directive]]
[[Mega Vision Directive]]
[[Open Arms Methodology YAML]]
