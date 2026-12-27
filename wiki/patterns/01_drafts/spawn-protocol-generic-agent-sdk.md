---
title: "Pattern — Spawn protocol for the generic Claude Agent SDK runtime: bridge a Per-Project Assistant Profile to a running assistant on `claude-agent-sdk` / `claude -p` (tool-agnostic Profile → concrete SDK consumption points)"
type: pattern
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 2
created: 2026-12-23
updated: "2026-12-23"
sources:
  - id: agent-sdk-python-reference
    type: article
    url: https://code.claude.com/docs/en/agent-sdk/python
    file: raw/articles/agent-sdk-reference-python-claude-code-docs.md
    description: "Official Claude Agent SDK Python reference (ingested 2026-04-14) — query()/ClaudeSDKClient, ClaudeAgentOptions, hooks, permission modes, ResultMessage telemetry, AgentDefinition, MCP server configs. Primary source for the consumption-point mapping."
  - id: companion-profile-schema
    type: file
    file: wiki/config/assistant-profile-schema.yaml
    description: "T071 reconciled Profile schema (v1 draft, 2026-12-23) — the 6 sections this protocol maps; forbidden-field block (runtime_targets etc.) shapes the tool-agnosticism contract this protocol honors"
  - id: anthropic-programmatic-credit-pool
    type: wiki
    file: wiki/sources/ai-models/src-anthropic-programmatic-credit-pool-policy-change-2026-06-15.md
    description: "Source-synthesis — Agent SDK credits / `claude -p` programmatic credit pool (effective 2026-06-15, $20–$200/mo by tier, no rollover, API rates). Drives the cost-telemetry obligation below."
  - id: spawn-protocol-multica
    type: wiki
    file: wiki/patterns/01_drafts/spawn-protocol-multica-the-runtime-agnostic-bridge-from-per-project-profile-to-multicas-10-cli-daemon.md
    description: "First concrete spawn protocol (Multica, 2026-05-09) — structural template this generic-SDK protocol follows; also the runtime this one serves when bypassing Multica"
  - id: epic-e024
    type: wiki
    file: wiki/backlog/epics/milestone-v2/e024-per-project-assistant-configurations-to-capture-programmatic-credit-and-enable-ecosystem-spawn.md
    description: "Parent E024 — M004 spawn protocols; this protocol is task T078, the first runtime spawn protocol authored (Multica's was authored earlier under the same module)"
  - id: task-t078
    type: wiki
    file: wiki/backlog/tasks/T078-author-spawn-protocol-generic-agent-sdk.md
    description: "Authoring task — Done-When checklist this page is written against"
tags: [pattern, spawn-protocol, generic-agent-sdk, claude-agent-sdk, claude-p-cli, runtime-bridge, per-project-assistant, profile-to-runtime, "2026-12-23", ai-agents, draft, e024-m004]
---

# Pattern — Spawn protocol for the generic Claude Agent SDK runtime

## Summary

Spawn protocol that consumes a [[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Per-Project Assistant Profile]] and materializes a running assistant on the **generic Claude Agent SDK runtime** — the family of consumers Anthropic's 2026-06-15 policy names as "programmatic": the `claude-agent-sdk` Python/TypeScript libraries, the `claude -p` non-interactive CLI, Claude Code GitHub Actions, and any third-party app built on the Agent SDK. This is the protocol **task T078** authoring. It is the lowest-level bridge: where [[spawn-protocol-multica-the-runtime-agnostic-bridge-from-per-project-profile-to-multicas-10-cli-daemon|spawn-protocol-multica]] compiles a Profile into a managed daemon agent (workspace, board, WebSocket telemetry), this protocol compiles the same Profile into **direct SDK/CLI invocation** — for one-shot scripts, cron/CI jobs, GitHub Actions, and any use case that deliberately bypasses a managed runtime.

The protocol keeps the Profile intact and tool-agnostic (schema `forbidden:` block honored — the Profile is never edited to fit the SDK; this page alone encodes SDK-specific knowledge). Every Profile section maps to a concrete consumption point in `ClaudeAgentOptions` / `claude` CLI flags, verified against the ingested official SDK reference ([[agent-sdk-python-reference|raw/articles/agent-sdk-reference-python-claude-code-docs.md]], fetched 2026-04-14). Because this runtime draws from the **programmatic credit pool** (use-it-or-lose-it, API-rate billed — see [[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|credit-pool synthesis]]), the protocol carries a hard cost-telemetry obligation: every spawn must read `ResultMessage.total_cost_usd` and compare against the Profile's `model_routing.cost_ceilings` (value-equivalent USD) — the credit pool makes unmeasured spawns literally expire money.

