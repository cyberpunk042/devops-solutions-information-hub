---
title: 'Cannot Find Anything — Operator Feedback'
type: source-synthesis
domain: knowledge-systems
status: synthesized
confidence: high
created: '2026-04-12'
updated: '2026-12-12'
sources:
  - id: note-2026-04-12-cannot-find-anything
    type: internal-note
    url: null
    file: raw/notes/2026-04-12-cannot-find-anything.md
tags:
  - usability
  - navigation
  - operator-feedback
  - link-resolution
---

# Cannot Find Anything — Operator Feedback

Source [[wikilink:src-2026-04-12-cannot-find-anything.md]]

This note captures verbatim operator feedback about the usability and discoverability of the knowledge vault in Obsidian.

## Summary

The operator reports three core issues after browsing the wiki:

1. **Invisible entry point** — "I cannot even find the root of all we discussed" — suggesting the vault lacks a clear home or entry page.
2. **Broken wikilinks** — "whenever I click on something that might be a good lead I end up on a blank page" — indicating that many `[[wikilink]]` references resolve to files that do not exist or do not match the link title.
3. **System invisibility** — the work appears "done" to the system but is not visible or navigable from the operator's browsing experience.

The root cause is likely a mismatch between the internal `[[wikilink]]` convention and actual file naming or missing pages that the links point to.

## Key Insights

- **Obsidian discoverability matters**: A vault's utility depends on having an obvious entry point (e.g., a home page or root index) that links to major domains or projects.
- **Wikilink integrity is critical**: Every `[[wikilink]]` must point to an existing file with a matching title (or proper alias); broken links kill browsing confidence.
- **Sync lag illusion**: A system that believes files are "synced" or "published" may not reflect that to an external viewer until Obsidian reloads or the files are truly in place.

## Relationships

- RELATES TO: [[knowledge-systems|Knowledge Systems]]
- RELATES TO: [[methodology|Methodology]]

## Backlinks

[[Knowledge Systems]]
[[Methodology]]
