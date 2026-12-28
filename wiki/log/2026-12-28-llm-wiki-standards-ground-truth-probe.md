---
title: "Hub-evolve 2026-12-28 ground-truth probe — LLM Wiki Standards page"
aliases:
  - "Hub-evolve 2026-12-28 ground-truth probe — LLM Wiki Standards page"
type: note
domain: cross-domain
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
sources: []
tags: [hub-evolve, probe, evidence-log, wiki-standards, ground-truth]
---

# Hub-evolve 2026-12-28 ground-truth probe — LLM Wiki Standards page

## Summary

Read-only evidence log for the lane-1 stale-knowledge refresh applied to
`wiki/spine/standards/model-standards/model-llm-wiki-standards.md` (updated
2026-04-11 → 2026-12-28). Every verifiable count, path, and claim in the April
standards page was re-checked against live ground truth on this run. Two
anti-pattern claims were found FIXED upstream (commit fda18d4); several counts
had drifted (exemplar line counts, Quick Start adoption); two claims confirmed
accurate. All April text retained verbatim; annotations layered in place.

## Probe results (all commands read-only, run from hub root, 2026-12-28)

| # | Claim checked | Method | Result |
|---|---|---|---|
| 1 | `lesson.md` template duplicate `## Evidence` headings | `grep -c "^## Evidence" wiki/config/templates/lesson.md` | **1 occurrence** (line 49) — FIXED |
| 2 | `reference.md` template live example outside HTML comments | heading/`<!--` audit of `wiki/config/templates/reference.md` | Single `EXAMPLE:` block, fully inside comment — FIXED |
| 3 | Fix provenance | `git log --oneline -- wiki/config/templates/lesson.md wiki/config/templates/reference.md` | fda18d4 "fix: E012 — lesson.md and reference.md template duplicate-section bugs" |
| 4 | Lesson exemplar path | `ls wiki/lessons/cli-tools-beat-mcp-for-token-efficiency.md` | Absent; live at `wiki/lessons/03_validated/tools-architecture/cli-tools-beat-mcp-for-token-efficiency.md`. `lesson-page-standards.md` frontmatter still cites the stale raw path (surfaced, not mutated) |
| 5 | Exemplar line counts | `wc -l` on methodology-framework, cli-tools lesson, mcp-vs-cli decision, src-context-mode, adoption guides | 465 / 158 / 175 / 283 / 348 (+488 companion) vs April 347 / 122 / 121 / 254 / 325 — all grown |
| 6 | Quick Start adoption "16 as of 2026-04-14" | `grep -rl "AI Quick Start" wiki` | 24 pages now (excluding this probe page) |
| 7 | "18 page types + 7 methodology templates" | `ls wiki/config/templates/*.md \| wc -l`; `ls templates/methodology/*.md \| wc -l` | 18 / 7 — CONFIRMED |
| 8 | `wiki/config/artifact-types.yaml` present | `ls` | CONFIRMED |

## Disposition

- **Mutated:** `model-llm-wiki-standards.md` only — frontmatter (updated/last_reviewed 2026-12-28, 2 new sources), a dated ground-truth re-verification banner after the H1, and in-place FIX annotations on the two stale anti-pattern bullets. No content deleted; no maturity promotion.
- **Surfaced, not fixed (separate edit lane):** `wiki/spine/standards/lesson-page-standards.md` frontmatter `exemplar` source path is stale (points at pre-reorg location). Fixing it is a one-line frontmatter change but was held to this run's single-advance scope.
- **Not checked (out of scope this run):** whether any exemplar has been SURPASSED (exemplar-replacement policy decision, operator review); per-type standards doc content beyond the two template anti-patterns.

## Relationships

- EVIDENCES: [[model-llm-wiki-standards|LLM Wiki Standards — What Good Looks Like]] (the page refreshed by this probe)
- RELATES TO: [[[[E006-standards-by-example|Standards-by-Example]] (E012 template fixes landed under this epic's umbrella)]]

## Backlinks

[[model-llm-wiki-standards|LLM Wiki Standards — What Good Looks Like]]
[[E006-standards-by-example|Standards-by-Example]]
