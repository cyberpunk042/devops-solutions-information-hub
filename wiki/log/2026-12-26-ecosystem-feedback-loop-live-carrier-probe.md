---
title: "Ground-truth probe — Ecosystem Feedback Loop live carriers (sovereign-os wikiops + selfdef runbook feedback)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: probe-2026-12-26-read-only
    type: observation
    project: sovereign-os
    path: "tools/wikiops.py, config/wikis.toml.example, AGENTS.md, context.md, docs/standing-directives/2026-07-19-notification-wiki-operability-mode.md"
    description: "Read-only probe of ai-workstation 2026-12-26: repo files, hub tools; no sovereign-os or hub file was mutated by the probe."
tags: [ground-truth, sovereign-os, selfdef, feedback-loop, wikiops, evolution-agent, probe]
---

## Summary

Read-only ground-truth probe (2026-12-26, evolution-agent run) supporting the
2026-12-26 layered refresh of
[[ecosystem-feedback-loop-wiki-as-source-of-truth|Ecosystem Feedback Loop — Wiki
as Source of Truth]]. No sovereign-os file was mutated.

## Findings

1. **Retired ecosystem absent (confirmed).** `~/OpenFleet`, `~/openfleet`,
   `~/OpenArms`, `~/openarms`, `~/AICP`, `~/devops-control-plane` all
   `No such file or directory` on ai-workstation 2026-12-26. OpenArms
   deprecation: operator directive 2026-12-21, verbatim (sacrosanct,
   `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
   *"the second-brain / devops-information-hub is outdated, it still talk about
   openarms but that is deprecated, an old idea no longer needed"*. The pattern
   page's OpenArms/OpenFleet/AICP/devops-control-plane consumers are historical.

2. **The wiki-as-source-of-truth posture is codified standing law in
   sovereign-os.** `sovereign-os/context.md` line 15 names
   `cyberpunk042/devops-solutions-information-hub` as the "third piece" —
   "Second-brain / wiki / decision log / paper archive", posture **READ-ONLY**
   from runtime+IPS sessions. `sovereign-os/AGENTS.md` rule 4: "Wiki mutations
   ONLY through the target wiki's own tool chain — `tools/wikiops.py`,
   dry-run default; pass `--stage` so the target wiki's methodology engine
   ALLOWED/FORBIDDEN gates the op; the info-hub is otherwise READ-ONLY from
   here."

3. **The consume leg is mechanized (live channel).**
   `sovereign-os/tools/wikiops.py` (SDD standing directive
   `docs/standing-directives/2026-07-19-notification-wiki-operability-mode.md`,
   operator verbatim: *"the ai will have a mode where it uses the wiki through
   python which calls make changes, insertions, deletions or whatever
   operability to the wiki aimed at or default one"*): a target-wiki registry
   (`config/wikis.toml`, `default = "info-hub"`) dispatching ops
   `scaffold post crossref contribute archive move search status` into the
   info-hub's OWN validated tool chain (`tools/pipeline.py`, `tools/gateway.py`)
   — mutations dry-run by default, `--apply` to execute, methodology stage
   gates respected, outcomes emitted through notifykit. The hub's MCP server
   (`tools/mcp_server.py`: `wiki_gateway_query`, `wiki_gateway_contribute`,
   `wiki_gateway_orient`, `wiki_gateway_flow`) is the same surface exposed as
   MCP tools. This is the pattern's "consumer projects adopt pieces, filtered
   by domain profile" leg — now a governed CLI/MCP channel instead of exported
   YAML profiles.

4. **The feed-back leg has a verified live instance.** `selfdef/context.md`
   (2026-07-02 arc) records that two selfdef CI/alert findings required NEW
   info-hub runbooks — *"2 NEW info-hub runbooks (authored, `pipeline post`
   PASS, merged as info-hub PR #22 — merge-ordered BEFORE selfdef CI so Gate 3b
   resolves)"* — an operational lesson from production flowing BACK into the
   wiki through the wiki's own quality gate, exactly the bidirectional flow the
   pattern describes. `selfdef` and `sovereign-os` are the live ecosystem
   anchors (the "two ultimate solutions" framing, operator verbatim 2026-05-19:
   *"Continue Endlessly to toward the two ultimate solutions and their
   perfectioning and high UX/Developer Experience."*).

5. **Pattern doctrine affirmed executor-agnostic.** The feedback loop needs
   (a) a central wiki with tooling, (b) consumers that adopt filtered pieces,
   (c) a discipline that production learnings flow back. All three hold on this
   host with sovereign-os + selfdef + the hub's agent fleet as carriers; the
   April evidence (OpenArms 24-artifact chain, OpenFleet immune-system rules)
   remains valid historical record (adding≠discarding).

## Verdict

The Ecosystem Feedback Loop pattern is live on ai-workstation with a
mechanized consume leg (wikiops registry + MCP gateway tools) and a verified
feed-back instance (selfdef → info-hub PR #22 runbooks). The page's four
original consumer instances are historical; refreshed banner + relationships
layered on the pattern page the same day.