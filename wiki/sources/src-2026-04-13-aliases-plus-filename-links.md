---
title: "Operator directive — both aliases AND filename links for wiki resolution"
type: source-synthesis
domain: knowledge
status: synthesized
confidence: high
created: '2026-04-13'
updated: '2026-12-13'
sources:
  - id: src-2026-04-13-aliases-plus-filename-links
    type: note
    url: null
    file: raw/notes/2026-04-13-aliases-plus-filename-links.md
tags:
  - operator-directive
  - verbatim
  - process
  - obsidian
  - wikilinks
  - aliases
---

# Synthesis: Operator directive — both aliases AND filename links for wiki resolution

## Summary

On 2026-04-13, the operator issued a directive about Obsidian wikilink resolution, expressing frustration that aliases were not being properly synchronized to the vault. The directive explicitly demands using both approaches simultaneously:

1. **[[filename|Title]] in wikilinks** — guarantees resolution in Obsidian (already implemented)
2. **aliases: in frontmatter** — lets users type `[[Title]]` manually and still resolve (broken - needs sync fix)

The aliases exist in WSL files but are not propagating to the vault, defeating the purpose of manual title-based linking.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Both Aliases AND Filename Links |
> | **Date** | 2026-04-13 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-04-13-aliases-plus-filename-links.md` |
> | **Ingested** | 2026-12-13 |

## Context

This directive addresses Obsidian wiki resolution mechanics. The operator had already implemented filename-based links (`[[filename|Title]]`) for guaranteed resolution but found that aliases in frontmatter (`aliases: [Title]`) were not synchronizing from WSL files to the vault. This breaks the ability for users to manually type `[[Title]]` and have it resolve.

The directive reflects a broader pattern in the wiki setup: ensuring both programmatic (filename-based) and manual (title-based) linking work reliably. Aliases are an Obsidian feature that allows pages to be linked by their title rather than filename, but they require proper synchronization.

## Identified Source

- **File**: `raw/notes/2026-04-13-aliases-plus-filename-links.md`
  - Type: Operator directive note
  - Content: Two verbatim messages from the operator expressing frustration about alias sync issues
  - Relevance: Documents the requirement for both wikilink patterns to coexist

## Key Insights

- **Dual-link strategy**: The operator requires BOTH filename-based and alias-based wikilinks to work simultaneously for maximum usability
- **WSL sync gap**: Aliases exist in WSL files but fail to propagate to the vault, breaking manual title-based linking
- **User experience priority**: The directive prioritizes user convenience - allowing both automatic (filename) and manual (alias) resolution paths

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[obsidian-links-failing]] | Related Obsidian link resolution issues |
| [[projects-folder-design]] | Folder structure and file management for wiki |
| [[reorganization-approach]] | Wiki reorganization and file handling strategies |

## See Also

- [[obsidian-links-failing]] — Related Obsidian link resolution issues
- [[projects-folder-design]] — Folder structure and file management for wiki
- [[reorganization-approach]] — Wiki reorganization and file handling strategies

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[2026-04-13-aliases-plus-filename-links|Operator Directive: Both Aliases AND Filename Links]]
