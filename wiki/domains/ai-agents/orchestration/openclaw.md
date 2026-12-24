---
title: OpenClaw
aliases:
  - "OpenClaw"
type: concept
layer: 2
maturity: growing
domain: ai-agents
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-24
sources:
  - id: src-openclaw-docs
    type: documentation
    url: https://github.com/openclaw/openclaw
    title: OpenClaw — Agent Framework Documentation (canonical repo; corrected 2026-12-24 — frontmatter previously pointed at anthropics/claude-code)
    ingested: 2026-04-08
  - id: gh-api-openclaw-2026-12-24
    type: documentation
    url: https://api.github.com/repos/openclaw/openclaw
    title: "GitHub API snapshot 2026-12-24 — 396,734 stars, 83,281 forks, MIT, created 2025-11-24, homepage openclaw.ai"
    ingested: 2026-12-24
  - id: src-openfleet-local
    type: documentation
    project: openfleet
    path: CLAUDE.md
    title: OpenFleet — OpenClaw Usage
    ingested: 2026-04-08
tags: [openclaw, agent-framework, gateway, brain, memory, skills, heartbeat, mission-control, multi-agent, messaging]
---

# OpenClaw

> [!info] Ground-truth refresh — 2026-12-24 (evolution-agent)
> Re-verified against the live canonical repo `openclaw/openclaw` (GitHub API,
> fetched 2026-12-24) and the installed runtime on THIS box. Corrections layered
> over the April-2026 text (which is retained verbatim per adding≠discarding):
> **(1) Star count** — the page said "352k+"; the repo now stands at **396,734
> stars / 83,281 forks** (MIT, created 2025-11-24, pushed 2026-12-24, homepage
> openclaw.ai). **(2) Canonical repo URL** — the frontmatter source URL pointed
> at `anthropics/claude-code` (160,324 stars — that is the Claude Code repo, not
> OpenClaw); corrected to `openclaw/openclaw`. **(3) Version** — this host runs
> **OpenClaw 2026.9.1 (ad6fe23)** (installed npm global + live gateway process
> `dist/index.js gateway --port 18789` probed 2026-12-24). **(4) Gateway port** —
> `ws://127.0.0.1:18789` confirmed live (config `gateway.port: 18789`, LISTEN on
> 127.0.0.1:18789). **(5) Mission Control** — the "3.6k stars" dashboard named in
> this page could not be re-verified as an upstream repo; a same-named community
> project (`jontsai/openclaw-command-center`, 251 stars, pushed 2026-12-12,
> homepage clawhub.ai/jontsai/command-center) exists — treat Mission Control
> claims as unverified-until-confirmed rather than canonical. **(6) Hooks** — the
> hook names listed below (before_model_resolve, before_prompt_build,
> before_tool_call, after_tool_call, tool_result_persist, before/after_compaction)
> all still appear in the 2026.9.1 installed dist; the current hook surface is
> larger (adds e.g. before_agent_start, before_agent_run, before_agent_reply,
> before_agent_finalize, before_dispatch, after_provider_response, before_model_fallback).
> **(7) OpenFleet** — absent from this box (filesystem probe 2026-12-24);
> OpenFleet passages in this page describe the historical deployment pattern, not
> local state. OpenClaw itself is the LIVE agent runtime serving this hub's own
> assistant on this host.

> [!warning] Historical-integration note — 2026-12-21
> The integration analysis in the "Answered Open Questions" section below
> cross-references `OpenArms` (the `mcporter` MCP bridge). OpenArms is
> **deprecated** per operator directive 2026-12-21 (verbatim, raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md):
> *"it still talk about openarms but that is deprecated, an old idea no longer
> needed"*. The mcporter-bridge and wiki-integration mechanics described remain
> valid OpenClaw-side facts; the OpenArms references are historical record only
> (adding ≠ discarding). Live ecosystem anchors: sovereign-os + selfdef — see
> [[ecosystem/_index|Ecosystem index]].

## Summary

