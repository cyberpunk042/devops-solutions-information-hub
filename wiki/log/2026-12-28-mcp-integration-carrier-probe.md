---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — MCP Integration Architecture: implementation-claim re-verification: tool count drifted 17 → 28 (wiki_* functions in tools/mcp_server.py), no live MCP client on ai-workstation (.mcp.json absent; empty mcpServers in ~/.claude.json), watcher dormant (last_events frozen 2026-04-08), architecture stands but consumer layer is aspirational on this host"
type: note
domain: automation
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
sources:
  - id: probe-mcp-tools-mcp-server-py
    type: file
    file: tools/mcp_server.py
    title: tools/mcp_server.py — 28 wiki_* tool functions measured by read-only regex probe 2026-12-28
    ingested: 2026-12-28
  - id: probe-claude-json-mcp-servers
    type: file
    file: ~/.claude.json
    title: "~/.claude.json mcpServers entries — all empty objects ({}), no research-wiki registration on ai-workstation"
    ingested: 2026-12-28
  - id: probe-watcher-state-json
    type: file
    file: .watcher-state.json
    title: ".watcher-state.json — last_events frozen at 2026-04-08T10:45 (WSL2 era); timestamp field 2026-12-28T00:39 is a scheduled post-chain state rewrite, not watcher activity"
    ingested: 2026-12-28
tags: [ground-truth-probe, hub-evolve, mcp, implementation-claims, evidence-log]
---

# Ground-truth probe 2026-12-28 — MCP Integration Architecture

## Summary

Read-only carrier re-verification (2026-12-28, ai-workstation) for the lane-1
refresh of [[mcp-integration-architecture|MCP Integration Architecture]].
Verdict: the **architecture pattern stands** (one FastMCP server, prefix
namespaces, services layer), but the page's implementation status table has
drifted from ground truth in three measured ways. Evidence log for the
hub-evolve lane-1 stale-knowledge refresh (page frozen `updated: 2026-12-22`,
flagged stale by `pipeline evolve --stale` because DERIVED-FROM source
'Research Pipeline Orchestration' moved 2026-12-21 and the page's own status
claims predate the 2026-12-25/26 executor-rotation banners elsewhere in the hub).

## What was re-verified (read-only, ai-workstation, 2026-12-28)

1. **Tool count drift.** The page's status table says "17 tools" (and one
   example block says 26 tools across namespaces). A regex probe of
   `tools/mcp_server.py` measures **28 `wiki_*` tool functions**:
   `wiki_status, wiki_search, wiki_read_page, wiki_list_pages, wiki_post,
   wiki_fetch, wiki_fetch_topic, wiki_scan_project, wiki_gaps, wiki_crossref,
   wiki_sync, wiki_mirror_to_notebooklm, wiki_integrations, wiki_checkin,
   wiki_distill, wiki_backlog, wiki_log, wiki_gateway_query,
   wiki_gateway_template, wiki_gateway_contribute, wiki_gateway_orient,
   wiki_gateway_flow, wiki_gateway_timeline, wiki_gateway_docs,
   wiki_sister_project, wiki_gateway_compliance, wiki_gateway_health,
   wiki_methodology_guide`. The 2026-04-15 "RESOLVED" note's "26 tools" is
   also stale — counts on this page lag the code as the tool surface grows.
   Exact-count claims on tool surfaces are a recurring staleness class (cf.
   [[audit-numbers-age-fast-rebaseline-before-execute|Audit Numbers Age Fast —
   Rebaseline Before Execute]]); prefer "the current tool surface in
   `tools/mcp_server.py`" over frozen counts.
2. **No live MCP client on this host.** `.mcp.json` is absent (only
   `.mcp.json.template` exists; real file is gitignored and machine-generated
   per the portability directive). `~/.claude.json` `mcpServers` entries are
   all empty `{}`. No `tools.mcp_server` process running. The IMPLEMENTED
   claim is true of the **server code** but there is **no registered consumer
   on ai-workstation** — the consumer layer of the architecture is currently
   aspirational here. (Consistent with the 2026-12-26 executor-rotation
   banner on [[knowledge-evolution-pipeline|Knowledge Evolution Pipeline]]:
   the live executors are scheduled OpenClaw agents invoking the `pipeline`
   CLI directly, not an MCP client.)
3. **Watcher dormant.** `.watcher-state.json` `last_events` frozen at
   2026-04-08T10:45 (WSL2 era); no watcher process, no systemd unit. The
   file's top-level `timestamp` (2026-12-28T00:39) is a state-rewrite by a
   scheduled post-chain, not watcher activity — do not read it as liveness.
   Same finding class as the 2026-12-26 banner on
   [[knowledge-evolution-pipeline|Knowledge Evolution Pipeline]] and the
   2026-12-25 banner on [[wiki-event-driven-automation|Wiki Event-Driven
   Automation]].

## Verdict

Architecture and design knowledge: unchanged and stands. Implementation
currency: tool surface grew to 28 tools; consumer registration and watcher
daemon are dormant on this host — scheduled CLI lanes are the live executor.
No maturity promotion (human review); historical text retained verbatim;
dated banner layered on the page.