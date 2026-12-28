---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: Multi-Stage Ingestion Beats Single-Pass Processing vs live carriers: April claims re-verified against 2026-12-28 ground truth — post-chain live (6 steps, 0-error gate, 1414 pages, 4883 typed edges from 783 pages), 'cycle not step' operating as the hub's actual evolution doctrine; v2 extensions NOT implemented in code (entity extraction = agent behavior, no tools/ code); OpenFleet FEEDS INTO edge historical (project retired)"
aliases:
  - "Ground-truth probe 2026-12-28 (hub-evolve) — Multi-Stage Ingestion carrier verification"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources: []
tags: [probe, ground-truth, multi-pass-ingestion, carrier-probe, evidence-log, evolution-agent, post-chain, entity-extraction]
---

# Ground-truth probe 2026-12-28 — Multi-Stage Ingestion Beats Single-Pass Processing (carrier verification)

> [!info] Read-only probe. Evidence log for the layered 2026-12-28 update on
> [[multi-stage-ingestion-beats-single-pass|Multi-Stage Ingestion Beats Single-Pass
> Processing]]. No hub content was mutated by this probe; it only read.

## Summary

The lesson (updated 2026-04-10) claims ingestion is a cycle, not a step, and
points at the post-ingestion chain as the structural implementation. Every
verifiable claim was re-checked against live ground truth on ai-workstation
2026-12-28. Verdict: the thesis HOLDS and is the hub's operating doctrine —
but the v2 "extensions" the April text implies are implemented (if at all) as
agent behavior, not as tools/ code, and the OpenFleet FEEDS INTO relationship
names a retired project.

## Probe results (all commands read-only, from hub root, 2026-12-28)

| # | Claim checked | Method | Result |
|---|---|---|---|
| 1 | "6-step post-ingestion pipeline … never skip it" | read `tools/pipeline.py` `post_chain()` (line 177) + live run | **LIVE.** 6 steps (indexes → manifest → validate → wikilinks → lint → layer indexes); `post` exits 1 on validation errors — the hard gate the lesson depends on. Tonight's baseline: 1,414 pages |
| 2 | Typed-edge density is the second-pass payoff | section-scoped parse of all `## Relationships` via `tools/common.py:parse_relationships` | **LIVE AND MEASURABLE:** 783 pages carry relationships, 4,883 typed edges, 91 distinct verbs (top: RELATES TO 1607, BUILDS ON 848, FEEDS INTO 520, DERIVED FROM 357) |
| 3 | "multi-pass cycle: extract → cross-reference → gaps → deepen" | `pipeline gaps`, `evolve --stale`, git log 2026-12-2x | **LIVE AS DOCTRINE.** The hub-evolve cron literally executes the deepen/cross-ref legs nightly (today's run: 44 stale evolved pages queued from `evolve --stale`; gaps/backlog tooling live). The cycle is institutionalized in scheduled agents, not code |
| 4 | v2 "entity extraction during ingestion" implemented? | grep `entit` across tools/*.py | **NOT IN CODE.** Zero entity-extraction logic in tools/ (only unrelated 'identity' hits). Entity decomposition (person/org/concept pages) happens as agent editorial behavior during synthesis, and typed edges live in markdown `## Relationships` sections parsed at post-time. Matches the wiki-knowledge-graph page's "markdown/YAML is sufficient at this scale" answer |
| 5 | watcher.py "event-driven auto-ingestion" hooks | read tools/watcher.py; pgrep/systemctl/crontab | **UNDIPLOYED** (consistent with the 2026-12-27 polling-vs-event-driven probe): code exists, no unit, no process. Note `.watcher-state.json` timestamp 2026-12-27T10:24 — a one-shot diff run touched it; still no daemon. Ingestion triggering is agent-invoked `pipeline` commands |
| 6 | "FEEDS INTO: [[openfleet\|OpenFleet]]" | `wiki/config/sister-projects.yaml` + filesystem | **HISTORICAL.** openfleet `status: deprecated` (annotation 2026-12-26); `~/openfleet` absent from ai-workstation (re-verified 2026-12-25/26/27 sibling probes) |

## Disposition

- The April text stays verbatim (adding ≠ discarding). A dated carrier banner
  was layered on the lesson, and the FEEDS INTO edge annotated in place.
- The "6 steps" figure and 23s/transcript batch figure are April-era claims;
  the step structure is confirmed live, the throughput figure is not
  re-measured here (out of scope, no live batch pending).
- No maturity promotion. No deletion.

## Relationships

- EVIDENCES: [[multi-stage-ingestion-beats-single-pass|Multi-Stage Ingestion Beats Single-Pass Processing]] (the page refreshed by this probe)
- RELATES TO: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]] (2026-12-25 executor banner)
- RELATES TO: [[wiki-knowledge-graph|Wiki Knowledge Graph]] (typed-edge measurement source)

## Backlinks

[[multi-stage-ingestion-beats-single-pass|Multi-Stage Ingestion Beats Single-Pass Processing]]
[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
[[wiki-knowledge-graph|Wiki Knowledge Graph]]
