---
title: "Synthesis — Hermes Agent — Self-Improving AI Agent with Learning Loop"
aliases:
  - "Synthesis — Hermes Agent — Self-Improving AI Agent with Learning Loop"
type: source-synthesis
domain: ai-agents
layer: 1
status: synthesized
confidence: high
maturity: growing
created: 2026-05-15
updated: 2026-05-15
sources:
  - id: nousresearch-hermes-agent
    type: documentation
    url: https://github.com/nousresearch/hermes-agent
    file: raw/articles/nousresearchhermes-agent.md
    title: "nousresearch/hermes-agent — Self-improving AI agent with built-in learning loop"
    ingested: 2026-05-15
tags: [hermes-agent, nous-research, self-improving-agent, learning-loop, skills-system, memory, mcp, cron-scheduling, multi-platform, openclaw-migration]
---

# Synthesis — Hermes Agent — Self-Improving AI Agent with Learning Loop

## Summary

Hermes Agent is a self-improving AI agent built by Nous Research with a built-in learning loop — it creates skills from experience, improves them during use, nudges itself to persist knowledge, searches its own past conversations, and builds a deepening model of who you are across sessions. It runs anywhere (VPS, GPU cluster, serverless) and lives where you do (Telegram, Discord, Slack, WhatsApp, Signal, CLI). Hermes supports any LLM provider (Nous Portal, OpenRouter 200+ models, NovitaAI, NVIDIA NIM, Xiaomi MiMo, z.ai/GLM, Kimi/Moonshot, MiniMax, Hugging Face, OpenAI, custom endpoints) with zero lock-in. It features a real terminal TUI, scheduled automation via cron, delegates/parallelizes work via subagents, provides a closed learning loop with agent-curated memory, and offers full OpenClaw migration support. Hermes validates and extends the agentic architecture patterns seen in Claude Code and Cline while adding unique features like autonomous skill creation and user-profile dialectic modeling.

## Source Reference

