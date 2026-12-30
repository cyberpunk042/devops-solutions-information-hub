---
title: "Ground-truth probe 2026-12-30 (hub-evolve, lane 1) — Validation Matrix pattern page re-verified against live upstream: cyberpunk042/openfleet validation-matrix/ confirmed 29 scenario files at remote HEAD 3d993f5c (last push 2026-04-22, repo public, not archived); page's structural-consistency claims hold verbatim against the real artifacts (not just the raw/ sample snapshot); local ~/openfleet absence stands; OpenArms non-adoption evidence remains frozen deprecated-ecosystem history"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
tags: [evidence-log, ground-truth, validation-matrix, openfleet, github-verification, carrier-status, read-only, 2026-12-30, evolution-agent]
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes only — GitHub REST/raw API against cyberpunk042/openfleet, filesystem ls. No mutation outside hub."
sources:
  - id: probe-openfleet-vm-remote-2026-12-30
    type: observation
    file: "https://api.github.com/repos/cyberpunk042/openfleet/contents/validation-matrix (read-only)"
    description: "GitHub API 2026-12-30 ~19:1x UTC: validation-matrix/ directory exists upstream at HEAD with EXACTLY 29 entries, matching the page's headline count. Filenames span the page's three categories: FL-01/FL-03 (2 fleet), HB-01/02/03/04/05/06/20 (7 heartbeat), TK-01..TK-42 (20 task). Repo state re-confirmed unchanged since the 2026-12-28 infrastructure-enforcement probe: public, archived=false, default branch main, pushed_at 2026-04-22T22:25:21Z, remote HEAD 3d993f5c (WSL2→VM migration guide, 2026-04-22)."
  - id: probe-vm-content-sample-2026-12-30
    type: observation
    file: "https://raw.githubusercontent.com/cyberpunk042/openfleet/main/validation-matrix/HB-03-has-messages.md (read-only)"
    description: "Raw fetch 2026-12-30: HB-03 scenario file confirms the page's two-section structure verbatim — '**Expected behavior:**' assertion line at top, then '## fleet-context.md' fenced block carrying the metadata line ('# MODE: heartbeat | injection: full | generated: 20:24:15'), role declaration, PO DIRECTIVES/MESSAGES/ASSIGNED TASKS sections. Identical skeleton to the page's documented scenario contract. The page's 'structural consistency principle' (constant skeleton, varying content) is therefore re-verified against LIVE upstream artifacts, not only the raw/articles/openfleet-validation-matrix-samples.md 649-line snapshot (649 lines = samples, not the full 2,444-line matrix)."
  - id: probe-local-absence-2026-12-30
    type: observation
    file: "ls ~/openfleet (read-only, ai-workstation)"
    description: "~/openfleet absent 2026-12-30 — local absence of the OpenFleet checkout stands (consistent with 2026-12-25/26/27/28 sibling probes). OpenFleet is DORMANT upstream + absent locally; the hub's page correctly cites the artifacts via the frozen raw/ snapshot, and the remote remains re-verifiable."
  - id: probe-openarms-vm-absence-2026-12-30
    type: observation
    file: "operator directive 2026-12-21 + 2026-12-28 probe record (carried forward)"
    description: "The page's OpenArms non-adoption evidence block ('5 methodology skills but no validation matrix') was measured in the OpenArms ecosystem, deprecated per sacrosanct operator directive 2026-12-21 (verbatim: \"it still talk about openarms but that is deprecated, an old idea no longer needed\"); cyberpunk042/openarms GitHub 404 per 2026-12-28 probe. The block is frozen historical ecosystem evidence — retained verbatim, not re-verifiable, not treated as live state."
---

# Ground-truth probe 2026-12-30 — Validation Matrix pattern page vs live upstream

## Summary

Flagged by `python3 -m tools.evolve stale` (source 'Structured Context Is Proto-Programming for AI Agents' updated 2026-12-29 under a page frozen at updated: 2026-04-13). Read-only re-verification of [[validation-matrix-test-suite-for-context-injection|Validation Matrix — Test Suite for Context Injection]] against the live cyberpunk042/openfleet GitHub repo. Verdict: the page HOLDS in full — 29 scenario files confirmed upstream (exact count and category split TK×20 / HB×7 / FL×2), two-section structure confirmed on raw content sample, dormant since 2026-04-22 as the 2026-12-28 probe recorded. No correction needed; a dated carrier-status banner layered on the page + last_reviewed stamp. The 2,444-line total stays attributed to the April measurement (raw snapshot is 649 lines of samples, not the full matrix).

## What was verified

| Page claim | Live check 2026-12-30 | Verdict |
|------------|----------------------|---------|
| 29 scenario files in OpenFleet validation-matrix/ | GitHub contents API: 29 entries | **CONFIRMED** |
| Category split TK(20)/HB(7)/FL(2) | Filenames: TK-×20, HB-×7, FL-×2 | **CONFIRMED** |
| Two-section structure (expected behavior + expected context) | HB-03 raw fetch matches contract verbatim | **CONFIRMED** |
| Repo public, not archived, dormant | pushed_at 2026-04-22T22:25:21Z, HEAD 3d993f5c — unchanged from 2026-12-28 probe | **CONFIRMED** |
| ~2,444 lines total | NOT re-measurable upstream without full clone (out of scope for read-only probe); remains April measurement | **FROZEN — attributed** |
| OpenArms non-adoption block | OpenArms deprecated (2026-12-21, sacrosanct), repo 404; block was April-frozen historical evidence | **FROZEN — attributed** |
| Local ~/openfleet checkout | Absent (sibling-probe consistent) | **CONFIRMED absent** |

## Method

Single-tool-call probes within minutes: GitHub contents API (directory listing), raw.githubusercontent.com fetch of one scenario file, commits API (HEAD/date), filesystem ls. All read-only. This is the same discipline as the 2026-12-28 infrastructure-enforcement probe, scoped to the validation-matrix directory specifically.

## Disposition

- Page content required NO correction — banner is carrier-status confirmation, not supersession.
- OpenArms and OpenFleet-local mentions retained verbatim (adding≠discarding); maturity stays `growing` — no promotion (human review lane).
- Source-drift flag (evolve stale) closed for this page via last_reviewed stamp.