---
title: Decision — MCP vs CLI for Tool Integration
aliases:
  - "Decision — MCP vs CLI for Tool Integration"
  - "Decision: MCP vs CLI for Tool Integration"
type: decision
domain: tools-and-platforms
layer: 6
status: synthesized
confidence: high
maturity: growing
derived_from:
  - "Synthesis: Claude Code Harness Engineering"
  - "Synthesis: Claude Code Accuracy Tips"
  - "MCP Integration Architecture"
  - "Claude Code"
reversibility: easy
created: 2026-04-08
updated: 2026-12-27
last_reviewed: 2026-12-27
sources:
  - id: probe-mcp-vs-cli-2026-12-27
    type: wiki
    file: wiki/log/2026-12-27-mcp-vs-cli-carrier-probe.md
    title: "Ground-truth probe 2026-12-27 — CLI default LIVE and strengthened (routing.md: 28-tool MCP catalog 'deferred'); research-wiki MCP never registered on ai-workstation; planned NotebookLM/Obsidian MCP wrappers never landed; .venv premise drifted (system python3)"
    ingested: 2026-12-27
  - id: src-harness-engineering-article
    type: article
    url: https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0
    title: Building Claude Code with Harness Engineering
tags: [mcp, cli, skills, tool-integration, token-efficiency, claude-code, integration-pattern, context-management]
---

# Decision — MCP vs CLI for Tool Integration

> [!warning] Staleness review banner — 2026-12-27 (evolution-agent, layered not destructive)
> Core decision holds and was in fact strengthened by the carriers; probe
> evidence: [[2026-12-27-mcp-vs-cli-carrier-probe|carrier probe 2026-12-27]].
> 1. **CLI+Skills default — LIVE.** CLAUDE.md's routing table names the CLI
>    for every routine op (status/gaps/search/checkin/distill/gateway), and
>    `.claude/rules/routing.md` labels the entire MCP catalog "28 tools,
>    deferred — load via ToolSearch when needed". The April "13 tools" figure
>    in this page is superseded by routing.md's 2026-04-27 verification gate
>    (28 real tools; 2 phantoms removed).
> 2. **MCP server — code LIVE, deployment deferred.** `tools/mcp_server.py`
>    (FastMCP, 28 tools) still exists and imports the same `tools.*` modules
>    (reversibility clause intact), but `research-wiki` was never registered
>    on ai-workstation: no `.mcp.json`, and the per-machine generator points
>    at a `.venv` this host forbids (system `python3` is the standing rule —
>    the page's Hard-Rule-5 venv premise is WSL-era drift, operator-review
>    item, not a lane reversal).
> 3. **Planned MCP integrations — never landed.** NotebookLM/Obsidian MCP
>    wrappers described below as "planned" were never built; the live
>    `tools/integrations.py` wraps their CLIs directly — an implicit vote for
>    this decision's CLI default. One anticipated counterexample is live:
>    Context7 runs as user-level MCP on this host (operator chose
>    cross-conversation discoverability over the skill form).
> All April text below retained verbatim (adding ≠ discarding).

## Summary

When integrating tools into LLM-powered workflows, CLI+Skills is the default preferred approach for operational tasks because it loads tool instructions contextually rather than exhausting the context window at startup. MCP servers are preferred for external service integration and tool discovery scenarios where persistent availability across any conversation is needed. The two approaches are complementary and the choice depends on the integration scenario, not a global winner.

## Decision

> [!success] Default to CLI+Skills for operational tooling. MCP for external services and discovery.
>
> | Scenario | Integration Pattern |
> |----------|-------------------|
> | Wiki pipeline operations (ingest, validate, lint, export, gaps) | CLI tools via Bash + skills on demand |
> | External services without native CLI (databases, APIs, SaaS) | MCP servers |
> | Tools needing cross-conversation discoverability | MCP servers |
> | Research workflows with defined sequences | CLI + skills (`pipeline run`) |

## Alternatives

### Alternative 1: MCP-First (All tools as MCP servers)

Expose every tool as an MCP server. Single integration pattern, consistent JSON-RPC interface, tools always available without explicit loading. **Rejected as the default** because MCP loads all tool schemas into the context window at conversation startup regardless of whether the tools are used. A wiki MCP with 13 tools adds schema overhead to every message in every conversation, even those unrelated to wiki operations. The Playwright CLI vs MCP comparison in the accuracy tips source confirms: CLI was cheaper and more accurate. Google Trends data cited in the same source shows CLI overtaking MCP in adoption.

### Alternative 2: Skills-Only (No MCP, no CLI direct invocation)

Teach Claude via SKILL.md files only, with all tool operations embedded as natural language instructions. No subprocess invocations, no MCP servers. **Rejected** because this ties executable capability to Claude's interpretation of instructions at runtime. Harness engineering explicitly distinguishes between prompt-based guidance and runtime enforcement — hooks and CLI tools operate at execution time independent of whether Claude follows instructions correctly. Pure skills cannot block dangerous operations (sudo, force-push, .env writes); only executable hooks can.

### Alternative 3: CLI+Skills for Everything (No MCP at all)

