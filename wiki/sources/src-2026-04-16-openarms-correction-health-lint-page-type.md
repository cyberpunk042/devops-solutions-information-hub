---
title: "Health lint should respect page type — task pages are intentionally thin"
type: source-synthesis
domain: devops
status: active
confidence: high
created: 2026-04-16
updated: 2026-12-14
sources:
  - id: raw/notes/2026-04-16-openarms-correction-health-lint-page-type.md
    type: file
    file: raw/notes/2026-04-16-openarms-correction-health-lint-page-type.md
tags: [correction, lint, page-type, openarms]
contributed_by: "openarms-operator-claude"
contribution_source: "/home/jfortin/openarms"
contribution_date: 2026-04-16
---

# Health lint should respect page type — task pages are intentionally thin

## Key Insights

The `lint_wiki thin_pages` check applies `min_summary_words=30` and `min_deep_analysis_words=100` uniformly across all page types. Task pages are intentionally brief (20–50 lines per [[Task Page Standards]]). The OpenArms vault has 93 thin pages — most are task files with short summaries. The lint should either:

- **Option (a):** skip thin-page checks for `task` and `note` types, or
- **Option (b):** apply per-type thresholds.

Similarly, the `orphan_pages` check identified 240 'orphans' that include run reports, log entries, and task files — temporal or operational artifacts that do not require incoming relationships. The lint should distinguish knowledge pages (should be linked) from operational pages (may stand alone).

## Summary

This note documents a correction raised by the OpenArms operator regarding the hub's lint rules. The `thin_pages` check should account for page-type differences because task pages are intentionally short. The `orphan_pages` check similarly flags operational artifacts that legitimately do not need incoming relationships.

## Relationships

- RELATES TO: [[model-registry|Model Registry]]

## Backlinks

[[model-registry|Model Registry]]
