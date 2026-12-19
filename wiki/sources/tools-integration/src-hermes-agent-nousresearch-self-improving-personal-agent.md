---
title: "Synthesis — Nous Research Hermes Agent: The Self-Improving Open-Source Personal Agent (MIT, Learning Loop + Curator + Honcho, 17 Messaging Platforms, Seven Terminal Backends, OS-Level-Only Trust Boundary)"
aliases:
  - "Synthesis — Hermes Agent"
  - "Hermes Agent"
  - "NousResearch/hermes-agent"
  - "Hermes Agent Synthesis"
type: source-synthesis
domain: tools-integration
layer: 1
maturity: seed
status: synthesized
confidence: high
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: nousresearch-hermes-agent
    type: documentation
    url: https://github.com/nousresearch/hermes-agent
    file: raw/articles/nousresearchhermes-agent.md
    title: "nousresearch/hermes-agent — README + 30 deep-fetched files (AGENTS.md, CONTRIBUTING.md, SECURITY.md, 10 release notes v0.2.0–v0.13.0, hermes-already-has-routines.md, apple skills, evaluator configs)"
    ingested: 2026-05-15
    description: "Authoritative open-source repository capture. MIT-licensed Python agent by Nous Research; ~17k tests across ~900 files as of May 2026."
tags: [source-synthesis, hermes-agent, nous-research, personal-agent, self-improving-agent, learning-loop, curator, skill-creation, honcho, dialectic-user-modeling, agentskills-io, openclaw-migration, messaging-gateway, telegram, discord, slack, whatsapp, signal, cron-scheduler, webhook-subscriptions, delegation, subagents, kanban, multi-agent, terminal-backends, modal, daytona, vercel-sandbox, tui, ink-react, json-rpc, prompt-caching, plugin-system, model-providers, os-level-isolation, trust-model, security-policy, supply-chain, dependency-pinning, mit-licensed, model-agnostic]
---

# Synthesis — Nous Research Hermes Agent: The Self-Improving Open-Source Personal Agent

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | nousresearch/hermes-agent |
> | Author | Nous Research (maintainer: Teknium + community) |
> | URL | https://github.com/nousresearch/hermes-agent |
> | File | raw/articles/nousresearchhermes-agent.md |
> | Type | GitHub repository deep fetch (README + 30 key files) |
> | License | MIT |
> | Ingested | 2026-05-15 |

## Summary

