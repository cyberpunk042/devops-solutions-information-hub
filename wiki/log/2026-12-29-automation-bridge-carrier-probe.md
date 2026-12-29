---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — Lesson: Automation Is the Bridge Between Knowledge and Action — oldest stale [lesson] (updated 2026-04-10); thesis HOLDS and its carrier has rotated to the unattended scheduled-agent lanes themselves: post-chain live at tools/pipeline.py:177, all three DERIVED-FROM sources refreshed 2026-12-21/25/28, MCP consumer layer still aspirational (no .mcp.json; 28 wiki_* fns; watcher dormant; crontab empty) — executor-agnostic economics confirmed"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh). Read-only probes only: local file reads, grep counts, manifest inspection. No mutation outside this log + the lesson page banner."
sources:
  - id: probe-post-chain-live-2026-12-29
    type: observation
    file: "read-only: tools/pipeline.py, wiki/manifest.json, wiki/config/wiki-schema.yaml"
    description: "Carrier re-verification 2026-12-29: post_chain defined at tools/pipeline.py:177 and wired to post/evolve/gateway entry points (lines ~1155/1319/1407); manifest regenerated 2026-12-29T06:24:22+00:00; the maintenance post-chain the lesson's 'bridge' thesis describes is the live carrier of this very hub-evolve run."
  - id: probe-mcp-consumer-absent-2026-12-29
    type: observation
    file: "read-only: tools/mcp_server.py, .mcp.json (absent), .watcher-state.json, crontab -l"
    description: "MCP/event/hook leg status 2026-12-29: tools/mcp_server.py defines 28 wiki_* tool functions (consistent with the 2026-12-28 MCP probe); .mcp.json absent (no registered MCP consumer); .watcher-state.json last_events frozen 2026-12-28T00:39 (dormant, WSL2-era pattern persists); user crontab empty (0 lines) — the live automation executors are the scheduled OpenClaw agent lanes invoking the CLI, not Claude Code hooks or MCP."
  - id: probe-derived-sources-refreshed-2026-12-29
    type: observation
    file: "read-only: wiki/domains/automation/research-pipeline-orchestration.md, wiki/domains/automation/wiki-event-driven-automation.md, wiki/domains/automation/mcp-integration-architecture.md"
    description: "All three DERIVED-FROM sources of the lesson are present and recently refreshed: Research Pipeline Orchestration updated 2026-12-21; Wiki Event-Driven Automation updated 2026-12-25 (ecosystem-membership banner); MCP Integration Architecture updated 2026-12-28 (implementation-claims banner). The lesson's stale flag was source-movement staleness, not thesis decay."
tags: [evidence-log, ground-truth, hub-evolve, automation, bridge, knowledge-action, mcp, event-driven, carrier-rotation, executor-agnostic, read-only, "2026-12-29", evolution-agent]
---

# Ground-truth probe 2026-12-29 — Automation Is the Bridge Between Knowledge and Action

## Summary

Read-only carrier re-verification (2026-12-29, ai-workstation) for the lane-1
refresh of [[automation-is-bridge-between-knowledge-and-action|Lesson — Automation Is
the Bridge Between Knowledge and Action]] — the oldest stale `[lesson]` in the
`pipeline evolve --stale` queue alongside its sibling (page frozen
`updated: 2026-04-10`, flagged because all three of its DERIVED-FROM sources moved:
Research Pipeline Orchestration 2026-12-21, Wiki Event-Driven Automation 2026-12-25,
MCP Integration Architecture 2026-12-28). Verdict: the **thesis HOLDS** — and the
strongest evidence for it is this run itself: an unattended scheduled agent lane,
with zero human bookkeeping, is actively converting wiki knowledge into wiki
mutation through the pipeline bridge. The lesson's *predicted* carriers (MCP
servers, event hooks, watcher daemons) are still the aspirational leg on this host;
the *actual* carrier rotated to scheduled CLI agents — an executor-agnostic
confirmation, not a weakening (same verdict shape as the 2026-12-28
[[2026-12-28-mcp-integration-carrier-probe|MCP probe]] and the 2026-12-29
[[2026-12-29-wiki-maintenance-refresh-completion-probe|maintenance completion probe]]).

## What was re-verified (read-only, ai-workstation, 2026-12-29)

1. **The bridge exists and is load-bearing.** `post_chain` is defined at
   `tools/pipeline.py:177` and wired into the `post`/`evolve`/`gateway` entry
   points; the hub manifest regenerated 2026-12-29T06:24 UTC. Every wiki mutation
   this week — including the sibling refresh banners on the lesson's own source
   pages — passed through it. The lesson's core claim ("without the automation
   layer the wiki is an archive") is contradicted by the wiki's own growth:
   1,447 pages and ~4,925 typed relationships maintained unattended.
2. **The MCP/event/hook leg is unchanged since the 2026-12-28 probe.**
   `tools/mcp_server.py` still defines **28 `wiki_*` tool functions**; `.mcp.json`
   is absent (no registered MCP consumer on this host); `.watcher-state.json`
   `last_events` are frozen 2026-12-28T00:39 (dormant); the user crontab is empty.
   The lesson's "three granularities" framing (orchestration / event response /
   interface exposure) is accurate as a map — but only the *orchestration*
   granularity is live-executing here; the other two are documented targets whose
   server code exists without a consumer. This matches the 2026-12-28
   implementation-claims banner on [[mcp-integration-architecture|MCP Integration
   Architecture]] — no new drift, no correction needed.
3. **All three DERIVED-FROM sources are current.** Research Pipeline
   Orchestration (updated 2026-12-21), Wiki Event-Driven Automation (2026-12-25,
   ecosystem-membership banner), MCP Integration Architecture (2026-12-28,
   implementation-claims banner). The lesson's stale flag is source-movement
   staleness; the synthesis text itself cites historical user directives verbatim
   (no live-state numeric claims to drift — same no-drift finding as the sibling
   probes).
4. **Ecosystem membership is historical.** The lesson's Applicability section and
   source chain predate the 2026-12-21 deprecation. Per the sacrosanct operator
   directive (verbatim,
   `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
   *"the hub still talk about openarms but that is deprecated, an old idea no
   longer needed"*. OpenArms/OpenFleet/AICP references in the April text are
   frozen historical context (hosts absent per the 2026-12-25/26 probes); the
   bridge thesis is project-agnostic and stands on this hub's own operation.

## Verdict

Thesis HOLDS. Refresh = carrier-status confirmation + executor-rotation
annotation. The lesson predicted the bridge; the bridge shipped; the executor
rotated twice (April interactive Claude Code + watcher → scheduled OpenClaw
agent lanes) without the economics changing — which is precisely the
"intelligence lives in the tools, not the model/executor" durability claim the
lesson makes. Banner layered on the lesson page; all April text retained verbatim
(adding ≠ discarding); no maturity promotion.