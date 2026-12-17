---
title: "Obsidian Links Failing"
type: note
domain: cross-domain
note_type: directive
status: synthesized
confidence: high
created: 2026-04-12
updated: 2026-12-13
sources:
  - id: "2026-04-12-obsidian-links-failing"
    type: directive
    file: "raw/notes/2026-04-12-obsidian-links-failing.md"
tags:
  - obsidian
  - wikilinks
  - resolution
---

# Obsidian Links Failing

## Summary

Operator identified that less than 15% of wikilinks were working, revealing the fundamental wikilink resolution mechanism is broken. Obsidian resolves [[Title]] links by filename, not title, requiring either matching filenames, aliases in frontmatter, or filename-based wikilinks.

## Operator Directive

> "do you think you are done ??? we have almost progress.. I the first three link I tried failed..."
> "Almost all of them are failing... all over the place... less than 15% are working... I already told you what I was expecting for all this, do I need to repeat myself ?"

## Interpretation

The wikilink fix approach (renaming titles) was wrong. Obsidian resolves wikilinks by **filename**, not by title. Every `[[Title]]` wikilink needs:
1. A matching filename (we use kebab-case, so titles don't match filenames)
2. An alias in frontmatter that matches what the wikilink says
3. Or the wikilinks themselves need to use filenames instead of titles

The operator already instructed: "Every empty links / links that lead to creating a new page in obsidian should be filled." Less than 15% working means the fundamental resolution mechanism is broken.

## Action Items

1. Audit all existing wikilinks to identify broken references
2. Either rename files to match expected wikilink titles, or add aliases to frontmatter
3. Convert wikilinks from `[[Title]]` to `[[filename|Title]]` format where filenames don't match
4. Update the wiki-generation pipeline to auto-generate missing aliases when possible
5. Document the preferred wikilink convention in the methodology

## Relationships

- RELATES TO: [[Obsidian Note Structure]]
- RELATES TO: [[Methodology - Wiki Linking Convention]]

## Backlinks

[[Obsidian Note Structure]]
[[Methodology - Wiki Linking Convention]]
