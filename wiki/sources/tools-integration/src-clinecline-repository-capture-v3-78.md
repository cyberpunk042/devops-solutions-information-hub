---
title: "Synthesis — Cline (github.com/cline/cline): Agentic Coding IDE Extension Repository Capture — v3.78 README + SDK Docs + System-Prompt Variant Architecture + Hook Fixture Taxonomy"
aliases:
  - "Cline Repository Capture 2026-04-15"
  - "cline/cline README deep fetch"
type: source-synthesis
domain: tools-integration
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: clinecline
    type: documentation
    url: https://github.com/cline/cline
    file: raw/articles/clinecline.md
    title: "cline/cline — GitHub repository capture (README + 30 deep-fetched key files)"
    ingested: 2026-04-15
    description: "Deep fetch of the cline/cline repository: README, CHANGELOG through v3.78.0, docs/cline-sdk/overview.md (ACP-compatible TypeScript SDK), src/core system-prompt architecture (variants/components/tools registry), hook test fixtures (PreToolUse/PostToolUse/UserPromptSubmit/TaskStart), provider catalog, e2e test structure, GitHub Actions responder sample, CONTRIBUTING/SECURITY, and rich-MCP rendering test notes."
tags:
  - cline
  - agentic-coding
  - vs-code-extension
  - agent-runtime
  - acp
  - agent-client-protocol
  - mcp
  - system-prompt-architecture
  - model-variants
  - hooks
  - checkpoints
  - plan-act-modes
  - provider-agnostic
  - apache-2-0
relationships:
  - verb: PEERS
    targets:
      - "[[Synthesis — Cline SDK (@cline/sdk) — Open-Source Agent Runtime Extracted from Cline 2.0, Outperforms Claude Code on Terminal Bench 2.0 (2026-05-13)|Cline SDK synthesis]] — same product family; this page is the v3.78 repository capture (README + deep-fetched files), the SDK synthesis is the 2026-05-13 vendor-announcement event"
  - verb: CORROBORATES
    targets:
      - "[[Synthesis — Agentic Coding Harness Landscape 2026 (Claude Code, Codex, OpenCode, Aider, Cline, Cursor, Gemini CLI, Continue, Crush, Goose)|Agentic Coding Harness Landscape 2026]] — primary-source repository evidence for the Cline row"
  - verb: BUILDS ON
    targets:
      - "[[Model — Claude Code]] — Cline is the architectural twin of Claude Code in an IDE UX; this capture documents its configuration and extension surface first-hand"
  - verb: RELATES TO
    targets:
      - "[[Synthesis — Claude Code Hooks Reference — 26 Lifecycle Events, 4 Handler Types]] — Cline's hook fixture taxonomy is the open-source counterpart to Claude Code's hooks event surface"
      - "[[Synthesis — Claude Code Skill Chaining (YouTube, 2026): Three Layers (Context Fork · File Handoff · ! Commands) Achieve 85% Less Context Burn — 51K → 5-8K Tokens|Claude Code Skill Chaining]] — Cline's .agents/skills/create-pull-request SKILL.md is a concrete example of the skill-as-file pattern"
---

