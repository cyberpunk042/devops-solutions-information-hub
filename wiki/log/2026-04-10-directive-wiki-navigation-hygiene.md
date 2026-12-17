---
title: "2026-04-10 User Directive — Wiki Navigation, Naming Hygiene, and Discoverability"
type: note
domain: cross-domain
note_type: directive
status: synthesized
confidence: high
created: 2026-04-10
updated: 2026-12-12
sources:
  - id: 2026-04-10-directive-wiki-navigation-hygiene
    type: directive
    file: raw/notes/2026-04-10-directive-wiki-navigation-hygiene.md
tags:
  - wiki
  - navigation
  - methodology
---

# 2026-04-10 User Directive — Wiki Navigation, Naming Hygiene, and Discoverability

## Summary

Operator mandated that the wiki must evolve beyond basic linking into a layered browsing experience where users can navigate from high-level structure (book cover) down to specific content, with clear discoverability paths and strict filename/hygiene standards.

## Operator Directive

> we have to find a proper way to find how to browse in the wiki. like opening a manual layers by layers looking at the biblioteque or the book cover and back or the pages themselves
> a way to say if I want to find the models I just do this.... then I instantly find it and understand what to read. or it even output a piece of it with the ref to query the full (not only metadata and head)
> We have to be careful about the filenames too and prefix and suffix logic and standards.
> Some filenames might lead to confision, requiring less or more or different contents in the labels / names and whatnot.
> Yes Wiki naturally make it easy to work in and navigate but we can make the explerience even better as a second brain / researchs and knowledge and standards and models hub.
> We need to set the bar high and make sure we respect and enforce and audit it.
> Lets think about it very deeply, its hygiene and usability

## Interpretation

This directive has three core requirements:

1. **Layered browsing experience** — The wiki should enable hierarchical exploration: start from a high-level overview (like a book cover or table of contents), drill down through sections, and land on specific pages with precise context. This suggests implementing explicit navigation layers (spine, domains, pages) rather than flat linking.

2. **Filename and naming hygiene** — Current naming conventions may be inconsistent or confusing. The directive explicitly calls out "prefix and suffix logic and standards" and notes that "Some filenames might lead to confision, requiring less or more or different contents in the labels / names". This implies we need:
   - Consistent prefix/suffix patterns (e.g., `YYYY-MM-DD-` for dates, `-directive`, `-source`, `-synthesis` suffixes)
   - Filename length guidelines
   - Character set and separator standards

3. **Enforcement through auditing** — "We need to set the bar high and make sure we respect and enforce and audit it" indicates this should not be left to manual compliance but should be enforced via tooling (linters, CI checks, automated audits).

The directive also connects the wiki to a "second brain / researchs and knowledge and standards and models hub" — suggesting the wiki is not just a documentation repository but an active knowledge management system.

## Action Items

1. Design and document a layered navigation schema (spine → domains → pages) with clear browsing patterns
2. Create naming convention specification document covering:
   - Date prefix format: `YYYY-MM-DD-`
   - Required suffixes for different note types (e.g., `-directive`, `-source`, `-synthesis`, `-methodology`, `-gap`)
   - Character set (lowercase alphanumeric + hyphens only)
   - Maximum filename length guidelines
3. Implement automated filename hygiene linter as part of pipeline post chain
4. Add "nav_layer" and "domain_layer" fields to frontmatter schema where appropriate
5. Audit existing filenames for hygiene violations and create migration plan

<!-- relationships -->
- RELATES TO: [[wiki/domains/methodology/methodology-standards]]
- RELATES TO: [[wiki/domains/methodology/openarms-methodology-yaml]]
- RELATES TO: [[wiki/domains/methodology/second-brain-co-evolution]]