> [!info] Source card
>
> | Source | Type | Content |
> |--------|------|---------|
> | [nousresearch/hermes-agent GitHub repo](https://github.com/NousResearch/hermes-agent) | Monorepo | README, full docs site (hermes-agent.nousresearch.com/docs), AGENTS.md, SKILL.md exemplars, CLI reference, architecture docs |
> | Fetch depth | Deep (via pipeline ingest) | 9,372+ lines of raw content including README, AGENTS.md, full architecture docs, tool registry system, plugin system |

## Key Insights

### 1. Closed Learning Loop — Agent-Scale Memory and Self-Improvement

Hermes implements a closed learning loop that operates at agent-scale:

| Component | Description | Distinction |
|-----------|-------------|-------------|
| **Agent-curated memory** | Periodic nudges, FTS5 session search with LLM summarization for cross-session recall |不同于 naive vector DB retrieval |
| **Autonomous skill creation** | Creates skills from complex tasks; skills self-improve during use | Agents write their own tooling patterns |
| **Dialectic user modeling** | Compatible with [Honcho](https://github.com/plastic-labs/honcho) dialectic user modeling | Cross-session user profile evolution |
| **Open standard compatibility** | Compatible with [agentskills.io](https://agentskills.io) open standard | Ecosystem interoperability |

This is a concrete reference implementation of [[skillself-improvement-pattern|Skill Self-Improvement Pattern]] and [[agent-curated-memory|Agent-Curated Memory]] patterns that this wiki documents. Hermes validates that agent-scale memory requires both persistence (SQLite FTS5) and active curation (periodic nudges), not just storage.

### 2. Multi-Platform Gateway — Single Interface, Many Conversations

Hermes gateway runs once and bridges to 20+ platforms: Telegram, Discord, Slack, WhatsApp, Signal, Home Assistant, Email, SMS, DingTalk, Wecom, Weixin, Feishu, QQ Bot, BlueBubbles, Yuanbao, Webhook, API Server.

**Key architectural insight**: The gateway is not "a bot per platform" but a single gateway process with platform adapters (see `gateway/platforms/`). Each adapter implements the same session contract, allowing conversational continuity across platforms.

This validates the [[messaging-gateway-unified-interface|Messaging Gateway — Unified Interface]] design pattern — a single backend with multiple frontend adapters is more maintainable than 20+ independent bot implementations.

### 3. Toolset System — 40+ Tools, Modular Exposure

Hermes ships 40+ tools via a modular toolset system:

- **Auto-discovery**: Any `tools/*.py` file with `registry.register()` is automatically discovered
- **Toolsets**: Tools are only exposed if named in a toolset (`_HERMES_CORE_TOOLS` is the default bundle)
- **Environment-aware**: Tools use `get_hermes_home()` and `display_hermes_home()` for profile-aware paths

The pattern:
```python
registry.register(
    name="example_tool",
    toolset="example",
    schema={...},
    handler=lambda args, **kw: ...,
    check_fn=check_requirements,
    requires_env=["EXAMPLE_API_KEY"],
)
```

This validates and extends the [[tool-orchestration-pattern|Tool Orchestration Pattern]]: auto-discovery reduces maintenance burden while explicit toolset wiring ensures tools are only exposed when appropriate.

### 4. Profile-Aware Architecture — One Install, Many personas

Hermes supports multiple profiles via `HERMES_HOME` / `~/.hermes/{profile}/`:

| Component | Profile-aware function |
|-----------|------------------------|
| Config | `hermes_cli/config.py` — profile-specific YAML |
| Logs | `~/.hermes/{profile}/logs/agent.log`, `errors.log`, `gateway.log` |
| State | SQLite DB per profile |
| Audio/TTS | Per-profile assets |

The `get_hermes_home()` and `display_hermes_home()` functions abstract the profile path. This is a reference implementation of [[profile-isolation-pattern|Profile Isolation Pattern]] — allowing one installation to serve multiple personas or use cases.

### 5. OpenClaw Migration — Drop-in Replacement Path

Hermes provides seamless migration from OpenClaw:

```bash
hermes claw migrate              # Interactive migration (full preset)
hermes claw migrate --dry-run    # Preview what would be migrated
hermes claw migrate --preset user-data   # Migrate without secrets
```

What gets imported: SOUL.md, MEMORY.md/USER.md, user-created skills, command allowlist, messaging settings, API keys (allowlisted), TTS assets, workspace instructions (AGENTS.md).

This validates the [[openclaw-migration-support|OpenClaw Migration Support]] requirement — agents must not trap users in proprietary ecosystems. Hermes provides both import and export paths.

### 6. Plugin System — Extensibility Without Forking

Hermes plugin system (`plugins/`) supports:

- **memory/** — memory providers (honcho, mem0, supermemory, …)
- **context_engine/** — context-engine plugins
- **model-providers/** — inference backends (openrouter, anthropic, gmi, …)
- **kanban/** — multi-agent board dispatcher + worker
- **hermes-achievements/** — gamified achievement tracking
- **observability/** — metrics/traces/logs
- **image_gen/** — image-generation providers
- **disk-cleanup**, **example-dashboard**, **google_meet**, **spotify**, **strike-freedom-cockpit**, ...

The plugin loader (`hermes_cli/plugins_loader.py`) dynamically discovers and registers plugins at runtime. This is a reference implementation of [[plugin-system-pattern|Plugin System Pattern]] — allowing community extensions without forking the core repo.

### 7. Skin/Theme System — Pure Data, No Code Changes

The skin engine (`hermes_cli/skin_engine.py`) provides data-driven CLI visual customization:

- Skins are pure YAML (`~/.hermes/skins/*.yaml`)
- Built-in skins: `default` (gold/kawaii), `ares` (crimson), `mono` (grayscale), `slate` (blue)
- Customizes: banner colors, spinner faces/verbs, branding, tool prefixes, emojis

This validates the [[skin-engine-pattern|Skin Engine Pattern]] — UI customization should be declarative (YAML), not procedural (Python code changes).

### 8. Scheduled Automation — Cron + Platform Delivery

Hermes includes a built-in cron scheduler:

```bash
# Example: daily report, weekly audit
hermes cron add "0 9 * * *" "Send me a daily report"
hermes cron add "0 0 * * 0" "Audit my tasks and archive old ones"
```

Jobs support platform delivery — e.g., "send weekly summary to Discord channel". This validates and extends the [[scheduled-automation-pattern|Scheduled Automation Pattern]] — agents should be able to run unattended tasks with delivery to user-specified platforms.

### 9. CLI vs Gateway UX — Same Commands, Different Entry Points

Hermes supports both `hermes` (CLI) and `hermes gateway` (messaging). The command surface is unified:

| Action | CLI | Messaging |
|--------|-----|-----------|
| Start fresh | `/new` or `/reset` | `/new` or `/reset` |
| Change model | `/model [provider:model]` | `/model [provider:model]` |
| Interrupt | `Ctrl+C` | `/stop` |

This validates the [[unified-command-surface|Unified Command Surface Pattern]] — regardless of entry point (CLI terminal vs messaging platform), the agent's operational interface remains consistent.

### 10. Multi-Provider Routing — No Lock-in, Optimal Cost

Hermes supports switching providers with one command: `hermes model`. It supports:

- **Nous Portal** (native)
- **OpenRouter** (200+ models)
- **NovitaAI** (Model API, Agent Sandbox, GPU Cloud)
- **NVIDIA NIM** (Nemotron)
- **Xiaomi MiMo**
- **z.ai/GLM**, **Kimi/Moonshot**, **MiniMax**
- **Hugging Face**
- **OpenAI**
- **Custom endpoints**

This is a reference implementation of [[model-local-ai|Model — Local AI]] and [[model-routing|Model Routing]] — the agent should route to the optimal model for each task, not be tied to one provider.

## Cross-Reference Integration

### Convergent Evidence (strengthens existing pages)

| Existing Page | How Hermes Reinforces It |
|---------------|--------------------------|
| [[three-layer-agent-context-architecture\|Three-Layer Agent Context Architecture]] | Hermes uses AGENTS.md + CLAUDE.md pattern; validates the architecture across ecosystem |
| [[tool-orchestration-pattern\|Tool Orchestration Pattern]] | Auto-discovery via `registry.register()` + toolset wiring = robust pattern |
| [[messaging-gateway-unified-interface\|Messaging Gateway — Unified Interface]] | 20+ platform adapters with single session contract = clean architecture |
| [[profile-isolation-pattern\|Profile Isolation Pattern]] | `get_hermes_home()` profile abstraction = production-ready implementation |
| [[plugin-system-pattern\|Plugin System Pattern]] | `plugins/` loader = clean extensibility without forking |
| [[skillself-improvement-pattern\|Skill Self-Improvement Pattern]] | Autonomous skill creation + self-improvement = closed learning loop |
| [[scheduled-automation-pattern\|Scheduled Automation Pattern]] | Cron scheduler with platform delivery = production-ready scheduling |
| [[model-local-ai\|Model — Local AI ($0 Target)]] | 200+ model routing + custom endpoints = multi-provider portfolio |
| [[openclaw-migration-support\|OpenClaw Migration Support]] | `hermes claw migrate` = drop-in replacement validation |

### Tensions / Divergences

| Hermes Design Choice | Our Current Approach | Reconciliation |
|---------------------|---------------------|----------------|
| Profile-aware via `get_hermes_home()` | OpenClaw uses `~/.openclaw/` directly | Hermes abstraction layer is more maintainable; consider adopting |
| CLI commands in `cli.py` (~11k LOC) | OpenClaw mixes CLI and agent logic | Hermes separation of CLI (`cli.py`) and agent (`run_agent.py`) is cleaner |
| Toolset wiring required for exposure | Auto-discovery only (no explicit wire list) | Toolset wiring adds safety; Hermes trades convenience for explicitness |

## Deep Analysis

### The Learning Loop Is Not Optional — It's the Product

Hermes' tagline is "The self-improving AI agent built by Nous Research." The learning loop isn't a feature flag — it's core to the product identity:

- **Agent-curated memory** with FTS5 + LLM summarization
- **Autonomous skill creation** after complex tasks
- **Skill self-improvement** during use
- **Dialectic user modeling** (Honcho dialectic)

This validates that [[agent-curated-memory|Agent-Curated Memory]] is not a nice-to-have but a requirement for agents that improve over time. Hermes proves that closed-loop learning (agent writes memory, agent reads memory, agent uses memory to improve) is both feasible and valuable in production.

### Multi-Platform Gateway Is Non-Negotiable

The gateway supports 20+ platforms from day one. This isn't "we support Discord and Slack too" — it's "one gateway process with 20+ adapters."

This validates the [[messaging-gateway-unified-interface|Messaging Gateway — Unified Interface]] pattern as a **requirement**, not an option. Any new agent should either:
1. Implement the unified gateway pattern (single backend, multiple adapters)
2. Or accept fragmentation (20+ independent implementations)

Hermes proves that the unified gateway is the only maintainable path at scale.

### Tool Discovery and Wiring Trade-Offs

Hermes uses auto-discovery + explicit toolset wiring:

1. **Auto-discovery**: `tools/*.py` with `registry.register()` → imported automatically
2. **Wiring**: Tool only exposed if named in a toolset (e.g., `_HERMES_CORE_TOOLS`)

This trade-off is deliberate:
- **Auto-discovery**: No manual import list to maintain (reduces maintenance burden)
- **Wiring**: Explicit toolset = tools only exposed when appropriate (safety)

OpenClaw's approach (auto-discovery only) is more convenient but less safe. Hermes shows that explicit wiring is worth the extra step for production systems.

### Profile Isolation as First-Class

Hermes doesn't treat profiles as an afterthought. The `get_hermes_home()` and `display_hermes_home()` functions abstract the profile path everywhere:

- Config: profile-specific YAML
- Logs: `~/.hermes/{profile}/logs/`
- State: SQLite DB per profile
- Audio/TTS: per-profile assets

This validates [[profile-isolation-pattern|Profile Isolation Pattern]] as a **requirement**, not an option. Any agent that doesn't support profiles will force users into multiple installations or complex environment variable management.

## Relationships

- RELATES TO: [[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]]
- RELATES TO: [[tool-orchestration-pattern|Tool Orchestration Pattern]]
- RELATES TO: [[messaging-gateway-unified-interface|Messaging Gateway — Unified Interface]]
- RELATES TO: [[profile-isolation-pattern|Profile Isolation Pattern]]
- RELATES TO: [[plugin-system-pattern|Plugin System Pattern]]
- RELATES TO: [[skillself-improvement-pattern|Skill Self-Improvement Pattern]]
- RELATES TO: [[agent-curated-memory|Agent-Curated Memory]]
- RELATES TO: [[scheduled-automation-pattern|Scheduled Automation Pattern]]
- RELATES TO: [[model-local-ai|Model — Local AI ($0 Target)]]
- RELATES TO: [[openclaw-migration-support|OpenClaw Migration Support]]
- RELATES TO: [[unified-command-surface|Unified Command Surface Pattern]]
- RELATES TO: [[skin-engine-pattern|Skin Engine Pattern]]

## Backlinks

[[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]]
[[Tool Orchestration Pattern]]
[[Messaging Gateway — Unified Interface]]
[[Profile Isolation Pattern]]
[[Plugin System Pattern]]
[[Skill Self-Improvement Pattern]]
[[Agent-Curated Memory]]
[[Scheduled Automation Pattern]]
[[model-local-ai|Model — Local AI ($0 Target)]]
[[OpenClaw Migration Support]]
[[Unified Command Surface Pattern]]
[[Skin Engine Pattern]]
