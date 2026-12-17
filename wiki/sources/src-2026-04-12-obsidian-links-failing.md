---
title: "Obsidian Links Failing — 2026-04-12"
type: source-synthesis
domain: knowledge-systems
status: synthesized
confidence: high
created: 2026-12-13
updated: 2026-12-13
sources:
  - id: raw/notes/2026-04-12-obsidian-links-failing
    type: note
    file: raw/notes/2026-04-12-obsidian-links-failing.md
    ingested: 2026-08-20
    description: "Operator directive documenting the failure of wikilink resolution approach in Obsidian and the correct mechanisms for wikilink resolution."
tags:
  - obsidian
  - wikilinks
  - resolution
  - knowledge-systems
  - methodology
---

# Obsidian Links Failing — 2026-04-12

**Date:** 2026-04-12  
**File:** `raw/notes/2026-04-12-obsidian-links-failing.md`  
**Type:** Operator directive (verbatim)  

## Summary

The wikilink fix approach was WRONG. Renaming titles doesn't fix Obsidian resolution because Obsidian resolves wikilinks by FILENAME, not by title. Every `[[Title]]` wikilink needs either: (1) a matching filename (kebab-case filenames don't match titles), (2) an alias in frontmatter that matches what the wikilink says, or (3) the wikilinks themselves need to use filenames instead of titles. Less than 15% working wikilinks means the fundamental resolution mechanism is broken.

## Operator Directive (verbatim)

> "do you think you are done ??? we have almost progress.. I the first three link I tried failed..."
> "Almost all of them are failing... all over the place... less than 15% are working... I already told you what I was expecting for all this, do I need to repeat myself ?"

## What This Means

### The Problem

The wikilink fix approach of renaming titles was fundamentally wrong. Obsidian resolves wikilinks by FILENAME, not by title. When titles don't match filenames (which is the case with kebab-case filenames), `[[Title]]` wikilinks don't resolve correctly.

### The Three Solutions

Every `[[Title]]` wikilink requires one of the following:

1. **Matching filename** — The filename must exactly match what the wikilink says (not feasible with kebab-case naming convention)
2. **Alias in frontmatter** — Add an `aliases` field to the target page's frontmatter that matches the wikilink text
3. **Use filenames in wikilinks** — Change the wikilink itself to use the filename instead of the title

### The Resolution Mechanism

The operator already told us: "Every empty links / links that lead to creating a new page in obsidian should be filled." With less than 15% working wikilinks, the fundamental resolution mechanism is broken and needs systematic fix.

## Key Insights

- Obsidian's wikilink resolution is based on FILENAME matching, not title matching
- Kebab-case naming convention (used by this project) means titles and filenames rarely match
- Renaming titles to match filenames is not a sustainable solution
- The correct fix requires either:
  - Adding aliases to frontmatter for every wikilink
  - Converting wikilinks to use filenames instead of titles
  - Or both in combination

## Relationships

- [[Obsidian Zero Coverage]] — documents a related coverage issue where 0% of links were working
- [[Obsidian Links Failing]] — confirms the fundamental resolution mechanism is broken and requires systematic fix
