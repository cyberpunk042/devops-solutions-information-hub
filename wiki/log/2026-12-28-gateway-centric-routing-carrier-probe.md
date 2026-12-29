---
title: "Ground-truth probe 2026-12-28 (hub-evolve) — Gateway-Centric Routing: carrier-status re-verification: pattern HOLDS with a new live carrier (sovereign-gatewayd agentic path, SDD-712); OpenArms/OpenFleet instances confirmed historical (deprecated/dormant); wiki-MCP instance's '15 tools' figure drifted to 28"
type: note
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-28
updated: 2026-12-28
sources:
  - id: probe-sovereign-gatewayd-main-rs
    type: file
    file: /home/jfortin/sovereign-os/crates/sovereign-gatewayd/src/main.rs
    title: sovereign-os crates/sovereign-gatewayd/src/main.rs — SOVEREIGN_GATEWAY_AGENTIC env doc (default OFF; "sovereign_agentic":true runs the ReAct loop inside the daemon, SDD-712), safety-spine env family, coat/cache envs — read at HEAD d9872b29 on 2026-12-28
    ingested: 2026-12-28
  - id: probe-sovereign-gatewayd-layout
    type: file
    file: /home/jfortin/sovereign-os/crates/sovereign-gatewayd/src/
    title: sovereign-gatewayd src layout at HEAD d9872b29 — main.rs, agentic.rs (565 lines), http.rs, lib.rs, neural_rag.rs, model_fixture.rs
    ingested: 2026-12-28
  - id: probe-mcp-tool-count-sibling
    type: file
    file: wiki/log/2026-12-28-mcp-integration-carrier-probe.md
    title: Sibling lane-1 probe 2026-12-28 measured 28 wiki_* functions in tools/mcp_server.py (page under refresh claimed 15)
    ingested: 2026-12-28
tags: [ground-truth-probe, hub-evolve, gateway, routing, evidence-log]
---

# Ground-truth probe 2026-12-28 — Gateway-Centric Routing

## Summary

Read-only carrier re-verification (2026-12-28, ai-workstation) for the
lane-1 refresh of [[gateway-centric-routing|Gateway-Centric Routing]]
(`updated: 2026-12-22`, flagged stale by `pipeline evolve --stale` because
DERIVED-FROM sources OpenClaw (2026-12-24) and OpenFleet (2026-12-25) both
moved). Verdict: the **pattern holds and its strongest live carrier is
newly verified** — sovereign-os's gatewayd now hosts a server-side agentic
path (SDD-712), making the gateway itself a routing+execution control plane,
not just a policy boundary. Two of the page's four instances are confirmed
historical (OpenArms deprecated per sacrosanct 2026-12-21 operator directive;
OpenFleet upstream dormant per sibling 2026-12-25 banners); the fourth
instance's frozen tool count has drifted (15 → 28).

## What was re-verified (read-only, 2026-12-28)

1. **New live carrier — sovereign-gatewayd agentic path.** At sovereign-os
   HEAD `d9872b29`, `crates/sovereign-gatewayd/src/main.rs` documents
   `SOVEREIGN_GATEWAY_AGENTIC` (verbatim, env help): *"enable server-side
   agentic tool use (default OFF); when on, a /v1/chat/completions request
   with \"sovereign_agentic\":true runs the ReAct loop inside the daemon
   (SDD-712)."* The daemon ships `agentic.rs` (565 lines) alongside the
   http.rs surface, a pure/read-only tool catalog (calc, time, string ops,
   recall, RAG search), plus a safety spine (input screening, output
   redaction) and coat-deliberation/cache envs — i.e. the gateway enforces
   policy AND now executes tool loops centrally, which is precisely the
   page's "single control plane, policy at the boundary" claim taken one
   level further. Read-only inspection only; no mutation performed.
2. **OpenArms instance — historical.** Deprecated per operator directive
   2026-12-21 (*"an old idea no longer needed"* — verbatim, sacrosanct;
   `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`).
   The page already carries a dated warning banner for this; confirmed
   adequate, no further annotation needed.
3. **OpenFleet instance — historical upstream.** Retired as a live project
   on this host; upstream repo public+dormant per sibling lane-1 banners
   2026-12-25/26 (quality-failure-prevention and obsidian-infrastructure
   probes). Instances retained verbatim as frozen record (adding ≠
   discarding).
4. **Wiki MCP Server instance — figure drift.** The page's Instances section
   says "15 tools"; the sibling 2026-12-28 MCP probe measured **28
   `wiki_*` functions** in `tools/mcp_server.py` at this commit. Frozen
   counts on tool surfaces lag code (cf. Audit Numbers Age Fast). Also per
   the sibling probe: no MCP consumer is registered on ai-workstation
   (`.mcp.json` absent), so the "any Claude Code conversation discovers the
   MCP server via .mcp.json" consumer path is aspirational on this host —
   live executors use the pipeline CLI.

## Verdict

Pattern: **HOLDS**. Instances: 1 historical (OpenArms, deprecated), 1
historical-upstream (OpenFleet, dormant), 1 live-but-count-drifted (wiki
MCP), and 1 newly verified live carrier that the page does not yet name:
**sovereign-gatewayd** (SDD-712 agentic path + safety spine). Recommendation
recorded for the page refresh: add sovereign-os as a dated instance/banner
anchor rather than rewriting the frozen April-era instance prose.