Never deploy MCP servers, always use CLI tools and skills. **Rejected** because MCP has genuine advantages for external service integration: it provides a stable API contract, handles authentication and session management, and makes tools discoverable across any Claude Code conversation without per-session setup. For the planned NotebookLM and Obsidian integrations, MCP is the appropriate pattern since these are not filesystem-accessible services.

## Rationale

Multiple independent sources converge on CLI+Skills as more token-efficient than MCP for operational tooling. The core mechanism is timing of context loading:

**Context loading dynamics**: MCP servers register all their tool schemas at conversation startup. With 13 wiki tools, each exposing a JSON schema with descriptions, parameters, and examples, this represents hundreds of tokens added to every single message. Skills load only when invoked — a user session that never touches wiki operations incurs zero overhead. This is the mechanism behind the accuracy difference: more available context space means less context pressure, fewer hallucinations, and lower cost per task.

**Playwright CLI vs. MCP side-by-side demonstration (src-playwright-cli-vs-mcp):** A dedicated comparison video provides the clearest mechanical proof. Playwright MCP dumps the complete accessibility tree of the current page into Claude's context window after every single navigation step or browser action — every click, every form submit, every page load triggers a full accessibility tree injection. Playwright CLI saves page state to a YAML file on disk; Claude reads the file only when it needs to locate a specific element, and skips the read entirely when it already knows what to do. In a 10-step QA test, MCP injects 10 full accessibility trees (each containing hundreds of tokens of element data). CLI loads 2-3 targeted YAML snapshots on demand. This is the mechanistic basis for the 12x cost differential referenced in the accuracy tips source. Importantly, Microsoft (Playwright's creator) now officially recommends CLI over MCP for AI agent use, and the CLI has 3x more features than the MCP version — eliminating any residual capability argument for MCP on this tool.

**When MCP still wins: unknown pages and aggregated operations**: The Playwright comparison reveals a specific use case where MCP retains an advantage — when Claude needs to test or explore a page it has never seen before, MCP's forced full-page visibility ensures nothing is missed (unexpected errors, dynamic state changes, edge cases). The CLI's lazy-loading means Claude may miss errors that appear in the full page if it does not know to look for them. This informs a refined heuristic: use CLI for structured, known-workflow automation (regression tests, form filling, known-flow verification), and use MCP for exploratory testing or pages with high uncertainty. More broadly, MCP is appropriate for aggregated or grouped operations where full visibility at every step has genuine value — not mindlessly added to every agent config by default.

**Quantified degradation curve** (from src-claude-code-accuracy-tips): Accuracy is observed by one practitioner to degrade at higher utilization (they reported rough markers at 40%, 60%, 80% — but degradation is probabilistic, not deterministic, and well-managed sessions can work effectively at high utilization). MCP schema overhead shifts the starting point upward before any real work begins. CLI starts at zero.

**Harness engineering principle**: The harness engineering synthesis explicitly states "CLI over MCP is emerging consensus — multiple sources now converge on CLI+Skills being more token-efficient and accurate than MCP for tool integration." This aligns with the emerging community consensus from practitioners building at scale (the accuracy tips source is from a former Amazon/Microsoft senior engineer building an entire startup with Claude Code).

**MCP's genuine value proposition**: MCP shines when tools need to be available across any conversation without user scaffolding, or when integrating services that do not expose a CLI. The wiki's planned NotebookLM MCP server is the right use of the pattern — notebooklm-py does offer a CLI, but an MCP wrapper gives any conversation access to query notebooks without per-session skill loading. Similarly, the planned Obsidian MCP exposes vault management to agents that have no filesystem path to the Windows-side vault. The principle: MCP should be used deliberately for aggregated access or services requiring persistent availability, not added reflexively to every agent config.

**Practical split for this system**: The wiki pipeline tools already exist as CLI Python modules (`python3 -m tools.pipeline`, `python3 -m tools.validate`, etc.). The MCP server wrapping them (already prototyped) is appropriate for discoverability and cross-conversation access, but for routine operation within a dedicated wiki conversation, invoking CLI directly via Bash is lower-overhead and produces higher accuracy per the measured degradation curve.

## Reversibility

**Easy to reverse.** The CLI tools and MCP server are parallel interfaces to the same underlying Python modules — switching between them requires updating how tools are invoked, not rewriting tool logic. If MCP-first proves better in practice (e.g., as context windows grow to 1M+, schema overhead becomes negligible), the migration path is: update CLAUDE.md to reference MCP tools instead of Bash commands, and remove skill loading steps from the ingestion workflow. No data migration, no schema changes, no infrastructure teardown. The wiki's own MCP server (`.mcp.json`, `tools/mcp_server.py`) already exists and can be promoted to primary at any time.

The one nuance: if CLI skills accumulate significant institutional knowledge that diverges from MCP tool descriptions, keeping them in sync becomes overhead. Document both surfaces together to avoid drift.

## Dependencies

**Downstream effects of this decision:**