OpenClaw is an open-source (MIT), local-first AI agent framework (396k+ GitHub stars as of 2026-12-24; the page previously said 352k+ — April-2026 figure, retained in log history) that runs persistent AI assistants on your own devices, connected through 24+ messaging channels. It wraps a core agent loop in a persistent daemon (Gateway at ws://127.0.0.1:18789) with five components: Gateway (WebSocket daemon, auth, channel management), Brain (ReAct reasoning engine, 10-stage agent loop), Memory (plain Markdown on disk — daily notes + curated MEMORY.md), Skills (hierarchical plugin system via SKILL.md), and Heartbeat (periodic autonomous task execution). OpenFleet builds on OpenClaw as its execution substrate, deploying 10 agent instances through a single gateway with Mission Control as the governance dashboard.

## Key Insights

> [!info] Five-component architecture
> Gateway (WS daemon, channel routing, auth) → Brain (ReAct loop, tool execution) → Memory (Markdown files, human-readable) → Skills (SKILL.md plugins, hierarchical loading) → Heartbeat (periodic turns, cost optimization).

- **10-stage agent loop**: (1) Entry & session resolution → (2) Agent command execution → (3) Context & workspace preparation → (4) Prompt assembly with token limits → (5) Serialized execution per session → (6) Model inference → (7) Tool execution & streaming → (8) Reply assembly & suppression → (9) Compaction & retries → (10) Persistence with write locks.

- **Bootstrap context files**: SOUL.md (persona, boundaries, tone — the "character sheet"), AGENTS.md (procedural rules, workflows — the "what to do"), TOOLS.md (tool guidance), BOOTSTRAP.md (first-run init, auto-deleted), IDENTITY.md (naming/characteristics), USER.md (user profile).

- **24+ messaging channels**: WhatsApp (Baileys), Telegram (grammY), Slack (Bolt), Discord (discord.js), Google Chat, Signal, iMessage (BlueBubbles), IRC, MS Teams, Matrix, Feishu, LINE, Mattermost, and more.

- **Plugin hooks system**: before_model_resolve, before_prompt_build, before_tool_call, after_tool_call, tool_result_persist, before_compaction, after_compaction. This enables extension without modifying core.

- **Multi-agent in single gateway**: Each agent gets its own identity, workspace, memory, and channel bindings. Isolated and independently configurable. OpenFleet deploys 10 agents this way.

- **Mission Control**: Centralized governance dashboard (TypeScript/React frontend, Python backend, Docker Compose). Hierarchical work orchestration (orgs → board groups → boards → tasks → tags), agent lifecycle, approval-driven governance, decision trails, gateway management. 3.6k stars, MIT licensed.

- **Heartbeat for autonomous operation**: Default 30-minute interval. Uses HEARTBEAT.md as task checklist. Supports active hours, per-agent config, task blocks. isolatedSession and lightContext modes for cost optimization — silent heartbeats for idle agents save 70% cost.

- **Memory is just files**: Daily notes in `memory/YYYY-MM-DD.md`, curated into `MEMORY.md`. Users can read and edit directly. No hidden state, no vector database — just Markdown.

## Deep Analysis

### How OpenFleet Uses OpenClaw

OpenFleet is not a fork but a deployment pattern. It uses OpenClaw's multi-agent gateway with customizations:

1. **Agent identity**: Each of the 10 agents has SOUL.md defining its role (architect, software-engineer, qa-engineer, etc.) and HEARTBEAT.md with role-specific periodic tasks.

2. **Gateway as execution substrate**: The gateway at ws://18789 manages all 10 agent sessions. The deterministic orchestrator dispatches tasks to agents by sending messages through the gateway.

3. **Mission Control as ops board**: The fleet's task board, approval system, and activity log. Agents report status, fleet-ops reviews work, humans approve through MC.

4. **Skills as agent capabilities**: Each agent has a curated skill set installed via `scripts/setup-agent-tools.sh`. Skills define what tools and knowledge each role has access to.

5. **IRC as real-time bus**: 10 IRC channels (#fleet, #alerts, #reviews, #sprint, #agents, #security, #human, #builds, #memory, #plane) provide observable, persistent event streams.

### OpenClaw vs Other Agent Frameworks

| Aspect | OpenClaw | LangChain Agents | AutoGPT |
|--------|----------|-----------------|---------|
| Persistence | Markdown files, human-readable | Vector DB, opaque | JSON files |
| Multi-agent | Native (single gateway) | Requires LangGraph | Custom orchestration |
| Channels | 24+ messaging platforms | Code-only | Web UI only |
| Cost control | Heartbeat optimization, silent mode | Token tracking | No built-in |
| Governance | Mission Control, approvals | None built-in | None built-in |

## Open Questions

- What is the performance overhead of running 10 agents through a single gateway vs distributed gateways? (Requires: empirical load testing comparing single-gateway vs multi-gateway throughput for 10+ simultaneous agent sessions; the Agent Orchestration Patterns page notes the 10-agent ceiling is documented but does not provide latency or throughput measurements for the gateway serialization bottleneck)

### Answered Open Questions

**Q: Can OpenClaw's plugin hook system be used to integrate the research wiki as a knowledge source for all agents?**

Cross-referencing `OpenArms` and `Four-Project Ecosystem`: yes, and the integration path is documented as already implemented (or implementable without new protocols). OpenClaw's plugin hooks system includes `before_prompt_build` — a hook that fires before context assembly for each agent turn. This is the natural injection point for wiki knowledge: a plugin registered to `before_prompt_build` can query the research wiki's MCP server (via the `wiki_search` or `wiki_read_page` tools) and inject relevant wiki content into the agent's context before the prompt is assembled. The `Four-Project Ecosystem` page documents the wiki's MCP server (15 tools including `wiki_search`, `wiki_read_page`, `wiki_status`) registered in `.mcp.json` and auto-discovered by Claude Code. The `OpenArms` page documents the `mcporter` bridge as the mechanism for connecting MCP servers to gateway-based agent runtimes — the same bridge applies to OpenClaw's gateway. The `OpenFleet` page confirms that `kb_sync.py` already pipes wiki knowledge into the fleet via LightRAG; the plugin hook approach would be a complementary, more granular integration for per-query retrieval rather than bulk graph loading. The practical implementation: a plugin registered to `before_prompt_build` that calls `wiki_search` with the current task's keywords and prepends the top-N results to the prompt context. The `after_tool_call` hook could additionally capture successful tool results and queue them as raw sources for wiki ingestion, closing the knowledge loop from agent execution back to the wiki.

**Q: How does session serialization handle burst dispatch from the orchestrator (multiple tasks in one cycle)?**

Cross-referencing `Agent Orchestration Patterns` and `OpenFleet`: the OpenClaw architecture's 10-stage agent loop includes "step 5: Serialized execution per session" — meaning each session processes one message at a time, with subsequent messages queued. The `Agent Orchestration Patterns` page documents OpenFleet's explicit throttling: "Dispatch ready tasks (max 2/cycle, unblocked inbox tasks)" — the orchestrator caps dispatches at 2 per 30-second cycle precisely to avoid overwhelming the gateway's serialized session model. This is not a workaround for OpenClaw's serialization; it is the designed interaction: the deterministic orchestrator's dispatch throttle is calibrated to OpenClaw's per-session serialization model. The `Agent Orchestration Patterns` page's Sub-Agent Dispatch Model also documents: "Bounded parallelism: dispatch multiple sub-agents for independent tasks, but cap concurrency." When the orchestrator dispatches 2 tasks in one cycle to different agents (different sessions), they execute in parallel across sessions (each session serializes its own queue). If 2 tasks go to the same agent session, they are queued within that session and processed sequentially. The burst dispatch behavior is therefore: up to 2 concurrent tasks across different agent sessions per cycle, each serialized within its own session. The 30-second cycle duration provides natural spacing — by the time the next cycle fires, most short tasks have completed, keeping the per-session queue depth at 1 in typical operation.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle applies?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **What is my identity?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **System map** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- USED BY: [[openfleet|OpenFleet]]
- ENABLES: [[claude-code-skills|Claude Code Skills]]
- RELATES TO: [[aicp|AICP]]
- RELATES TO: [[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
- RELATES TO: [[notebooklm-skills|NotebookLM Skills]]
- ENABLES: [[llm-knowledge-linting|LLM Knowledge Linting]]

## Backlinks

[[openfleet|OpenFleet]]
[[claude-code-skills|Claude Code Skills]]
[[aicp|AICP]]
[[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
[[notebooklm-skills|NotebookLM Skills]]
[[llm-knowledge-linting|LLM Knowledge Linting]]
[[ai-driven-content-pipeline|AI-Driven Content Pipeline]]
[[claude-code|Claude Code]]
[[gateway-centric-routing|Gateway-Centric Routing]]
[[local-llm-quantization|Local LLM Quantization]]
[[openclaw-command-center|OpenClaw Command Center]]
[[plane|Plane]]
[[src-claude-code-accuracy-tips|Synthesis — Claude Code Accuracy Tips]]
[[src-harness-engineering|Synthesis — Claude Code Harness Engineering]]
[[src-context-mode|Synthesis — Context Mode — MCP Sandbox for Context Saving]]
[[src-gemma4-searxng-openclaw|Synthesis — Gemma 4 + SearXNG for Free Private OpenClaw]]
