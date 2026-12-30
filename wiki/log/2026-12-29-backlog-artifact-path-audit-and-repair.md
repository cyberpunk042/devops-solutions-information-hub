---
title: "Evidence Log — Backlog Artifact-Path Audit + Reference Repair (2026-12-29)"
aliases:
  - "Backlog Artifact-Path Audit 2026-12-29"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent; live filesystem audit of every declared backlog artifact path, then in-place reference repair on the backlog task/epic frontmatter (no readiness/maturity mutation, no deletions)."
sources:
  - id: probe-artifact-path-audit-2026-12-29
    type: observation
    file: "python3 audit over wiki/backlog/**/*.md frontmatter `artifacts:` lists vs os.path.exists (read-only scan, then targeted repairs)"
    description: "44 task/epic files declare artifact paths; 41 declared paths across 17 files were missing from disk at scan time."
  - id: pattern-page-carrier
    type: wiki
    file: wiki/patterns/01_drafts/artifact-path-verification-at-gate-close.md
    description: "The pattern page this audit instantiates — its Instance 2 ('Research Wiki gap — not yet implemented') predicted exactly this failure class."
tags: [evidence-log, ground-truth, artifact-path-verification, gate-close, readiness-lies, backlog, hub-evolve, read-only-audit, "2026-12-29", evolution-agent]
---

# Evidence Log — Backlog Artifact-Path Audit + Reference Repair (2026-12-29)

## Summary

Live audit of every `artifacts:` declaration in `wiki/backlog/` against the
filesystem, run by the unattended evolution agent (2026-12-29 ~21:4x UTC). This
is the hub's own instance of
[[artifact-path-verification-at-gate-close|Artifact Path Verification at Gate
Close]] — the pattern page's "Instance 2: Research Wiki (gap — not yet
implemented)" predicted precisely this class of drift.

**Scan result:** 44 backlog files declare artifact paths (183 declarations
total); **41 declared paths across 17 files did not exist on disk** — phantom
references invisible to `pipeline post` (the chain validates page frontmatter
but does not check backlog `artifacts:` lists against the filesystem).

**Repair result (this run):** 14 of 17 files repaired by redirecting each stale
declaration to its verified live location (unique-basename match; every target
existence-checked before replacement). 3 declarations left deliberately — see
"Deliberately not repaired".

## Findings

1. **Drift cause is directory reorganization, not fabrication.** Every repaired
   path resolves to the same file at a newer location: the wiki's tier/namespace
   reorganization (`wiki/patterns/` → `wiki/patterns/03_validated/<topic>/`,
   `wiki/lessons/` → `wiki/lessons/03_validated/<topic>/`, `wiki/decisions/` →
   `wiki/decisions/02_validated/<topic>/`, `wiki/domains/cross-domain/` →
   topic subdirs `methodology-framework/`, `methodology-initiative/`,
   `methodology-artifacts/chains/`, `integration/`, `wiki/spine/super-model/` →
   `wiki/spine/super-model/`). The backlog frontmatter froze at declaration
   time; the files moved; readiness fields (up to 95 on
   post-anthropic-3-layer-m001) rode on top of declarations that no longer
   point at anything. This is the "readiness lies" class the pattern page
   describes, arriving via path rotation instead of phantom production.

2. **Two declarations carried human annotation inside the path string** —
   `raw/articles/multica-aimultica.md (Multica README + 29 fetched files)` and
   `tools/mcp_server.py (research-wiki MCP — 28 tools)`. Both base files exist;
   the annotation made the declaration unresolvable. Repaired to the bare path
   (the annotation survives verbatim in this log and in the task bodies).

3. **One declaration was stale-dated but real content existed under a newer
   date:** `wiki/log/2026-04-23-adapter-dataset-design.md` (T070, readiness 90)
   → the actual log is `wiki/log/2026-12-23-adapter-dataset-design.md` (same
   slug, December file). Redirected; flagged here because the date mismatch is
   worth a human glance (possible WSL-era vs live-host dating confusion, cf.
   the 2026-12-25 WSL2-era backend-rotation banner on the ingestion pipeline).

4. **One declaration named a file that never existed:**
   `wiki/lessons/agent-failure-taxonomy-six-classes-of-behavioral-failure.md`
   (E005). The taxonomy grew to seven classes during the April arc; the live
   page is `wiki/lessons/03_validated/enforcement-compliance/agent-failure-taxonomy-seven-classes-of-behavioral-failure.md`. Redirected to the seven-classes page.

## Repaired files (14)

- e010 / e011 (milestone-v2): second-brain-integration-requirements → `integration/` subdir
- e013: super-model → `wiki/spine/super-model/super-model.md`
- e014: project-self-identification-protocol → `methodology-framework/` subdir
- e015: wiki-gateway-tools epic → `pre-milestone/` subdir
- E001: local-model-vs-cloud decision → `02_validated/tools/`
- E002: adoption-guide wikilink-in-artifacts (malformed) → `wiki/spine/references/adoption-guide.md`
- E003: 9 paths → `methodology-initiative/`, `methodology-artifacts/chains/`, `methodology-framework/`, `02_validated/methodology/`
- E005: 16 paths → tiered `patterns/03_validated/`, `lessons/03_validated/`, `sources/ecosystem-projects/`; six-classes → seven-classes page
- sdlc-rules-and-structure epic: 3 paths → `methodology-framework/`
- post-anthropic m001: multica raw annotation stripped (file exists)
- post-anthropic m002: mcp_server.py annotation stripped; `.mcp.json` → `.mcp.json.template` (live template; a real `.mcp.json` is gitignored-by-convention on this hub)
- T070: adapter-dataset-design log → 2026-12-23 file

## Deliberately not repaired (3)

1. `E001` `[[aicp|AICP]]` — a wikilink, not a path, inside an `artifacts:`
   list; there is no single canonical AICP page (many source syntheses exist).
   The declaration was removed from the artifacts list (the wikilink remains in
   the epic body where it belongs). Surfaced here for audit.
2. `e008-m003-first-light-benchmark` `wiki/log/2026-04-24-k2-6-local-first-light.md`
   — the benchmark log genuinely was never produced (readiness 70, stage design;
   the module is not done). **This is a true phantom-artifact declaration and
   the pattern's check would correctly block a gate close.** Left in place:
   deleting it would launder the incomplete work. Module stays blocked until
   the log exists.
3. No readiness, progress, or maturity field was touched on any file — the
   audit corrected declarations only; completion semantics stay with the task
   owners and human review.

## Pattern-page consequence

The audit converts the pattern page's Instance 2 from "gap — not yet
implemented" to "gap observed and manually swept once; still not implemented in
the pipeline." A durable fix remains ~30 lines in the validate chain (read
task frontmatter, check declared paths at gate-close) — a tools change,
deferred to the hub's tooling lane, not this write lane.

## Post-chain

`python3 -m tools.pipeline post` — result recorded in the commit message for
this run (requirement: 0 validation errors).

## Backlinks

[[artifact-path-verification-at-gate-close|Artifact Path Verification at Gate Close]]