# Synthesis — Cline Repository Capture (v3.78): README, ACP SDK Docs, and the System-Prompt Variant Architecture

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | [github.com/cline/cline](https://github.com/cline/cline) (deep fetch: README + 30 key files) |
> | Capture type | repository documentation snapshot |
> | Ingested | 2026-04-15 |
> | Extension version at capture | v3.78.0 (CHANGELOG head) |
> | License | Apache 2.0 © 2026 Cline Bot Inc. |
> | Raw file | `raw/articles/clinecline.md` (21,920 lines) |

## Summary

This capture is the primary-source repository snapshot of **Cline** — the open-source agentic coding assistant that runs in the CLI and the editor ("Meet Cline, an AI assistant that can use your **CLI** a**N**d **E**ditor"). It is the antecedent artifact to the [[Synthesis — Cline SDK (@cline/sdk) — Open-Source Agent Runtime Extracted from Cline 2.0, Outperforms Claude Code on Terminal Bench 2.0 (2026-05-13)|Cline SDK synthesis]] (2026-05-13): where the SDK synthesis covers the vendor's harness-extraction announcement, this page synthesizes the actual repository contents as captured on 2026-04-15 — the README capability set, the CHANGELOG through v3.78.0, the `docs/cline-sdk/overview.md` ACP-compatible TypeScript SDK documentation, the `src/core/prompts/system-prompt/` architecture (model-family variants, composable components, tool registry), the hook test-fixture taxonomy, the provider catalog, the e2e test structure, and a sample GitHub Actions responder.

Key achievements visible in the capture:

- **Human-in-the-loop by design** — "While autonomous AI scripts traditionally run in sandboxed environments, this extension provides a human-in-the-loop GUI to approve every file change and terminal command, providing a safe and accessible way to explore the potential of agentic AI."
- **Provider-agnostic** — OpenRouter, Anthropic, OpenAI, Google Gemini, AWS Bedrock, Azure, GCP Vertex, Cerebras, Groq, any OpenAI-compatible API, and local models via LM Studio/Ollama, with per-task and per-request token/cost tracking surfaced in the UI.
- **ACP-conformant embeddable SDK** — `npm install cline` exposes `ClineAgent` implementing the [Agent Client Protocol](https://agentclientprotocol.com) lifecycle (`initialize() → authenticate() → newSession() → prompt() ⇄ events → shutdown()`) in-process via an event-emitter pattern instead of stdio JSON-RPC.
- **Production prompt engineering** — a fully modular system-prompt architecture (PromptRegistry → PromptBuilder → TemplateEngine) with model-family variants (generic / next-gen / xs), per-family tool specs, and snapshot-tested prompt generation.

---

## Key Insights

### 1. The README Capability Set — Seven Surfaces

The README documents seven user-facing capabilities, each worth reading as a harness-design decision:

| Surface | Mechanism | Harness-design note |
|---------|-----------|---------------------|
| **Any API and model** | Provider catalog + OpenRouter live model list + local LM Studio/Ollama | Token + cost tracking per task loop AND per request ("keeping you informed of spend every step of the way") |
| **Run commands in terminal** | VS Code ≥1.93 shell-integration API; "Proceed While Running" for long-running processes | Agent is notified of new terminal output while it works — reacts to dev-server/compile errors mid-task |
| **Create and edit files** | Diff-view presentation; edit-or-revert in the diff editor; monitors linter/compiler errors | Proactive self-fixing (missing imports, syntax errors); every change recorded in the file Timeline |
| **Use the browser** | Claude Sonnet Computer Use: launch browser, click, type, scroll, capture screenshots + console logs | Interactive debugging and e2e testing without the user copy-pasting error logs |
| **"add a tool that..."** | MCP self-extension: Cline creates AND installs new MCP servers tailored to the workflow | Tool creation is itself a task — "add a tool that fetches Jira tickets / manages AWS EC2s / pulls PagerDuty incidents" |
| **Add context** | `@url` (fetch→markdown), `@problems` (workspace errors), `@file`, `@folder` | User-curated context injection to avoid wasting API requests on read approvals |
| **Checkpoints** | Workspace snapshot at each step; Compare (diff) and Restore (rollback) buttons | "Safely explore different approaches without losing progress" — e.g. Restore Workspace Only to test app versions |

### 2. CHANGELOG Through v3.78.0 — A Token-Efficiency and Loop-Guard Trail

The recent changelog is a compact record of harness-level hardening (not model changes):

- **v3.78.0** — dedicated "Spend Limit Reached" error UI when spend caps are hit; `read_file` now shows actual line ranges in chat.
- **v3.77.0** — "Lazy Teammate Mode" experimental toggle; `read_file` supports **chunked reading** for targeted file access; `new_task` tool excluded from system prompt in yolo/headless mode.
- **v3.76.0** — **repeated tool call loop detection** to prevent infinite loops wasting tokens; Kanban launch modal; CLI launches Kanban by default with migration view.
- **v3.75.0** — latency improvements for remote workspaces.
- **v3.74.0** — dynamic free-model detection for the Cline API; **file-read deduplication cache** to prevent repeated reads; respect user-configured context window in LiteLLM `getModel()`; skip WebP for GLM/Devstral on llama.cpp.
- **v3.73.0** — W&B Inference by CoreWeave provider (17 models); improved parallel tool calling for OpenRouter/Cline providers; graceful error returns from `read_file`/`list_files`/`list_code_definition_names`/`search_files` instead of crashing.

This is the same optimization vocabulary as the [[Synthesis — 18 Claude Code Token Hacks in 18 Minutes|token-hacks synthesis]] and the [[Synthesis — Claude Code Skill Chaining (YouTube, 2026): Three Layers (Context Fork · File Handoff · ! Commands) Achieve 85% Less Context Burn — 51K → 5-8K Tokens|skill-chaining synthesis]]: dedup caches, chunked reads, loop detection, and spend caps are convergent harness features across vendors.

### 3. The Cline SDK Docs (Pre-Extraction) — ACP as the Integration Contract

`docs/cline-sdk/overview.md` (captured 2026-04-15, i.e. BEFORE the 2026-05-13 `@cline/sdk` announcement) already documents the embeddable agent:

- **Lifecycle**: `initialize()` → `authenticate()` → `newSession()` → `prompt()` ⇄ events → `shutdown()`, plus `cancel()`, `setSessionMode()` (`plan`/`act`), and experimental `unstable_setSessionModel()` (model IDs in `"provider/modelId"` format).
- **ACP conformance**: prompt content blocks (`TextContent`/`ImageContent`/`EmbeddedResource`), stop reasons (`end_turn`/`error` currently produced), and session-update events mirroring the ACP `SessionUpdate` union: `agent_message_chunk`, `agent_thought_chunk`, `tool_call`, `tool_call_update`, `plan`, `available_commands_update`, `current_mode_update`, `config_option_update`, `session_info_update`, plus a non-ACP `error`.
- **Key architectural difference from stdio ACP**: "the SDK uses an **event emitter pattern** instead of a transport connection" — permissions via `setPermissionHandler()` callback instead of `connection.requestPermission()`, and embeddable multiple concurrent sessions instead of a single process/connection. Stdio-based ACP (IDE integration) goes through the `cline` CLI binary via the `AcpAgent` wrapper.
- **Permission model**: `allow_once` / `allow_always` / `reject_once` option kinds; **if no permission handler is set, all tool calls are rejected for safety** — the safe default is deny.
- **Auth**: two OAuth flows (`cline-oauth` browser flow with 5-minute timeout; `openai-codex-oauth` for ChatGPT subscriptions), or BYO API keys pre-configured via `cline auth -p anthropic -k …` writing to `~/.cline/data/`; custom `clineDir` must be passed to both SDK and CLI `--config`.
- **Client capabilities nuance**: when using `ClineAgent` directly, the agent always uses standalone providers for file ops and terminal — pass `{}`; the `fs`/`terminal` capability flags only matter through the stdio `AcpAgent` wrapper where the client delegates operations back.

### 4. The System-Prompt Variant Architecture — Prompt-as-Config-System

`src/core/prompts/system-prompt/` is the most operationally interesting deep-fetch: a modular, composable prompt build system.

- **Registry → Builder → Template**: `PromptRegistry` (singleton) loads variants and components; `PromptBuilder` composes the final prompt; `TemplateEngine` resolves `{{PLACEHOLDER}}` tokens.
- **Variants per model family**: `generic` (universal fallback), `next-gen` (Claude 4+, GPT-5, Gemini 2.5), `xs` (small models). Selection runs through per-variant **matcher functions** (e.g. `modelId.includes("gpt-5") && context.enableNativeToolCalls`); no match → GENERIC.
- **Three-level automatic fallback** ("Only customize what's necessary"): variant selection falls back to GENERIC; tool variants fall back to the GENERIC tool spec via `ClineToolSet.getToolByNameWithFallback()`; components fall back to shared `components/` implementations unless overridden.
- **13 composable components**: `AGENT_ROLE`, `TOOL_USE`, `TASK_PROGRESS`, `MCP`, `EDITING_FILES`, `ACT_VS_PLAN`, `CAPABILITIES`, `FEEDBACK`, `RULES`, `SYSTEM_INFO`, `OBJECTIVE`, `USER_INSTRUCTIONS`, `TODO` — each a reusable section function, shareable or overridable per variant.
- **Native vs XML tool calling as a first-class switch**: variants carry a `use_native_tools: 1` label; native providers (OpenAI, Anthropic, Gemini, OpenRouter, Minimax) receive tools via the provider API, while XML-based tool calling embeds tool instructions in the system prompt and parses `<tool_name><param>value</param></tool_name>` from text — "works with any model that can follow instructions."
- **API-format dimension**: `model.info.apiFormat` selects the request/response shape (`ANTHROPIC_CHAT`, `GEMINI_CHAT`, `OPENAI_CHAT`, `R1_CHAT`, `OPENAI_RESPONSES`).
- **Snapshot-tested prompts**: integration tests assert generated prompts against stored snapshots per model family × provider × context variation, with a `section-title-comparison.json` snapshot tracking the old→new next-gen section-title set (TOOL USE, AUTOMATIC TODO LIST MANAGEMENT, MCP SERVERS, EDITING FILES, PLAN MODE, CAPABILITIES, RULES, SYSTEM INFORMATION, OBJECTIVE, plus per-tool subsections). Prompt drift is caught in CI, not discovered in production.

This is structured-context-as-configuration taken further than any single-vendor prompt file: the prompt is a versioned, tested, fallback-guarded build artifact. It converges with the [[Harness Engineering]] concept page and the [[Synthesis — RLM (Recursive Language Models): Task-Agnostic Inference for Near-Infinite Contexts via REPL + Recursion (MIT OASYS, Dec 2025)|RLM synthesis]] observation that the default RLM system prompt is "structured-context-as-IaC at the system-prompt level."

### 5. Hook Fixture Taxonomy — Four Lifecycle Events in the Extension

The `src/core/hooks/__tests__/fixtures/` README documents a hook system with four event types — `PreToolUse`, `PostToolUse`, `UserPromptSubmit`, `TaskStart` — each with success/blocking/error (and for UserPromptSubmit: context-injection, multiline, large-prompt, special-chars, empty-prompt, malformed-json) fixture scripts. Contract details:

- Hook output is JSON: `{ cancel: boolean, contextModification: string, errorMessage: string }` — a hook can **block** tool execution, **inject context** (e.g. `"WORKSPACE_RULES: Tool [toolName] requires review"`, `"CONTEXT_INJECTION: User is in plan mode"`), or fail loudly (stderr + exit 1).
- Cross-platform runtime differs: Linux/macOS execute hook files directly (shebang + executable bit); Windows routes through a PowerShell bridge piping stdin to a Node companion.
- Hooks read JSON input from stdin (`PreToolUse` input includes `toolName`).

This is a smaller sibling of Claude Code's 26-event hooks surface ([[Synthesis — Claude Code Hooks Reference — 26 Lifecycle Events, 4 Handler Types]]) and independently confirms the convergence: both vendors ship **cancel + context-modification** as the hook return contract, matching the infrastructure-enforcement pattern catalogued in [[Harness Engineering Is the Dominant Performance Lever]].

### 6. Repo Hygiene Artifacts Worth Keeping

- **CLAUDE.md is a manifest of imports**: three lines — `@.clinerules/general.md`, `@.clinerules/network.md`, `@.clinerules/cli.md`. Cline reads CLAUDE.md natively (plus AGENTS.md), keeping the root file as a pure include-list. This is the "manifest with imports" pattern documented in the context-file taxonomy spine work.
- **A shipped SKILL.md**: `.agents/skills/create-pull-request/SKILL.md` with frontmatter (`name`, `description` for auto-triggering), prerequisite checks (`gh` CLI installed/authenticated, clean tree), context gathering (branch, base branch, commit analysis, diff stat), a `--body-file /tmp/pr-body.md` rule to avoid shell-escaping flakiness in `gh pr create`, post-creation steps, error handling, and a summary checklist. A concrete instance of the skill-file pattern the [[Model — Skills, Commands, and Hooks]] model page describes.
- **GitHub Actions responder sample**: `cline-responder.yml` triggers on issue comments containing `@cline`, installs the Cline CLI globally on Node 20, and runs it with `OPENROUTER_API_KEY` + an isolated `CLINE_DIR` in `runner.temp` — the CI/CD integration shape.
- **Extension API for other extensions**: `src/exports/README.md` documents `startNewTask` (with optional base64 images), `sendMessage`, `pressPrimaryButton`/`pressSecondaryButton` via the VS Code extension export, gated by `extensionDependencies`.
- **Rich MCP testing notes**: `RICH_MCP_TESTING.md` documents rendering of MCP responses (embeds, images, OG previews; first n=50 URLs only) with an explicit **attack-URL test list** (data: URIs, `javascript:` XSS payloads, localhost/internal targets) — prompt-injection/rendering hardening tested as first-class fixtures.
- **Provider catalog** (`src/shared/providers/providers.json`): cline, openai-codex (ChatGPT Subscription), gemini, openai-compatible, anthropic, bedrock, vscode-lm (GitHub Copilot), deepseek, openai-native, openrouter, ollama, and more; Bedrock carries an explicit 26-region list.

### 7. E2E Test Structure — Playwright Driving Real VS Code

`src/test/e2e/` runs Playwright against real VS Code instances: `auth.test.ts` (API key setup, provider selection), `chat.test.ts` (messaging, Plan/Act mode switching, slash commands, @ mentions), `diff.test.ts` (diff editor), `editor.test.ts` (code actions). Fixtures include single-root and multi-root workspaces plus a **mock API server** for backend-interaction tests; `npm run test:e2e -- --debug` opens a visible browser and pauses at test start. Linux CI requires an xvfb + GTK/NSS library set. The agent-under-test is itself tested with agentic-browser tooling — the QA loop closes.

---

## Deep Analysis

### Cline vs Claude Code: The Architectural Twin, Documented First-Hand

The [[Model — Claude Code]] spine page calls Cline "the architectural twin of Claude Code in an IDE UX." This capture substantiates that claim file-by-file:

| Dimension | Claude Code | Cline (this capture) |
|-----------|-------------|----------------------|
| Project context | CLAUDE.md | CLAUDE.md (as `@`-import manifest) + AGENTS.md + `.clinerules/*.md` |
| Skills | `.claude/skills/` SKILL.md files | `.agents/skills/` SKILL.md files (create-pull-request shipped in-repo) |
| Hooks | 26 lifecycle events | 4 event types (PreToolUse, PostToolUse, UserPromptSubmit, TaskStart), same `{cancel, contextModification}` contract |
| Tools | MCP + built-ins | MCP with **self-created tools** ("add a tool that…") |
| Modes | plan/act equivalents | explicit `plan`/`act` session modes, both in extension and SDK |
| Rollback | git-based | **per-step workspace checkpoints** with Compare/Restore |
| Runtime API | Claude Agent SDK | ACP-conformant `ClineAgent` (event emitter) + CLI stdio path |

The differences are equally instructive: Cline's **checkpoints** (workspace snapshots at every step) have no direct Claude Code equivalent and address a different recovery philosophy — snapshot-rollback rather than git-discipline. Cline's **MCP self-creation** moves tool authoring inside the task loop. And Cline's **spend-cap UI** (v3.78) treats cost as a first-class runtime state, consistent with its per-request cost tracking.

### The Pre-Extraction SDK Docs Matter

Because this capture predates the 2026-05-13 `@cline/sdk` announcement by ~4 weeks, `docs/cline-sdk/overview.md` shows the ACP-conformant API **as it existed inside the extension repo** — before the harness was extracted into the four-layer `@cline/sdk → @cline/core → @cline/agents → @cline/llms → @cline/shared` stack. Reading the two syntheses together brackets the extraction event: the lifecycle, permission model, event taxonomy, and mode system were already settled design; what the 2026-05-13 release added was packaging, layering, and the Terminal Bench 2.0 benchmark story. The [[Synthesis — Cline SDK (@cline/sdk) — Open-Source Agent Runtime Extracted from Cline 2.0, Outperforms Claude Code on Terminal Bench 2.0 (2026-05-13)|SDK synthesis]] remains the authoritative page for the post-extraction architecture; this page is the primary-source baseline.

### Prompt-Architecture Maturity Is the Real Headline

The least-noticed but most transferable content is §4: Cline ships prompt engineering as a **tested configuration system** — model-family matchers, component composition, tool-spec fallbacks, snapshot baselines, and an explicit native-vs-XML tool-calling switch. Most harnesses in the [[Synthesis — Agentic Coding Harness Landscape 2026 (Claude Code, Codex, OpenCode, Aider, Cline, Cursor, Gemini CLI, Continue, Crush, Goose)|landscape]] treat the system prompt as a template string; Cline treats it as a build artifact with CI. For this vault's operator stack (OpenClaw/OpenArms/OpenFleet reading CLAUDE.md/AGENTS.md/SKILL.md layers), the takeaway is the fallback doctrine: *generic baseline shared by all, per-model overrides only where measured behavior differs* — the same "start minimal, add specifics only when needed" principle the variant CONTRIBUTING.md states verbatim.

---

## Open Questions

1. The captured SDK docs say `mcpServers` in `newSession()` is "not supported yet, but exposed here to maintain conformance with acp protocol" — did the post-extraction `@cline/sdk` land real per-session MCP wiring, and how does it interact with the extension's self-created MCP servers?
2. How do the four extension hook events map onto (or fall short of) Claude Code's 26-event surface for infrastructure-enforcement use cases — specifically, is there a PreCompact equivalent?
3. "Lazy Teammate Mode" (v3.77, experimental) is undocumented in the capture — what behavior does it toggle, and does it relate to subagent delegation?
4. The checkpoint system snapshots "your workspace at each step" — what is the storage cost/dedup strategy for large repos, and how do checkpoints interact with the file Timeline?

---

## Relationships

- **PEERS** [[Synthesis — Cline SDK (@cline/sdk) — Open-Source Agent Runtime Extracted from Cline 2.0, Outperforms Claude Code on Terminal Bench 2.0 (2026-05-13)|Cline SDK synthesis]] — same product family; this page is the 2026-04-15 repository capture (pre-extraction baseline), that page is the 2026-05-13 SDK-extraction event
- **CORROBORATES** [[Synthesis — Agentic Coding Harness Landscape 2026 (Claude Code, Codex, OpenCode, Aider, Cline, Cursor, Gemini CLI, Continue, Crush, Goose)|Agentic Coding Harness Landscape 2026]] — primary-source repository evidence for the Cline row (capabilities, providers, extension surfaces)
- **BUILDS ON** [[Model — Claude Code]] — Cline is the architectural twin; this capture documents the twin's configuration surface (context manifest, skills, hooks, modes, checkpoints) first-hand
- **RELATES TO** [[Synthesis — Claude Code Hooks Reference — 26 Lifecycle Events, 4 Handler Types]] — Cline's 4-event hook contract (`cancel` + `contextModification`) is the open-source counterpart to Claude Code's 26-event surface
- **RELATES TO** [[Synthesis — Claude Code Skill Chaining (YouTube, 2026): Three Layers (Context Fork · File Handoff · ! Commands) Achieve 85% Less Context Burn — 51K → 5-8K Tokens|Claude Code Skill Chaining]] — the in-repo `.agents/skills/create-pull-request/SKILL.md` is a concrete skill-as-file artifact
- **RELATES TO** [[Harness Engineering]] — the system-prompt variant architecture (matchers, components, fallbacks, snapshot tests) is harness engineering applied to the prompt layer itself
- **RELATES TO** [[Model — Skills, Commands, and Hooks]] — adds Cline's shipped SKILL.md and hook-fixture taxonomy as cross-tool evidence for the three-layer context architecture

---

## Implementation Notes

Practical notes extracted from the capture for anyone wiring Cline into a stack:

- **Install**: `npm install cline` (SDK, Node.js 20+) or the VS Marketplace extension (`saoudrizwan.claude-dev`).
- **Auth without browser** (headless/CI): pre-configure keys with `cline auth -p anthropic -k … -m …` (writes `~/.cline/data/`); the SDK then skips `authenticate()`. Custom `clineDir` must match the CLI's `--config`.
- **Safe default**: no permission handler ⇒ all tool calls rejected. Wire `setPermissionHandler` explicitly; `allow_always` exists for commands/tools/MCP servers if a supervised auto-approve is desired.
- **Model switching**: `unstable_setSessionModel({ sessionId, modelId: "anthropic/claude-sonnet-4-20250514" })` — experimental, sets both plan and act modes; available model IDs come from the `newSession()` response.
- **Context injection**: `@url` / `@problems` / `@file` / `@folder` in chat; `.clinerules/*.md` imported through a 3-line CLAUDE.md manifest.
- **CI integration**: the shipped `cline-responder.yml` pattern (Node 20, global CLI install, isolated `CLINE_DIR`, provider API key in env) is the reference shape for issue-driven automation.

---

## Limitations Acknowledged in Source

1. The capture is a point-in-time snapshot (2026-04-15, extension v3.78.0); the SDK layering, benchmark story, and some features (Kanban defaults, Lazy Teammate Mode) evolved after capture — see the SDK synthesis for the 2026-05-13 state.
2. `docs/package-lock.json` occupies ~14,000 of the 21,920 raw lines — dependency-tree noise skipped by design in this synthesis (Layer 0).
3. Some deep-fetched files are test fixtures/READMEs of limited standalone value (e2e fixtures, hook fixture scripts, snapshot JSON); they are summarized, not exhaustively reproduced.
4. Vendor-claims (e.g. "outperforms" style positioning) are not asserted here — this page sticks to what the repository itself documents.