- **CLAUDE.md conventions**: Instructions for operating the wiki direct Claude to use `python3 -m tools.pipeline` commands rather than MCP tool calls for routine operations. If reversed, CLAUDE.md must be updated.
- **Wiki MCP server scope**: The existing MCP server (`tools/mcp_server.py`, 13 tools) is positioned as a convenience layer for cross-conversation access, not the primary operational interface. Its schema design should remain thin (no bloated parameter descriptions) to minimize context overhead if ever used as primary.
- **Skill design**: Skills like the wiki-agent skill should continue to reference CLI commands as the operational primitives. Skills that wrap MCP tool calls are valid only for external service integrations (NotebookLM, Obsidian).
- **Agent team patterns**: When subagents execute wiki operations in parallel, CLI invocation is preferable to MCP because each subagent gets a fresh context window. Routing subagent work through MCP adds schema overhead to each fresh context unnecessarily.
- **Context7 integration**: Context7 is available as both MCP server and CLI+Skills. Per this decision, prefer the skill form unless cross-conversation discoverability is required.
- **Future 1M context window**: As context windows expand, the token overhead argument weakens. This decision should be revisited when 1M context becomes standard — at that point, MCP-first may become the correct default due to consistency and discoverability advantages.

> [!info] SDLC Profile Context
> This decision was calibrated for a single-operator workflow where context window efficiency is the primary concern. At different profile levels:
> - **Simplified chain:** CLI-only is sufficient — no MCP server needed when one person runs commands in a single project. Skills are optional overhead.
> - **Full chain:** MCP becomes more attractive at fleet scale — agents across many projects benefit from always-available tool discovery without per-session skill loading. The context window overhead argument weakens as 1M+ context becomes standard.
> See [[sdlc-customization-framework|SDLC Customization Framework]] for profile details.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What MCP architecture does this reference?** | [[mcp-integration-architecture|MCP Integration Architecture]] |
> | **What model does this inform?** | [[model-mcp-cli-integration|Model — MCP and CLI Integration]] |
> | **What context management drives the trade-off?** | [[claude-code-context-management|Claude Code Context Management]] |
> | **What harness engineering source underpins this?** | [[src-harness-engineering|Synthesis — Claude Code Harness Engineering]] |
> | **Where does this fit?** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- EVIDENCED BY: [[2026-12-27-mcp-vs-cli-carrier-probe|Ground-truth probe 2026-12-27 — MCP vs CLI decision vs live carriers]]
- DERIVED FROM: [[src-harness-engineering|Synthesis — Claude Code Harness Engineering]]
- DERIVED FROM: [[src-claude-code-accuracy-tips|Synthesis — Claude Code Accuracy Tips]]
- DERIVED FROM: [[src-playwright-cli-vs-mcp|Synthesis — Playwright CLI vs MCP — Automate QA with Less Tokens]]
- DERIVED FROM: [[mcp-integration-architecture|MCP Integration Architecture]]
- DERIVED FROM: [[claude-code|Claude Code]]
- RELATES TO: [[claude-code-skills|Claude Code Skills]]
- RELATES TO: [[claude-code-context-management|Claude Code Context Management]]
- RELATES TO: [[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
- FEEDS INTO: [[research-pipeline-orchestration|Research Pipeline Orchestration]]

## Backlinks

[[Ground-truth probe 2026-12-27 — MCP vs CLI decision vs live carriers]]
[[src-harness-engineering|Synthesis — Claude Code Harness Engineering]]
[[src-claude-code-accuracy-tips|Synthesis — Claude Code Accuracy Tips]]
[[src-playwright-cli-vs-mcp|Synthesis — Playwright CLI vs MCP — Automate QA with Less Tokens]]
[[mcp-integration-architecture|MCP Integration Architecture]]
[[claude-code|Claude Code]]
[[claude-code-skills|Claude Code Skills]]
[[claude-code-context-management|Claude Code Context Management]]
[[wiki-ingestion-pipeline|Wiki Ingestion Pipeline]]
[[research-pipeline-orchestration|Research Pipeline Orchestration]]
[[adopt-multica-as-orchestrator-layer-post-anthropic-stack-2026-04|Decision: Adopt Multica as Orchestrator Layer in the Post-Anthropic Stack (2026-04-28)]]
[[model-knowledge-evolution-standards|Evolution Standards — What Good Knowledge Promotion Looks Like]]
[[kimi-k2-6-access-paths-openrouter-ollama-cloud-local|Kimi K2.6 Access Paths — OpenRouter vs Ollama Cloud vs Local KTransformers]]
[[mcp-vs-cli-decision-vs-lesson|MCP vs CLI — Decision Artifact vs Lesson Artifact]]
[[model-claude-code|Model — Claude Code]]
[[model-mcp-cli-integration|Model — MCP and CLI Integration]]
[[src-firecrawl-web-scraper-for-ai-agents|Synthesis — Firecrawl: Web Scraper API for AI Agents (Search · Scrape · Agent · Change-Tracking)]]
[[src-rlm-recursive-language-models-mit-oasys|Synthesis — RLM (Recursive Language Models): Task-Agnostic Inference for Near-Infinite Contexts via REPL + Recursion (MIT OASYS, Dec 2025)]]
[[model-wiki-design-standards|Wiki Design Standards — What Good Styling Looks Like]]
