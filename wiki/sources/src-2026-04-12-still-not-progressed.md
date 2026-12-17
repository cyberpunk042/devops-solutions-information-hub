---
title: "Synthesis — Obsidian Links Still Not Progressed"
aliases:
  - "Obsidian Links Still Not Progressed"
type: source-synthesis
domain: operations
status: synthesized
confidence: high
maturity: seed
created: 2026-04-12
updated: 2026-12-13
sources:
  - id: 2026-04-12-still-not-progressed
    type: note
    url: ""
    file: raw/notes/2026-04-12-still-not-progressed.md
    description: "Operator directive noting that despite extensive cleanup (92 title renames, 299 aliases added, 33 corrupted frontmatters repaired, etc.), Obsidian wikilinks still do not work from the operator's perspective."
tags:
  - directive
  - obsidian
  - wikilinks
  - aliases
  - documentation
---

# Synthesis — Obsidian Links Still Not Progressed

## Summary

The operator directive (2026-04-12) expresses frustration that Obsidian wikilinks remain non-functional despite a major cleanup effort. The cleanup included: fixing 24 lint issues, renaming 92 titles, fixing 60+ dead wikilinks, adding aliases to 299 pages, repairing 33 corrupted frontmatters, fixing 27 unquoted YAML values, and fixing 60 empty sources fields. The core issue is that the `aliases:` frontmatter field was added to pages, but the operator has not confirmed whether Obsidian is actually resolving wikilinks via aliases in their setup.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Operator Directive — Obsidian Link Resolution |
> | Type | note |
> | Date | 2026-04-12 |
> | Key claim | Despite extensive cleanup and alias adoption, Obsidian wikilinks do not work from the operator's perspective |

## Key Insights

1. **Cleanup effort was substantial but insufficient**: The 2026-04-12 sweep addressed many structural issues (frontmatter, titles, dead links), yet the fundamental link resolution mechanism (aliases) did not solve the operator's problem. This suggests either an Obsidian configuration issue or a mismatch between the hub's alias conventions and Obsidian's expectations.

2. **Aliases are necessary but not sufficient**: Adding `aliases:` to frontmatter is a standard Obsidian pattern for providing alternative titles that can be linked, but it requires proper configuration in the app (e.g., `Allow HTML in notes`, `Enable legacy aliases`, or specific link syntax). The directive implies these settings may not have been enabled or verified.

3. **Need operator-centric testing**: The directive emphasizes "ACTUAL Obsidian setup and test from the operator's perspective". Automated fixes and generic conventions are insufficient without verification on the actual environment where content is consumed.

4. **Documentation vs. configuration gap**: The hub may have documented link conventions, but Obsidian's behavior is controlled by user-level settings. The directive hints at a disconnect between documented standards and runtime behavior.

## Deep Analysis

### Probable Causes

Based on the context of Obsidian and the hub's migration to aliases:

- **Legacy alias syntax**: Obsidian changed how aliases work across versions. The hub may have used a syntax (e.g., `aliases: ["Title"]`) that is valid but requires enabling "Legacy Aliases" in settings.
- **Link syntax mismatch**: Obsidian expects `[[Title]]` for internal links, but the hub's generated pages may use different patterns (e.g., `[[Title|Display Text]]` or external markdown links).
- **Obsidian vault settings**: Settings like `Show inline title` or `Filename matching` could affect whether aliases are recognized as link targets.
- **Markdown parser differences**: Obsidian may be using its own parser or rendering pipeline that doesn't respect standard markdown aliases.

### What to Verify in Obsidian

1. **Settings → Files & Links**:
   - Legacy aliases (if enabled)
   - Link type (wiki-style vs. markdown)
2. **Settings → Editing**:
   - Live preview vs. source mode behavior
3. **Settings → appearance**:
   - Show inline title, show title in live preview

### Relationship to Existing Concepts

- **[[Wiki Navigation Hygiene Directive]]**: This earlier directive establishes naming and link conventions; this note is the follow-up showing that adoption of those conventions didn't resolve the operator's actual issue.
- **[[Methodology Standards Research Directive]]**: The hub's methodology standards include link conventions, but this directive exposes a gap between the standard and its practical implementation.

## Open Questions

1. Which Obsidian version and platform (desktop/mobile/web) is the operator using?
2. What specific link format does the operator expect to work (e.g., `[[Title]]` vs `[[Title#Section]]`)?
3. Are the aliases in the frontmatter matching the actual page slugs or titles?
4. Does the hub's pipeline (`tools.pipeline post`) validate that aliases resolve correctly?

## Relationships

- RELATES TO: [[Wiki Navigation Hygiene Directive]]
- RELATES TO: [[Methodology Standards Research Directive]]
- RELATES TO: [[AliasplusFilenameLinks Directive]]

## Backlinks

[[Wiki Navigation Hygiene Directive]]
[[Methodology Standards Research Directive]]
[[AliasplusFilenameLinks Directive]]
