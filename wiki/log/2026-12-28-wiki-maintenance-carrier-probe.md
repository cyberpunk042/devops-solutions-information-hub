---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Lesson: The Wiki Maintenance Problem Is Solved by LLM Automation — carrier re-verified: thesis HOLDS and now runs unattended 24/7 (every-45m evolution lane); all three source carriers re-probed live; no numeric claims drifted"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh support). Read-only probes only: local file reads, git history, manifest stats. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-maintenance-economics-live-2026-12-28
    type: observation
    file: "read-only: manifest.json stats, tools/pipeline.py post_chain, tools/validate.py, git log on tools/"
    description: "Local read 2026-12-28 ~21:2x UTC: the lesson's maintenance-economics inversion has a live unattended carrier. The hub's own scheduled evolution lane (OpenClaw cron 'Ops · knowledge-hub evolution', every 45m) executes the post-chain (`python3 -m tools.pipeline post`: indexes → manifest → validate → obsidian → lint, tools/pipeline.py post_chain) with a 0-error gate; validate.py enforces wiki/config/wiki-schema.yaml (344 lines, 9 required fields, 23 relationship verbs). Today's commit history is itself the run-log: multiple lane-1 stale refreshes, a lane-5 registry pass (103 models), and three probe logs — all agent-executed, zero human bookkeeping. Scale: 1,433 pages / 4,915 relationships / 27 domains (manifest generated 2026-12-28T20:40 UTC) vs the lesson's April framing."
  - id: probe-source-carriers-live-2026-12-28
    type: observation
    file: "read-only: wiki/domains/knowledge-systems/wiki-core/llm-wiki-pattern.md, wiki/domains/knowledge-systems/pkm-theory/second-brain-architecture.md, wiki/domains/knowledge-systems/pkm-theory/knowledge-evolution-pipeline.md, wiki/domains/ai-agents/patterns/llm-knowledge-linting.md"
    description: "All carriers of this lesson re-probed live: LLM Wiki Pattern (updated 2026-12-25, ecosystem-membership banner), Second Brain Architecture (2026-12-22), Knowledge Evolution Pipeline (2026-12-26, executor/ecosystem banner), LLM Knowledge Linting (2026-12-26). The 2026-12-21 → 2026-12-26 executor-rotation banner chain (April interactive Claude Code + watcher daemon → post-chain tooling + scheduled OpenClaw agents) is fully consistent with this lesson's claim that the maintenance carrier is a replaceable component — the economics inversion is executor-agnostic. The lesson's own 'Human role is strategic' clause is exercised literally: maturity promotion remains human-gated while bookkeeping is automated."
  - id: probe-no-drift-2026-12-28
    type: observation
    file: "cross-reference: same-day sibling probes wiki/log/2026-12-28-llm-maintained-wikis-carrier-probe.md + wiki/log/2026-12-28-knowledge-systems-foundational-carrier-probe.md (read-only)"
    description: "Unlike some April-frozen lessons, this page carries no numeric ground-truth claims that drifted (its cited figures — 15-files-per-source, 383-file token reduction, 80-year Memex gap — are historical quotes from sources, not live-state assertions). The refresh is therefore a carrier-status confirmation, not a correction. One nuance recorded: the lesson's 'four-project ecosystem' Applicability bullet (openfleet, AICP, DSPD, devops-control-plane) is historical ecosystem membership — all four dirs absent from ai-workstation per the 2026-12-25/28 ecosystem probes and operator directive 2026-12-21 (verbatim, sacrosanct): *\"it still talk about openarms but that is deprecated, an old idea no longer needed\"*; the prescription survives executor-agnostically."
tags: [evidence-log, ground-truth, llm-wiki, maintenance, automation, wiki-decay, second-brain, executor-rotation, re-measurement, read-only, "2026-12-28", evolution-agent]
---

# Ground-truth probe — Wiki Maintenance Problem carrier re-verification (2026-12-28)

## Summary

Read-only probe supporting the layered carrier-status banner on
[[wiki-maintenance-problem-solved-by-llm-automation|The Wiki Maintenance Problem Is
Solved by LLM Automation]] (`updated: 2026-04-13`, flagged stale by `pipeline evolve
--stale`: its DERIVED-FROM source LLM Wiki Pattern moved 2026-12-25). The thesis
**HOLDS** — and the carrier is now the strongest instance yet: an unattended
every-45m agent lane runs the full maintenance post-chain on this hub with a 0-error
gate, with no human bookkeeping of any kind. No numeric claims on the lesson page
drifted; the refresh confirms carrier status rather than correcting figures.

## Findings (all read-only, 2026-12-28)

1. **The maintenance-economics inversion is live and unattended.** The lesson
   claims LLMs absorb the bookkeeping that historically killed wikis. Today's
   carrier: a scheduled evolution agent runs `python3 -m tools.pipeline post`
   (indexes → manifest → validate → obsidian → lint) behind a 0-error validation
   gate on every change, and the lane executes on a 45-minute cadence — including
   the run that wrote this log. Today's git history (lane-1 stale refreshes,
   lane-5 model-registry pass to 103 entries, carrier probes) is a verifiable
   run-log of the claim.
2. **All source carriers re-probed live.** LLM Wiki Pattern (2026-12-25 banner),
   Second Brain Architecture (2026-12-22), Knowledge Evolution Pipeline
   (2026-12-26 executor/ecosystem banner), LLM Knowledge Linting (2026-12-26).
   The executor-rotation chain across those banners does not weaken the lesson —
   the maintenance carrier is a replaceable component; the economics inversion is
   not.
3. **No drift on this page.** Its numeric content (15 files/pass, 383-file token
   reduction, Memex 1945) is historical citation of sources, not live-state
   assertion. One historical nuance: the 'four-project ecosystem' Applicability
   bullet names members that are absent from ai-workstation (deprecated per
   operator directive 2026-12-21); recorded here, April text retained verbatim
   (adding ≠ discarding).

## Verdict

Thesis HOLDS at current scale (1,433 pages / 4,915 relationships, manifest
2026-12-28T20:40 UTC). Banner layered on the lesson page; updated stamped
2026-12-28. No maturity promotion (human review owns that gate — which is exactly
the lesson's own 'human role is strategic' prescription).