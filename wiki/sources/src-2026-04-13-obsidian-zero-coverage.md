---
title: "User Directive — 2026-04-13 — Obsidian Near-Zero Coverage"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-12-13
updated: 2026-12-13
sources:
  - id: 2026-04-13-obsidian-zero-coverage
    type: note
    url: "file://raw/notes/2026-04-13-obsidian-zero-coverage.md"
    ingested: 2026-04-13
tags:
  - obsidian
  - wikilinks
  - navigation
  - indexing
---

# Synthesis: User Directive — 2026-04-13 — Obsidian Near-Zero Coverage

## Summary

On 2026-04-13, the operator reported that Obsidian wikilink navigation in the vault is effectively non-functional — less than 1% of `[[wikilinks]]` resolve correctly. The directive documents a systemic mismatch between link syntax (full titles like `[[Model — LLM Wiki]]`) and Obsidian's filename-based resolution (kebab-case slugs like `model-llm-wiki.md`).

The note identifies this as a persistent, long-standing issue that was repeatedly worked around instead of being solved, resulting in a broken user experience for anyone relying on Obsidian to browse the knowledge base.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Obsidian Near-Zero Coverage |
> | **Date** | 2026-04-13 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-13-obsidian-zero-coverage.md` |
> | **Ingested** | 2026-04-13 |

## Context

This note appears in the 2026-04-13 series of directives that established foundational wiki standards. It follows directives about ingestion strategy and methodology, and precedes directives about domain-as-methodology-selector and systematization of the wiki.

The operator had already invested in frontmatter aliases as a workaround, but those had not yet synced across the vault, and more fundamentally, the approach violated Obsidian's core linking semantics.

## Root Cause Analysis

- **Link resolution mismatch**: Obsidian resolves `[[wikilinks]]` by FILENAME, not by title or frontmatter alias
- **Filename convention**: Vault uses kebab-case slugs (`model-llm-wiki.md`)
- **Link syntax in content**: Wikilinks use full titles (`[[Model — LLM Wiki]]`)
- **Workaround failure**: Frontmatter aliases were insufficient and not yet propagated

The note explicitly states this is NOT a code problem in link resolution but a content-structure mismatch that has existed since the beginning of the vault.

## Identified Links in Question

The directive references approximately 150 links across pages, with only 4 (or fewer) actually working — roughly 0.01% coverage.

Examples of non-working links given:
- `[[Model — LLM Wiki]]`
- `[[Methodology Framework]]`
- `[[Methodology System Map]]`
- `[[Methodology Adoption Guide]]`

And domain-specific artifact chain pages.

## Key Insights

- **Design flaw, not bug**: The problem is architectural — the content was written with Obsidian's expected link format while filenames were chosen independently
- **Persistent issue**: The operator acknowledges having worked around this problem repeatedly instead of addressing the root cause
- **Navigation breakdown**: From an external user's perspective (even the operator), the knowledge base appears fundamentally broken

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[ingestion-queue]] | Early directive establishing ingestion policy |
| [[methodology-standards]] | "What Good Execution Looks Like" — this failure violates those standards |
| [[wiki-navigation-hygiene]] | Standards for link naming and resolution |
| [[double-bracket-links]] | Pattern of `[[wikilink]]` usage throughout the vault |

## Recommended Actions

1. **Audit existing wikilinks**: Identify all links that use full titles instead of kebab-case slugs
2. **Standardize link syntax**: Decide on one strategy — either rename files to match full titles (impractical) or rewrite all links to use kebab-case slugs
3. **Implement a migration script**: Use tooling to bulk-rewrite `[[Title With Dashes]]` → `[[title-with-dashes]]` across all pages
4. **Add a linter check**: Prevent future violations by flagging non-resolving links during CI/post
5. **Document the convention**: Add a strict linking style guide to methodology standards

## See Also

- [[ingestion-queue]] — Early directive establishing ingestion policy
- [[methodology-standards]] — "What Good Execution Looks Like" — this failure violates those standards
- [[wiki-navigation-hygiene]] — Standards for link naming and resolution

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[src-2026-04-13-reorganization-approach|User Directive — 2026-04-13 — Reorganization Approach]]