**Hermes Agent** is Nous Research's open-source (MIT) **self-improving personal AI agent** — the repo's central claim is "the only agent with a built-in learning loop": it creates skills from experience, improves them during use, nudges itself to persist knowledge, searches its own past conversations (SQLite FTS5 + LLM summarization), and builds a deepening model of who you are across sessions via [Honcho](https://github.com/plastic-labs/honcho) dialectic user modeling. It is **model-agnostic** (Nous Portal, OpenRouter 200+ models, NovitaAI, NVIDIA NIM, Xiaomi MiMo, z.ai/GLM, Kimi/Moonshot, MiniMax, Hugging Face, OpenAI, native AWS Bedrock, or any OpenAI-compatible endpoint — switched with `hermes model`, no lock-in) and **infrastructure-agnostic** ($5 VPS → GPU cluster → serverless Modal/Daytona/Vercel Sandbox that hibernate when idle). It ships a **messaging gateway** (Telegram, Discord, Slack, WhatsApp, Signal, Email, and ~17 platform adapters total incl. Matrix, Mattermost, DingTalk, WeCom, Weixin, Feishu, QQBot, BlueBubbles, webhook, API server), a full TUI (React/Ink frontend over a Python JSON-RPC gateway, with the web dashboard embedding the real TUI through a PTY bridge rather than reimplementing it), **cron scheduling and webhook subscriptions** with multi-platform delivery, **delegation** (isolated subagents, leaf/orchestrator roles, bounded spawn depth, parallel batches), a SQLite-backed **kanban** multi-agent work queue, profiles (fully isolated multi-instance), and an explicit **OpenClaw migration path** (`hermes claw migrate` imports SOUL.md, MEMORY.md/USER.md, skills, allowlists, messaging configs, allowlisted API keys). Architecturally it is a synchronous `AIAgent` loop (`run_agent.py`, ~12k LOC) over a self-registering tool registry (`tools/registry.py` → toolsets in `toolsets.py`, 40+ tools), with a hard **prompt-caching policy** (never alter past context, toolsets, or system prompt mid-conversation; slash commands that mutate cache-state default to deferred invalidation with opt-in `--now`). Its **SECURITY.md** is unusually explicit: *the only security boundary against an adversarial LLM is the operating system* — approval gates, output redaction, and Skills Guard are declared in-process heuristics, not containment; real isolation comes from terminal-backend sandboxes (Docker/SSH/Modal/Daytona/Singularity) or whole-process wrapping (own Docker image or NVIDIA OpenShell). Repo-side engineering policy is equally opinionated: dependency upper-bounds after the litellm compromise, SHA-pinned actions, hermetic test wrapper (`scripts/run_tests.sh`), a ban on "change-detector" tests, HARDLINE skill-authoring standards, and a closed set of in-tree memory providers (new backends must ship as standalone plugins).

## Key Insights

### The learning loop is the differentiator, and it is engineered end-to-end

- **Skill creation from experience**: after complex tasks the agent autonomously creates skills (SKILL.md + helper scripts), compatible with the agentskills.io open standard; skills self-improve during use (patch counts are tracked).
- **The Curator** (`agent/curator.py`) is a background skill-lifecycle daemon with a genuinely thoughtful safety envelope: it only touches skills with `created_by: "agent"` provenance (bundled and hub-installed skills are off-limits), **never deletes** (max destructive action is archive to `~/.hermes/skills/.archive/`, restorable, with pre-run tar.gz backups), **pinned skills are exempt** from every auto-transition and from the LLM review pass, and `skill_manage(action="delete")` refuses pinned skills. Telemetry lives in a sidecar `.usage.json` (use/view/patch counts, last activity, state: active/stale/archived). This is "self-improving" with the destructive edges deliberately rounded off — a pattern worth stealing for any agent-memory system.
- **Memory providers are pluggable but the in-tree set is closed**: honcho, mem0, supermemory, byterover, hindsight, holographic, openviking, retaindb — each implements a `MemoryProvider` ABC (`sync_turn`, `prefetch`, `shutdown`, optional `post_setup`). Policy (May 2026): new providers must ship as standalone plugin repos; PRs adding in-tree provider directories are closed. Rationale is coupling/maintenance, not quality — memory providers are the most common plugin type and shouldn't all live in the core tree.
- **Session search**: FTS5 full-text search over past conversations with LLM summarization for cross-session recall; cron sessions pass `skip_memory=True` by default so scheduled runs don't pollute memory providers.

### The trust model is the most honest security doc in the agent-harness space

SECURITY.md names **one load-bearing boundary — OS-level isolation** — and explicitly demotes everything else:

- The approval gate detects common destructive shell patterns but "shell is Turing-complete; a denylist over shell strings is structurally incomplete" — it catches cooperative-mode mistakes, not adversarial output. **Approval-gate bypasses, redaction bypasses, and prompt injection per se are out of scope** for security reports (they're welcome as regular issues/PRs).
- Two supported isolation postures, chosen deliberately: **terminal-backend isolation** (confines shell + file tools, but NOT the agent's own Python process — code-execution, MCP subprocesses, plugins, hooks, skills all run in-process) vs **whole-process wrapping** (own Docker/Compose image or NVIDIA OpenShell per-session sandboxes with declarative fs/network-L7/process/inference policy and a Provider credential store). Whole-process wrapping is the supported posture when the agent ingests untrusted surfaces (open web, email, multi-user channels, untrusted MCP servers).
- **Credential scoping** (stripping provider keys from subprocess envs) is framed as "reduces casual exfiltration. It is not containment."
- **External surfaces** (gateway adapters, HTTP plugins, ACP/TUI IPC) require operator-configured allowlists; adapters that fail open without an allowlist are treated as code bugs; session IDs are "routing handles, not authorization boundaries."
- **Plugin/skill trust** = operator review before install, and reviewing a skill means reading its Python — skills execute arbitrary Python at import time. A malicious community skill is "the expected failure mode of one that wasn't reviewed, not a vulnerability."

### Routines parity with Claude Code Routines — shipped two months earlier

The repo's `hermes-already-has-routines.md` is a competitive teardown of Anthropic's Claude Code Routines announcement: cron triggers, GitHub webhook events, and API-triggered runs all have working Hermes equivalents (`hermes cron create "0 2 * * *" … --deliver telegram`, `hermes webhook subscribe …`). Differentiators claimed: unlimited runs/day (vs 5–25 on Routines tiers), any model (vs Claude-only), delivery anywhere (Telegram/Discord/Slack/SMS/email/GitHub comments/local files), your infrastructure and data residency, MIT license. Hermes-only extras: **script injection** (a Python pre-run script's stdout becomes context — the `[SILENT]` pattern suppresses no-change notifications), **multi-skill chaining** per automation, model-agnostic per-job economics. This doc is a useful primary source for the 2026 "scheduled agent automation" convergence.

### Harness engineering patterns worth mining

- **Central command registry**: one `COMMAND_REGISTRY` of `CommandDef` objects in `hermes_cli/commands.py` feeds CLI dispatch, gateway dispatch, `/help`, the Telegram BotCommand menu, Slack subcommand routing, and autocomplete — adding an alias is a one-tuple change with every surface updating automatically. `gateway_config_gate` can promote a cli-only command into the gateway when a config flag is truthy.
- **Prompt-caching discipline as a first-class policy**: no mid-conversation changes to past context, toolsets, or system-prompt state; the ONLY context alteration is compression. Cache-breaking "forces dramatically higher costs." Skill slash commands default to deferred invalidation (next session) with opt-in `--now`. `/steer` injects a mid-run nudge the agent sees after its next tool call "without interrupting the turn or breaking prompt cache."
- **Delegation semantics**: synchronous subagents (parent waits; parent interrupt cancels child), `role="leaf"` vs `role="orchestrator"`, `max_spawn_depth` (default 2), concurrency cap (default 3), file-coordination layer so sibling subagents don't clobber edits — and an explicit durability caveat: `delegate_task` is NOT durable; long-running work must go through cron or `terminal(background=True, notify_on_complete=True)`.
- **Plugin rules with teeth**: plugins MUST NOT modify core files; if a capability is missing, expand the generic plugin surface instead (PR #5295 removed 95 lines of hardcoded honcho argparse from main.py). Model-provider plugins are a separate lazy discovery system where user plugins override bundled ones last-writer-wins — third parties can swap any built-in provider profile without a repo patch.
- **Hermetic testing culture**: `scripts/run_tests.sh` closes five local-vs-CI drift sources (provider API keys, HOME, timezone, locale, xdist worker count). The **change-detector test ban** is a crisp rule: "if the test reads like a snapshot of current data, delete it; if it reads like a contract about how two pieces of data must relate, keep it."
- **Supply-chain policy**: every dependency needs an upper bound (`>=floor,<next_major`), git deps and GitHub Actions pinned to commit SHAs, CI-only pip pinned exact — established after the litellm compromise and reinforced after the Mini Shai-Hulud worm campaign (May 2026).
- **Skill authoring HARDLINE standards**: description ≤60 chars one sentence; prose must reference native tools by name (grep→`search_files`, cat→`read_file`, sed/awk→`patch`) rather than shell utilities; `platforms:` gating audited against actual imports; credit the human author, not the tool; canonical section order (When to Use / Prerequisites / How to Run / Quick Reference / Procedure / Pitfalls / Verification); helper scripts shipped rather than inline-parsed each call; tests stdlib+pytest only, no live network.
- **Conditional skill activation**: `fallback_for_toolsets` / `requires_toolsets` / `fallback_for_tools` / `requires_tools` frontmatter gates skill visibility at prompt-build time — e.g. a DuckDuckGo skill shown ONLY when the Firecrawl-backed web toolset is unavailable. Graceful-degradation-as-metadata, not prose.

### Velocity and scale (from release notes v0.2.0→v0.13.0)

v0.11.0 alone (April 2026): 1,556 commits, 761 merged PRs, 224k insertions, 29 community contributors — the Ink TUI rewrite (~310 commits), the Transport ABC (Anthropic/ChatCompletions/ResponsesApi/Bedrock transports extracted from `run_agent.py`), five new inference paths, QQBot as the 17th platform, expanded plugin surface (hooks can veto tool calls, transform tool results and terminal output), shell hooks (wire any shell script as a lifecycle hook, no Python), and webhook direct-delivery mode (zero-LLM push notifications). ~17k tests across ~900 files as of May 2026.

## Reference Card

| Dimension | Hermes Agent |
|---|---|
| Maker / license | Nous Research / MIT |
| Language & scale | Python 3.11+ core (~12k-LOC agent loop), TypeScript Ink TUI, ~17k tests |
| Models | Any OpenAI-compatible endpoint; native Bedrock, NIM, Nous Portal, OpenRouter, Codex OAuth (GPT-5.5), Gemini OAuth; per-task auxiliary model overrides |
| Interfaces | CLI, Ink TUI (`hermes --tui`), web dashboard (PTY-embedded TUI), 17 messaging platforms, ACP (VS Code/Zed/JetBrains), API server, webhook |
| Learning loop | Autonomous skill creation + self-improvement, Curator auto-archive (agent-created only, never deletes), Honcho/mem0/etc. memory plugins, FTS5 session search |
| Automation | Cron (duration/"every"/cron-expr/ISO one-shot), webhook subscriptions (HMAC), script pre-injection, `context_from` job chaining, 3-min hard interrupt, catchup window |
| Delegation | Sync subagents, leaf/orchestrator roles, spawn depth ≤2 default, parallel batches ≤3 default, file-coordination layer |
| Multi-agent | Kanban: SQLite board, dispatcher loop (stale-claim reclaim, auto-block after ~5 spawn failures), board=hard boundary / tenant=soft namespace |
| Isolation | 7 terminal backends (local, Docker, SSH, Singularity, Modal, Daytona, Vercel Sandbox); whole-process wrapping via own image or NVIDIA OpenShell |
| Security stance | OS is the only boundary; in-process heuristics ≠ containment; allowlist required on every network-exposed adapter; credential env-scoping is anti-exfil, not containment |
| Supply chain | Upper-bound deps, SHA-pinned actions, hermetic CI-parity test wrapper, change-detector test ban |
| Notable interop | `hermes claw migrate` (OpenClaw import), agentskills.io standard, MCP client, HermesClaw WeChat bridge |

## Relationships

- RELATES TO: [[src-agents-that-remember-introducing-agent-memory|Cloudflare Agent Memory synthesis]] — same problem (persistent cross-session memory for personal agents), opposite packaging: Cloudflare sells a managed retrieval service with five parallel channels; Hermes self-hosts the whole loop (curated memory files + pluggable providers + FTS5 session search) on your own infrastructure.
- RELATES TO: [[src-claude-os-persistent-memory-brobertsaz|claude-os synthesis]] — another persistent-memory personal-agent build; Hermes generalizes it into a plugin ecosystem with a closed in-tree provider set and a Curator lifecycle layer neither has.
- COMPLEMENTS: [[src-cloudflare-agent-memory-rrf-retrieval-context-rot-solution-2026-04-17|Cloudflare Agent Memory (RRF retrieval)]] — Hermes' FTS5 session search + summarization is the self-hosted counterpart to Cloudflare's RRF retrieval channels for the context-rot problem.
- RELATES TO: [[src-context-mode|Context Mode synthesis]] — both attack context-window economics; Context Mode does it with sandboxed tool execution and compaction-surviving snapshots, Hermes with prompt-cache discipline, `/compress`, and auxiliary-model compression.
- COMPLEMENTS: [[src-effective-harnesses-for-long-running-agents-anthropic|Anthropic: Effective Harnesses for Long-Running Agents]] — Hermes' cron hardening (3-minute interrupt, catchup windows, tick locks, skip_memory on cron sessions) is concrete engineering for exactly the long-running-agent failure modes Anthropic describes.
- RELATES TO: [[src-kimi-k2-6-moonshot-agent-swarm|Kimi K2.6 agent swarm synthesis]] and [[src-multica-managed-agents-platform|Multica synthesis]] — Hermes' kanban dispatcher + bounded orchestrator delegation is the open-source, self-hosted member of the 2026 multi-agent orchestration cohort.
- RELATES TO: [[src-agentic-coding-harness-landscape-2026|Agentic coding harness landscape 2026]] — Hermes is the personal-assistant/general-purpose entry in the 2026 harness landscape (vs coding-IDE harnesses); its command-registry, plugin-veto, and skill-gating patterns belong to the same convergent harness vocabulary as [[src-cline-sdk-open-source-agent-runtime-2026-05-13|Cline SDK]].
- BUILDS ON: [[harness-engineering-is-the-dominant-performance-lever|Harness engineering is the dominant performance lever]] — Hermes is a full production instance of the thesis: loop iteration budgets, cache discipline, approval gates, context compression, and delegation are all harness features, and the repo treats them as such in policy form.

## Backlinks

[[Cloudflare Agent Memory synthesis]]
[[claude-os synthesis]]
[[Cloudflare Agent Memory (RRF retrieval)]]
[[Context Mode synthesis]]
[[Anthropic: Effective Harnesses for Long-Running Agents]]
[[Kimi K2.6 agent swarm synthesis]]
[[Agentic coding harness landscape 2026]]
[[Harness engineering is the dominant performance lever]]
