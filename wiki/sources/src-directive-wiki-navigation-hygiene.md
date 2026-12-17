---
title: "Directive — Wiki Navigation, Naming Hygiene, and Discoverability"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-04-10
updated: 2026-04-10
sources:
  - id: directive-wiki-navigation-hygiene
    type: note
    file: raw/notes/2026-04-10-directive-wiki-navigation-hygiene.md
    description: "User directive outlining requirements for wiki navigation, naming conventions, and discoverability. Emphasizes the need for systematic browsing, filename standards, and a 'second brain' approach to knowledge organization."
    ingested: 2026-04-10
    date: 2026-04-10
tags:
  - wiki-design
  - navigation
  - naming-conventions
  - discoverability
  - documentation-standards
  - cross-domain
---

# Directive — Wiki Navigation, Naming Hygiene, and Discoverability

## Summary

This directive establishes foundational requirements for wiki navigation and naming conventions. It emphasizes that while wikis naturally make content easy to create, they must be engineered for **systematic discoverability** — users should be able to quickly locate specific content (e.g., models) through layered browsing that reveals structure and context. The directive mandates attention to filename standards, prefix/suffix logic, and the need to "set the bar high" through enforcement and auditing. It frames the wiki as a "second brain / research / knowledge / standards / models hub" requiring deep thoughtful design.

## Key Insights

### Navigation as Cognitive Architecture

The wiki must function as an extension of the user's cognitive system — a "second brain" that reliably stores, organizes, and retrieves knowledge. This requires:
- **Predictable structure** — users can anticipate where things live
- **Efficient retrieval** — minimal effort to find relevant content
- **Trustworthy organization** — content is accurately categorized

### Multi-Hub Functionality is Non-Negotiable

The wiki serves multiple purposes simultaneously:
- **Research hub** — aggregation and synthesis of external knowledge
- **Knowledge hub** — internal understanding and learning
- **Standards hub** — documentation of rules, conventions, and best practices
- **Models hub** — architectural and system models

Navigation must support cross-cutting access to all these domains.

### High Standards Require Enforcement and Auditing

The wiki must maintain quality through:
- **Enforcement** — automated and manual checks
- **Auditing** — periodic review of navigation paths and naming
- **High bar** — "We need to set the bar high"

## Design Principles

### Navigation as "Second Brain" Extension

The wiki should function as an extension of the user's cognitive system — a "second brain" that reliably stores, organizes, and retrieves knowledge. This requires:
- **Predictable structure** — users can anticipate where things live
- **Efficient retrieval** — minimal effort to find relevant content
- **Trustworthy organization** — content is accurately categorized

### Multi-Hub Functionality

The wiki serves multiple purposes simultaneously:
- **Research hub** — aggregation and synthesis of external knowledge
- **Knowledge hub** — internal understanding and learning
- **Standards hub** — documentation of rules, conventions, and best practices
- **Models hub** — architectural and system models

Navigation must support cross-cutting access to all these domains.

## Deep Analysis

### 1. Systematic Browsing Architecture

Users must be able to navigate efficiently through multiple layers:
- **Layer 1: Overview** — "opening a manual layers by layers looking at the biblioteque or the book cover"
- **Layer 2: Selection** — "and back or the pages themselves"
- **Layer 3: Instant Access** — "if I want to find the models I just do this... then I instantly find it"

The navigation must support:
- **Progressive disclosure** — showing structure before detail
- **Direct access** — shortcuts to common content types (models, documents, standards)
- **Contextual navigation** — understanding what to read next

### 2. Filename Standards and Clarity

Filename conventions must be intentional and consistent:
- **Prefix/suffix logic** — clear patterns that convey file purpose and type
- **Avoid confusion** — filenames should not mislead about content
- **Label/content alignment** — labels should match the content's scope and depth

The directive notes that "some filenames might lead to confusion, requiring less or more or different contents in the labels / names and whatnot" — indicating filenames must be reviewed alongside their actual content.

### 3. High Standards Through Enforcement and Auditing

The wiki must maintain quality through:
- **Enforcement** — automated and manual checks
- **Auditing** — periodic review of navigation paths and naming
- **High bar** — "We need to set the bar high"

## Implementation Guidance

### Directory Structure

- **Domain-based directories** — group related content (`wiki/models/`, `wiki/standards/`, etc.)
- **Layer-based directories** — separate overview from detailed pages (`wiki/spine/`, `wiki/log/`, etc.)
- **Index pages** — each directory has an `_index.md` that explains scope and links to subdirectories

### Naming Patterns

- **Prefixes for type**: `src-` for source syntheses, `directive-` for directives, `pattern-` for patterns
- **Suffixes for layer**: `_v1.md` for versioned pages (if needed)
- **Consistent casing**: hyphen-case for all slugs

### Discovery Aids

- **Search integration** — full-text search with relevance ranking
- **Tag-based filtering** — enable cross-domain queries
- **Backlink visualization** — show how pages connect
- **Relationship mapping** — explicit connections between related concepts

## Open Questions

- What is the optimal depth for layered browsing before users get lost in navigation?
- How to balance "instant access" for common content with thorough exploration for deep research?
- What automated checks should enforce naming standards — and how strict should they be?
- Should navigation paths be explicit (manual links) or implicit (auto-generated from structure)?

## Relationships

- **SOURCES** [[llm-wiki-pattern]] — LLM Wiki pattern provides the foundational architecture for this navigation system
- **ENABLES** [[wiki-ingestion-pipeline]] — Navigation design informs how raw sources map to wiki pages
- **ENABLES** [[lightrag]] — Discoverability requirements shape the knowledge graph structure
- **RELATED** [[wiki-backlog-pattern]] — Backlog management depends on clear navigation for task tracking
- **RELATED** [[wiki-knowledge-graph]] — Knowledge graph enables relationship-based navigation
- **RELATED** [[wiki-design-syntax-research]] — Syntax understanding supports navigational annotations (callouts, links, embeds)

## Key Takeaways

1. **Navigation is cognitive architecture** — not just file paths, but how the user's mind maps the wiki
2. **Filename standards prevent confusion** — labels must truthfully represent content
3. **High standards require enforcement AND auditing** — automation without human review is insufficient
4. **Multi-hub support is non-negotiable** — the wiki serves research, knowledge, standards, and models
5. **Progressive disclosure enables both speed and depth** — overview layers for quick orientation, drill-down for detail

## Implementation Checklist

- [ ] Audit existing directory structure for consistency
- [ ] Define prefix/suffix conventions for all page types
- [ ] Design layered browsing paths for common content types (models, standards, decisions)
- [ ] Implement automated naming checks in CI/CD pipeline
- [ ] Create `_index.md` templates for each domain directory
- [ ] Add tag-based cross-domain search
- [ ] Implement backlink visualization in Obsidian
- [ ] Establish quarterly navigation audit schedule

## Backlinks

- [[llm-wiki-pattern]] — LLM Wiki pattern provides the foundational architecture for this navigation system
- [[wiki-ingestion-pipeline]] — Navigation design informs how raw sources map to wiki pages
- [[lightrag]] — Discoverability requirements shape the knowledge graph structure
- [[wiki-backlog-pattern]] — Backlog management depends on clear navigation for task tracking
- [[wiki-knowledge-graph]] — Knowledge graph enables relationship-based navigation
- [[wiki-design-syntax-research]] — Syntax understanding supports navigational annotations (callouts, links, embeds)

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Directive — Wiki Navigation, Naming Hygiene, and Discoverability |
> | **Type** | Directive (verbatim) |
> | **Date** | 2026-04-10 |
> | **Ingested** | 2026-04-10 |