> [!note] Ground-truth note — 2026-12-23 (evolution-agent, unattended)
> The SDK surface documented below is per the official Python reference ingested
> 2026-04-14 into `raw/`. The schema this protocol consumes
> (`wiki/config/assistant-profile-schema.yaml`) is **status: draft** (T071,
> reconciled against the three live `.assistant/` Profiles 2026-12-23) — section
> names below match the reconciled schema; if the schema changes at operator
> review, this mapping table is the only place that must re-sync. No live
> Profile was mutated and no SDK code was executed to author this page; the
> example in "Runnable example" is a composition sketch, not a verified run
> (this host's assistant fleet runs on sovereign-os/gateway runtimes, not on
> programmatic Claude credits).

## Pattern Description

Deterministic mapping: read Profile YAML → render `ClaudeAgentOptions` (or `claude -p` flags) → invoke → observe `ResultMessage` → verify against Success Criteria. One Profile = one focused job = one SDK invocation shape.

| Profile section (T071 schema) | SDK consumption point | How mapped |
|---|---|---|
| **Identity** (`profile_name`, `project`, `owner`, `identity.purpose`) | SDK `agents` / `AgentDefinition` name+description; `--system-prompt` framing | Profile name → agent/session identifier (e.g. `rename_session`/`tag_session` metadata, or the `AgentDefinition` description); `identity.purpose` → head of the composed system prompt. No tool enumeration in Identity (forbidden field) — the SDK never sees a "runtime_targets" list because the Profile must not carry one. |
| **Knowledge Scope** (`brain_files`, `forbidden_scope`, `mcp`-adjacent references, `second_brain_references`) | `ClaudeAgentOptions.setting_sources` + `mcp_servers` (Stdio/SSE/HTTP configs); in-process tools via `tool()` + `create_sdk_mcp_server()` | `brain_files` (CLAUDE.md/AGENTS.md/rules) → picked up via `setting_sources: ["project", "user"]` + explicit `system_prompt` composition from those files; hub/second-brain references → mounted paths + MCP server entries; `forbidden_scope` → enforced via `can_use_tool` callback deny-list (below), never by trust alone. |
| **Action Surface** (`allowed_actions`, `forbidden_actions`, `escalation_triggers`) | `ClaudeAgentOptions.allowed_tools` (auto-approve list), `permission_mode`, `can_use_tool` callback, `hooks` (PreToolUse/PostToolUse) | `allowed_actions` are abstract capabilities → translated by the *spawner* (not the Profile) into concrete SDK tool-name lists for `allowed_tools`; `forbidden_actions` → `can_use_tool` returning `PermissionResultDeny(message=...)` with the Profile's stated reason, plus `interrupt: true` for cross-project-edit violations; `escalation_triggers` → a Stop-hook/Notification hook that halts and routes to the operator channel instead of retrying. |
| **Model Routing** (`preferences` tiers, `cost_ceilings`, `principles`) | `ClaudeAgentOptions.model`, `max_budget_usd`, `effort`, `thinking`; `set_model()` mid-session | Abstract complexity tiers → the spawner resolves each tier to an actual model at invocation time (the Profile deliberately names no vendor/model — tool-agnosticism gate). `cost_ceilings` → `max_budget_usd` (SDK-native cost cap) set from the Profile's value-equivalent USD target for the run; `principles` (e.g. local-when-possible) are advisory to the spawner's tier resolver, not to the SDK. |
| **Prompt Templates** (`system`, `on_*` triggers) | `system_prompt` (preset or custom string); `UserPromptSubmit` hook for per-trigger injection | `prompt_templates.system` → `system_prompt` verbatim (sacrosanct operator language preserved — schema `operator-doctrine-preservation` gate); `on_error` / `on_uncertainty` templates → spawner-side: injected as follow-up `query()` prompts or surfaced via the permission callback's deny `message`, since SDK hooks observe rather than rewrite prompts. |
| **Success Criteria** (`observable_outcomes`, measurable criterion, `telemetry`) | `ResultMessage` (subtype, is_error, num_turns, total_cost_usd, structured_output) + session persistence (`list_sessions`/`get_session_messages`) | Every spawn terminates by writing a `ResultMessage` summary (cost, turns, error state) to the Profile's `telemetry` sinks; `observable_outcomes` become the spawner's post-run assertions (checkable, not aspirational — schema doctrine); the measurable criterion (monthly USD or weekly progress per the reconciled schema) is what the telemetry loop actually reviews. |

Two consumption shapes, per the SDK reference:

- **`query()`** — new session per invocation. Correct shape for one-shot jobs: the cron/CI case, `claude -p` equivalents, any job where the Profile defines a single focused cycle (research, synthesis, audit runs).
- **`ClaudeSDKClient`** — persistent session across exchanges, supports `interrupt()`, `set_model()`, `set_permission_mode()`. Correct shape for long-running/24-7 Profiles (`runnable_24_7: true`), where escalation triggers need mid-session intervention rather than process restart.

The `claude -p` CLI variant is the same protocol at the shell boundary: `system_prompt` → `--append-system-prompt`/`--system-prompt` flag; `allowed_tools` → `--allowedTools`; `model` → `--model`; output consumed as JSON (`--output-format json`) yielding the same ResultMessage-equivalent telemetry fields. GitHub Actions consumers run the identical shape under CI secrets.

## Instances

| Instance | Profile | Status |
|---|---|---|
| this project (research wiki) hub-evolve lane | `.assistant/pipeline-synthesis.yaml` v3 (live, PASSes reconciled schema) | Design-complete via this protocol; actual SDK spawn NOT executed (host fleet runs sovereign-os/gateway runtimes — not a programmatic-credit consumer). First real spawn awaits an operator decision to spend programmatic credits. |
| any `.assistant/` Profile as a cron one-shot | continuous-research v3 | Same shape via `query()`; unexecuted for the same reason. |
| third-party Agent SDK app | any | In scope per the 2026-06-15 policy definition; this page's mapping is runtime-neutral across them. |

## When To Apply

> [!success] **Apply spawn-protocol-generic-agent-sdk when**
>
> - The job is one-shot or cron/CI-shaped (research cycle, nightly synthesis, GitHub Action) — `query()` shape
> - The use case deliberately bypasses a managed runtime (Multica daemon overhead is unwanted)
> - The consumer is `claude -p` or an Agent SDK third-party app that will draw programmatic credits — and cost telemetry is wired (mandatory, see below)
> - A long-running 24-7 Profile needs SDK-native session control (interrupt, mid-session `set_model`) — `ClaudeSDKClient` shape

## When Not To

> [!warning] **Do NOT apply this protocol when**
>
> - The runtime is Multica-managed (use [[spawn-protocol-multica-the-runtime-agnostic-bridge-from-per-project-profile-to-multicas-10-cli-daemon|spawn-protocol-multica]] — board/telemetry/workspace primitives are lost here)
> - The runtime is OpenClaw or Hermes directly (T079/T081 protocols; OpenClaw consumption is its own bridge)
> - The job must not touch programmatic credits and the operator wants interactive-pool billing — interactive Claude Code is out of this protocol's scope by policy definition

## The 6-Step Spawn Sequence

```
1. VALIDATE — Profile passes the T071 schema gates (required fields, tool-agnosticism,
   one-focused-job). Never spawn a schema-violating Profile (same anti-pattern as
   the Multica protocol's step 1).
2. RESOLVE ROUTING — spawner maps Profile.model_routing.preferences tiers to actual
   models at invocation time (Profile names none). Set max_budget_usd from
   cost_ceilings for this run's envelope.
3. COMPOSE — system_prompt = prompt_templates.system + brain_files content;
   allowed_tools = spawner translation of allowed_actions; mcp_servers from
   knowledge_scope; forbidden_actions compiled into a can_use_tool deny-list
   carrying the Profile's stated reasons.
4. INVOKE — query() for one-shot; ClaudeSDKClient for 24-7. claude -p /
   GitHub Actions consumers: same shape at the CLI/CI boundary.
5. OBSERVE — capture ResultMessage: subtype, is_error, num_turns,
   total_cost_usd, structured_output. Append to the Profile's telemetry sinks.
6. VERIFY — assert observable_outcomes; compare total_cost_usd against
   cost_ceilings (programmatic credits are non-rolling — drift here is direct
   money loss). Drift → update Profile through human review, never auto-mutate.
```

## Runnable Example (composition sketch — NOT an executed run)

The T078 Done-When asks for a runnable example invoking this project's Profile. Per the ground-truth note above, no programmatic-credit spawn has been executed on this host, so what follows is the faithful composition of that invocation from verified sources (SDK reference + live `.assistant/pipeline-synthesis.yaml`), ready to run when the operator decides to spend credits:

```python
# Spawn the pipeline-synthesis Profile on the generic Agent SDK runtime.
# Requires: pip install claude-agent-sdk; a claude CLI on PATH; programmatic
# credits available (2026-06-15 policy: draws from the Agent SDK credit pool).
import anyio, yaml
from claude_agent_sdk import query, ClaudeAgentOptions, tool, create_sdk_mcp_server

profile = yaml.safe_load(open(".assistant/pipeline-synthesis.yaml"))

# Step 3 — compose (spawner-side translation; Profile stays tool-agnostic).
system_prompt = profile["prompt_templates"]["system"]          # verbatim, sacrosanct
allowed = profile["action_surface"]["allowed_actions"]          # abstract -> concrete tool names is a spawner decision
ceilings = profile["model_routing"]["cost_ceilings"]            # value-equivalent USD

async def run():
    async for msg in query(
        prompt="Run one synthesis cycle per the Profile's workflow contract.",
        options=ClaudeAgentOptions(
            system_prompt=system_prompt,
            allowed_tools=allowed,
            setting_sources=["project"],          # picks up CLAUDE.md/AGENTS.md brain files
            max_budget_usd=ceilings["hard_stop_usd"],   # SDK-native cost cap
            max_turns=40,
            # can_use_tool=<deny-list callback compiled from forbidden_actions>,
        ),
    ):
        pass  # collect ResultMessage -> telemetry sink -> step 6 verification

anyio.run(run)
```

Faithfulness disclosure: field names are per the ingested official Python reference; the `ceilings` key names are illustrative (the live Profile's cost structure must be read at spawn time); the `can_use_tool` callback is sketched, not implemented — implementing it is spawner work that belongs with the first real execution, not with this wiki page.

## Trade-offs

| Trade-off | Direction |
|---|---|
| Generic SDK vs Multica-managed | Generic = zero daemon overhead, CI/cron-native, but loses board view, workspace model, and team telemetry. ACCEPTED for one-shot/CI lanes; Multica stays the priority for managed agents (E024-M004 sequencing). |
| Programmatic credits vs API key | Credit pool is use-it-or-lose-it and tier-capped ($20–$200/mo); an API key is unlimited but unmetered. The Profile's cost_ceilings discipline works under either — this protocol mandates the telemetry either way. |
| `query()` vs `ClaudeSDKClient` | One-shot simplicity vs session control. Choose per Profile.runnable_24_7, not per convenience. |
| Spawner-side capability translation | allowed_actions (abstract) → allowed_tools (concrete) requires a human/blessed mapping table per project — it cannot live in the Profile (tool-agnosticism) nor be invented at runtime silently. Keep the table next to the Profile and review it with the Profile. |

## Anti-Patterns

| Anti-pattern | Why bad |
|---|---|
| Adding `runtime_targets` (or any tool list) to the Profile to "make the SDK mapping easier" | Forbidden vendor-lock field per the 2026-05-09 turn-4 operator correction; the mapping lives in THIS page and the spawner, never in the Profile |
| Spending programmatic credits without reading `ResultMessage.total_cost_usd` | Credits expire monthly; unmeasured spawns are unbounded money loss and defeat cost_ceilings |
| Trusting `forbidden_scope` prose instead of wiring `can_use_tool` deny | Prose is not enforcement; the schema's validation gates assume the spawner enforces |
| Re-authoring the Profile per SDK version drift | The Profile is the stable contract; SDK drift is re-synced in this protocol page only |
| One session reused across multiple Profiles | One Profile = one focused job = one invocation shape; mixing Profiles in a session corrupts success-criteria attribution |
| Auto-mutating the Profile when step 6 detects drift | Versioning policy: migration is human-reviewed, never automated |

## Relationships

- IMPLEMENTS: [[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]] for the generic Agent SDK runtime
- PART OF: [[e024-m004-spawn-protocols-per-runtime|E024-M004 — Spawn Protocols per Runtime]] (task T078)
- COMPLEMENTS: [[spawn-protocol-multica-the-runtime-agnostic-bridge-from-per-project-profile-to-multicas-10-cli-daemon|Pattern — spawn-protocol-multica]] — same Profile, managed-daemon runtime
- CONSUMES: [[assistant-profile-schema|Assistant Profile Schema (T071)]] — the 6 sections mapped above; forbidden-field block honored
- GROUNDED IN: [[src-anthropic-programmatic-credit-pool-policy-change-2026-06-15|Anthropic Programmatic Credit Pool synthesis]] — the billing reality this runtime draws from
- BUILDS ON: [[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools|Concept — Declarative Agent Programming Spectrum]] — L5 Harness: this protocol compiles the Profile into the harness layer

## Backlinks

[[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]]
[[E024-M004 — Spawn Protocols per Runtime]]
[[Pattern — spawn-protocol-multica]]
[[Assistant Profile Schema (T071)]]
[[Anthropic Programmatic Credit Pool synthesis]]
[[Concept — Declarative Agent Programming Spectrum]]
