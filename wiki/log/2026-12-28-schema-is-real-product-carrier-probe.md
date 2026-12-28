---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Schema Is the Real Product — Not the Content — carrier re-verified: thesis HOLDS and strengthened; schema artifacts grew via git-verified evolution; executor rotated (April Claude Code single-writer → layered rules + scheduled OpenClaw agents) but prescriptions are executor-agnostic; two stale figures corrected with dated banner (config/schema.yaml → wiki/config/wiki-schema.yaml; '17 relationship verbs' → 23; '90+ pages' → 1,432)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh support). Read-only probes only: local file reads, git history, manifest stats. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-schema-artifact-growth-2026-12-28
    type: observation
    file: "read-only: wc -l / git log --follow on wiki/config/wiki-schema.yaml, CLAUDE.md, AGENTS.md, .claude/rules/ (this repo)"
    description: "Local read 2026-12-28 ~20:4x UTC: the lesson's 'schema is the real product' artifacts verifiably evolved since the April freeze. wiki/config/wiki-schema.yaml = 344 lines (9 required fields, 19 page types in required_sections, 23 relationship verbs per parsed YAML); git log --follow shows continuous evolution since at least 2026-04 (commits: 'E003 schema additions — Q38+Q39+Q41+Q42', 'contribution trust model — tiered via maturity lifecycle (Q8 resolved)', '2a23485 Enhance wiki search ... update schema for new content types' 2026-05-09, 'cleanup and refactor and continue'). The schema doc stack was REFACTORED not abandoned: CLAUDE.md (119 lines, delta layer) + AGENTS.md (178 lines, universal layer) + .claude/rules/ (7 thematic rule files, 728 lines total) + 21 .claude/commands/ — commit e9b5332 'root documentation — README + AGENTS + split CLAUDE into 6 thematic files'. The lesson's rebuild thought experiment still holds: schema artifacts + raw/ (340 raw files) are the irreplaceable layer; wiki pages (1,432) are regenerable synthesis."
  - id: probe-figure-drift-2026-12-28
    type: observation
    file: "read-only: grep over lesson page + CLAUDE.md line 80 + manifest.json stats"
    description: "Two figures on the lesson page (updated 2026-04-13) drifted from ground truth, corrected in the layered banner, April text retained verbatim: (1) the page cites 'this wiki's `config/schema.yaml`' — that path no longer exists; the live file is wiki/config/wiki-schema.yaml (344 lines). (2) The page's Evidence section claims the schema artifacts hold 'more operational knowledge ... than all 90+ individual pages combined' — the hub is now 1,432 pages / 4,914 relationships / 27 domains (wiki/manifest.json stats, generated 2026-12-28T20:39 UTC); the comparison claim is retained as historical framing, re-stated executor/scale-agnostically. Bonus drift (NOT fixed — CLAUDE.md is an executor config file, flagged for human/operator): CLAUDE.md line 80 still says '17 relationship verbs' where the parsed schema now defines 23."
  - id: probe-executor-rotation-2026-12-28
    type: observation
    file: "cross-reference: same-day sibling probes wiki/log/2026-12-28-llm-maintained-wikis-carrier-probe.md + wiki/log/2026-12-28-knowledge-systems-foundational-carrier-probe.md (read-only)"
    description: "Carrier rotation consistent with the 2026-12-25/26/28 banner chain across sibling lessons: the April single-writer executor (interactive Claude Code + watcher daemon) is retired; live schema-maintenance carriers are (a) the post-chain validate/lint tooling (tools/validate.py enforces wiki/config/wiki-schema.yaml — 'Layer-1 lint is the law'), and (b) scheduled OpenClaw agent lanes (hub-evolve/research) running `python3 -m tools.pipeline post` with a 0-error gate. The lesson's prescriptions (schema before volume; port the schema not the content; evaluate by schema maturity) are executor-agnostic and unaffected by the rotation."
tags: [evidence-log, ground-truth, schema, llm-wiki, knowledge-systems, executor-rotation, re-measurement, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Schema Is the Real Product carrier re-verification (2026-12-28)

## Summary

Read-only probe supporting the layered carrier-status banner on
[[schema-is-the-real-product|Lesson — Schema Is the Real Product — Not the
Content]] (`updated: 2026-04-13`, flagged stale by `pipeline evolve --stale`:
its DERIVED-FROM sources moved — LLM Wiki Pattern 2026-12-25, Second Brain
Architecture 2026-12-22). The thesis **HOLDS and strengthened**: the schema
artifact is the layer that verifiably accumulated the operational knowledge
(git history), and every April prescription survives the executor rotation
(April: interactive Claude Code; now: validate/lint tooling as enforcement +
scheduled OpenClaw agent lanes as writers).

## Findings (all read-only, 2026-12-28)

1. **Schema artifacts grew, as the thesis predicts.** `wiki/config/wiki-schema.yaml`
   is a 344-line living spec (9 required frontmatter fields, 19 page types,
   23 relationship verbs parsed from YAML); `git log --follow` shows the
   schema evolving through at least the Q38/Q39/Q41/Q42 additions, the
   contribution-trust/maturity-lifecycle model, and the 2026-05-09
   new-content-types update. The doc stack was refactored (CLAUDE.md split
   into thematic rule files, commit e9b5332), not abandoned — 119 + 178 +
   728 lines across CLAUDE.md / AGENTS.md / .claude/rules/ plus 21 commands.
2. **Figure drift corrected (dated banner, April text verbatim):** `config/schema.yaml`
   → the live path is `wiki/config/wiki-schema.yaml`; the "90+ individual
   pages" comparison now measures against 1,432 pages / 4,914 relationships
   (manifest 2026-12-28).
3. **Stale figure elsewhere, flagged not fixed:** CLAUDE.md line 80 says
   "17 relationship verbs"; the schema defines 23. CLAUDE.md is an executor
   configuration file — surfaced for operator/human edit, not lane-mutated.
4. **Rebuild thought experiment still passes:** lose all wiki pages, keep
   `wiki/config/` + CLAUDE/AGENTS/rules + `raw/` (340 raw files), and the
   content is regenerable by the post-chain tooling. That asymmetry is the
   lesson, restated at 7x scale.

## Verdict

Thesis intact; carriers rotated (enforcement now code-enforced via
`tools/validate.py`; writing now scheduled-agent lanes); two stale figures
corrected on the lesson page with a dated banner; no maturity promotion
(human review).