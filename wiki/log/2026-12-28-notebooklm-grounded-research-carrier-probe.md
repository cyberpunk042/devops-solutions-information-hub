---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — NotebookLM grounded-research lesson carrier re-verified: PleasePrompto archived, claude-world alive, notebooklm-py 0.8.7 current but NOT installed on this host"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh support)"
sources:
  - id: live-probe-github-pypi-2026-12-28
    type: web
    url: https://api.github.com/repos/claude-world/notebooklm-skill
    description: "Read-only GitHub API + PyPI index probe 2026-12-28 ~10:1x UTC (api.github.com repos/releases, pip index versions notebooklm-py, pipeline integrations)."
tags: [evidence-log, ground-truth, notebooklm, notebooklm-py, "2026-12-28", evolution-agent]
---

# Ground-truth probe — NotebookLM grounded-research lesson carrier re-verification (2026-12-28)

## Summary

Read-only probe supporting the layered carrier-status banner on
[[notebooklm-as-grounded-research-engine|NotebookLM as Grounded Research Engine
Not Just Note Storage]] (updated 2026-04-13, flagged stale by
`pipeline evolve --stale`: its DERIVED-FROM source
[[notebooklm-skills|NotebookLM Skills]] moved 2026-12-24). The lesson's
architectural thesis — source-grounding constraint as the value proposition —
HOLDS unchanged; what rotated is the carrier landscape.

## Findings (all read-only, 2026-12-28)

1. **PleasePrompto/notebooklm-skill still ARCHIVED.** api.github.com:
   `archived: true`, pushed_at 2026-09-10T07:43:47Z, 7810 stars (was 7810-class;
   description unchanged). Companion **PleasePrompto/notebooklm-mcp** also
   archived, pushed 2026-09-10T07:43:58Z, 3453 stars. Confirms the 2026-12-24
   refresh on [[notebooklm-skills]]; no further change in 4 days.
2. **claude-world/notebooklm-skill alive, unchanged since the 2026-12-24 refresh.**
   `archived: false`, pushed 2026-10-21T05:52:48Z, 522 stars, latest release
   **v1.4.0 published 2026-10-21T05:49:18Z** — still the newest release; no
   v1.5 activity between 2026-12-24 and 2026-12-28.
3. **notebooklm-py current version 0.8.7** (PyPI index: 0.8.7 is latest, ahead
   of the 0.8.x line the claude-world README pins). This is a version drift
   worth noting on the notebooklm-py-cli page's dependency notes, not a thesis
   change.
4. **NOT installed on this host.** `importlib.metadata` PackageNotFoundError for
   notebooklm-py; no `notebooklm` binary on PATH; `python3 -m tools.pipeline
   integrations`: notebooklm installed=NO responsive=NO (install hint
   `uv pip install notebooklm-py[browser]`). Same uninstalled-carrier pattern
   as the 2026-12-26 Obsidian/NotebookLM decision probe
   ([[2026-12-26-obsidian-notebooklm-decision-staleness-probe|probe]]) and the
   2026-12-27 Claude-Code-hook siblings.
5. **Lesson thesis status.** The 2026-04 lesson's core claims — three
   independent implementations converging on grounded-Q&A-as-brain; constraint
   as value proposition; layered usage vs. wiki compounding — are unaffected by
   the archive/alive rotation. The PleasePrompto evidence leg is now historical
   (repo archived, maintenance ended 2026-09-10), retained verbatim per
   adding≠discarding.

## Method

api.github.com (repos + releases/latest, both PleasePrompto and claude-world
repos), `pip index versions notebooklm-py` (PyPI), system python3
importlib.metadata, `python3 -m tools.pipeline integrations`, ls PATH probes.
No venv. No mutation beyond this evidence log. 2026-12-28.