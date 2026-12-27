---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: MCP vs CLI for Tool Integration vs live carriers: CLI+Skills default LIVE and strengthened (CLAUDE.md routes every routine op CLI-or-MCP, routing.md calls the 28-tool MCP catalog 'deferred'); MCP server code exists (28 @server.tool decorators) but research-wiki MCP was NEVER registered on ai-workstation (.mcp.json absent, template points at a .venv this host forbids); planned NotebookLM/Obsidian MCP wrappers never landed"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes; no mutation beyond this log + the decision-page banner"
sources:
  - id: probe-claude-md-routing-2026-12-27
    type: observation
    file: "CLAUDE.md (lines 53-75), .claude/rules/routing.md (line 51)"
    description: "Live read 2026-12-27: CLAUDE.md Hard Rule 8 'Behave FROM the project, not OVER it. MCP/CLI/loaded knowledge are the operating system'; the routing table (lines 66-75) pairs every routine op as 'CLI OR MCP' (status = 'pipeline status OR wiki_status MCP', gaps, search, checkin, distill, gateway health/compliance/flow). routing.md line 51: 'MCP Tool Catalog (28 tools, deferred — load via ToolSearch when needed)' with a 2026-04-27 verification gate that removed 2 phantom tools from an earlier '30 tools' claim. tools/mcp_server.py: FastMCP server, 28 @server.tool() decorators counted live, last modified 2026-05-09. The decision's own '13 tools' figure is stale relative to these carriers."
  - id: probe-mcp-registration-2026-12-27
    type: observation
    file: ".mcp.json (absent), .mcp.json.template, tools/setup.py (lines 52-56, 463-497), `claude mcp list` output"
    description: "Live read 2026-12-27: no .mcp.json in the hub on ai-workstation (gitignored, generated per-machine by `python3 -m tools.setup --init`; template sets command to {{BRAIN_ROOT}}/.venv/bin/python and setup.py's venv_python() hardcodes .venv — a host this operator forbids bootstrapping; system python3 is the standing rule). `claude mcp list` shows user-level MCPs (Claude Docs, Context7, Google Drive connected; Monte Carlo + Hugging Face need auth) and NO research-wiki entry. The decision's planned NotebookLM/Obsidian MCP wrappers never materialized; tools/integrations.py wraps the CLIs (obsidian, notebooklm-py) directly instead."
  - id: probe-env-premise-2026-12-27
    type: observation
    file: "host state: no /home/jfortin/devops-solutions-information-hub/.venv; `python3 -m tools.pipeline status` clean on system python3"
    description: "Live read 2026-12-27: CLAUDE.md Hard Rule 5 ('Use .venv/bin/python for tools.* invocations; system python3 lacks venv-only deps') does not hold on ai-workstation — there is no .venv and system python3 runs pipeline status/gaps/evolve cleanly (340 raws, 1387 pages). The venv premise is WSL/Windows-era (portability directive lineage 2026-04-16); environment drift, not a decision reversal. Surfaced for operator review."
tags: [mcp, cli, tool-integration, carrier-probe, staleness, evidence-log, evolution-agent]
---

# Ground-truth probe 2026-12-27 — MCP vs CLI decision vs live carriers

Read-only carrier probe supporting the layered staleness banner on
[[mcp-vs-cli-for-tool-integration|Decision — MCP vs CLI for Tool Integration]]
(updated 2026-04-13). One lane action; no wiki content deleted, all April
text retained verbatim.

## Verdict summary

## Summary

Read-only carrier probe for the 2026-12-27 staleness refresh of Decision — MCP vs CLI for Tool Integration. Verdict: the CLI+Skills default is LIVE and strengthened (CLAUDE.md routes every routine op CLI-first; routing.md labels the 28-tool MCP catalog "deferred"); the MCP server code is live but `research-wiki` was never registered on ai-workstation (no `.mcp.json`; the generator targets a forbidden `.venv`); the planned NotebookLM/Obsidian MCP wrappers never landed; and the page's `.venv` environment premise is WSL-era drift against this host's system-python3 rule. All April decision text retained verbatim.

| Decision claim | Carrier status 2026-12-27 |
|---|---|
| CLI+Skills default for operational tooling | **LIVE, strengthened** — CLAUDE.md routes every routine op CLI-first; the whole 28-tool MCP catalog is labeled "deferred" in routing.md |
| MCP server exists as parallel interface, promotable | **LIVE in code, deferred in deployment** — `tools/mcp_server.py` (28 tools) runs on demand but `research-wiki` was never registered on this host |
| MCP for external services (NotebookLM, Obsidian planned) | **NEVER LANDED** — no MCP wrappers exist; `tools/integrations.py` wraps the CLIs directly; `wiki_mirror_to_notebooklm` unexercised |
| Environment premise (`.venv` canonical) | **DRIFTED** — no `.venv` on ai-workstation; system python3 is the operator-mandated runtime and runs the pipeline cleanly |
| Reversibility ("parallel interfaces, easy to switch") | **LIVE** — both surfaces still import the same `tools.*` modules; switching remains a call-site change |

## Detail

1. **The default won.** Every route in CLAUDE.md's dispatch table names the
   CLI first (or pairs it CLI-or-MCP), and `.claude/rules/routing.md`
   demotes the entire MCP catalog to deferred/ToolSearch-loaded. The April
   decision's predicted outcome — CLI as the operational interface in a
   dedicated wiki conversation — is exactly what the carriers encode. The
   decision's "13 tools" MCP count is superseded twice over: routing.md
   corrected "30" → 28 on 2026-04-27 (phantom `wiki_pages`/`wiki_root`
   removed), and the live decorator count is 28.

2. **MCP-on-this-host never happened.** `.mcp.json` is absent; the
   per-machine generator (`tools/setup.py --init`) points `command` at
   `.venv/bin/python`, and this host deliberately has no venv (system
   python3 rule). `claude mcp list` confirms no `research-wiki` entry. The
   decision's "planned" NotebookLM/Obsidian MCP integrations were never
   built; the integrations that do exist
   (`tools/integrations.py`) are CLI wrappers — which is itself an implicit
   vote for the decision's CLI default.

3. **One live counterexample, noted not adjudicated.** Context7 exists as
   both MCP and skill; the decision says prefer the skill form, yet this
   host runs the Context7 MCP user-level (connected, 2026-12-27). The
   decision anticipated exactly this case ("unless cross-conversation
   discoverability is required") — the operator chose discoverability.
   Maturity/promotion questions belong to human review, not this lane.

4. **Revisit trigger still ahead.** The decision says revisit when 1M
   context becomes standard. No carrier tracks that trigger; it remains an
   open clause, not a stale claim.