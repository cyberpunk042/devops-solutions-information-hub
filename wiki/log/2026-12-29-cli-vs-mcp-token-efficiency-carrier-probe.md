---
title: "Ground-truth probe 2026-12-29 (hub-evolve) — CLI Tools Beat MCP for Token Efficiency: thesis HOLDS and is now vendor-confirmed; Anthropic's own engineering post (Code Execution with MCP, anthropic.com/engineering/code-execution-with-mcp, fetched 2026-12-29) names eager MCP tool-definition loading + intermediates passing through the model as the cost mechanisms and measures 150,000 → 2,000 tokens (−98.7%) for on-demand file-reading vs direct tool calls; wiki's own instance drifted 17 → 26 (2026-04-15 note) → 28 wiki_* tools (re-measured 2026-12-29, sibling 2026-12-28 probe)"
type: note
domain: ai-agents
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
sources:
  - id: probe-cli-tools-beat-mcp-lesson
    type: wiki
    file: wiki/lessons/03_validated/tools-architecture/cli-tools-beat-mcp-for-token-efficiency.md
    title: The lesson page itself — frozen at updated 2026-04-10, flagged stale by `pipeline evolve --stale`
    ingested: 2026-12-29
  - id: probe-mcp-server-py-wiki-count
    type: file
    file: tools/mcp_server.py
    title: "28 wiki_* tool functions re-measured by read-only regex probe (`grep -c 'def wiki_'`) 2026-12-29"
    ingested: 2026-12-29
  - id: probe-anthropic-code-execution-with-mcp
    type: online-docs
    url: https://www.anthropic.com/research/code-execution-with-mcp
    title: "Anthropic engineering post — Code execution with MCP: Building more efficient agents (fetched 2026-12-29; original URL anthropic.com/engineering/code-execution-with-mcp redirects to /research/)"
    ingested: 2026-12-29
  - id: probe-mcp-integration-carrier-2026-12-28
    type: wiki
    file: wiki/log/2026-12-28-mcp-integration-carrier-probe.md
    title: "Sibling probe 2026-12-28 — MCP Integration Architecture: 28 tools, no live MCP consumer on ai-workstation, watcher dormant"
    ingested: 2026-12-29
tags: [ground-truth-probe, hub-evolve, cli-vs-mcp, token-efficiency, evidence-log]
---

# Ground-truth probe 2026-12-29 — CLI Tools Beat MCP for Token Efficiency

## Summary

Read-only carrier re-verification (2026-12-29, ai-workstation) for the lane-1
refresh of [[cli-tools-beat-mcp-for-token-efficiency|CLI Tools Beat MCP for
Token Efficiency]]. The lesson was frozen at `updated: 2026-04-10` (flagged by
`pipeline evolve --stale` because its DERIVED-FROM sources 'Claude Code'
(moved 2026-12-22) and 'MCP Integration Architecture' (moved 2026-12-28) both
advanced). Verdict: **thesis HOLDS and has been strengthened by the ecosystem
itself** — Anthropic, the MCP vendor, has published an engineering post
confirming the exact cost mechanisms the April lesson identified and quantifying
the on-demand alternative. Two stale figures on the lesson page are recorded,
not scrubbed (adding ≠ discarding).

## What was re-verified (read-only, 2026-12-29)

1. **Vendor confirmation of the mechanism (external, online).** Anthropic's
   "Code execution with MCP" engineering post (fetched 2026-12-29 from
   anthropic.com/engineering/code-execution-with-mcp → /research/) names the two
   failure modes in the lesson's own terms: (a) "Most MCP clients load all tool
   definitions upfront directly into context" — the eager-schema-loading the
   April lesson called context pollution; (b) intermediate tool results passing
   through the model twice. It then measures the lazy/on-demand alternative:
   presenting MCP tools as filesystem code APIs the agent reads only what it
   needs — "This reduces the token usage from 150,000 tokens to 2,000 tokens—a
   time and cost saving of 98.7%." That is the same lazy-loading-vs-eager-loading
   mechanism as the Playwright CLI comparison, now confirmed by the protocol's
   own creators and expressed as a first-party recommendation (code execution
   over direct tool exposure at scale). The April lesson's "practitioner
   consensus" framing predates this and is now a vendor position.
2. **The hub's own instance drifted, exactly as the lesson predicts.** The
   lesson's How-This-Connects table says "26 MCP tools (as of 2026-04-15, grown
   from 17)". Re-measured 2026-12-29: `grep -c "def wiki_" tools/mcp_server.py`
   → **28**. The sibling 2026-12-28 carrier probe
   ([[2026-12-28-mcp-integration-carrier-probe|MCP Integration Architecture
   probe]]) already established: no live MCP client on ai-workstation (`.mcp.json`
   absent, `~/.claude.json` mcpServers all empty), watcher dormant since
   2026-04-08, and the live execution path is the `pipeline` CLI invoked directly
   by scheduled agents. The lesson's operational claim — CLI+skills is the
   working default, MCP-for-discoverability is the aspirational layer — is
   still the accurate description of this host eight-plus months later.
3. **Applicability-section carriers.** OpenFleet: upstream repo public+dormant
   per the 2026-12-25/26 sibling lane-1 banners (e.g.
   [[2026-12-28-gateway-centric-routing-carrier-probe]]); the April
   "each fleet agent is a Claude Code instance" reasoning is retained as
   historical context, not live state. AICP / devops-control-plane: AICP
   working copy absent from this host as of 2026-12-23 (T026 banner); the
   "establish CLI-first default" prescription is project-agnostic and stands.
   Claude Code concept page: refreshed 2026-12-22 (source movement, thesis
   intact — its MCP-always-loaded vs Skills-invoked table still matches).

## Verdict

Thesis holds; no contradicting evidence found. One figure drifted (26 → 28 wiki
MCP tools — the recurring "counts on tool surfaces age fast" class, already
named on the sibling probe page). One external upgrade: the cost argument moved
from practitioner-measured to vendor-confirmed with a published 98.7% figure.
No page deletion or maturity change; April text retained verbatim.