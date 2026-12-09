---
title: "Source — Claude Code Hooks Reference — Full Research"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: code-claude-com-docs-en-hooks
    type: documentation
    url: https://code.claude.com/docs/en/hooks
    author: Anthropic
    note: Official documentation — Anthropic-authored
tags:
  - claude-code
  - hooks
  - lifecycle-events
  - agent-extensions
  - tool-calls
  - subagents
  - mcp
  - prompt-engineering
---

# Source — Claude Code Hooks Reference — Full Research

## Summary

Claude Code hooks are a 26-event lifecycle extension mechanism that allows operators to intercept and influence agent behavior at specific points in the request lifecycle. Hooks support four handler types (command, http, prompt, agent) and provide capabilities including blocking actions, modifying tool inputs, injecting context, controlling MCP tools, setting environment variables, and running asynchronous command handlers. The system supports rich composition via matchers, MCP tool matching, per-event matchers, conditional `if` filters, deduplication, and hierarchical scope resolution (user → project → local → plugins → policies). Confidence is high because this is official documentation from Anthropic.

## Key Insights

1. **26 lifecycle events cover the full request lifecycle.** Events span from session startup (`SessionStart`) through user prompts (`UserPromptSubmit`), instruction loading (`InstructionsLoaded`), tool use (`PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PermissionRequest`, `PermissionDenied`), subagent lifecycle (`SubagentStart`, `SubagentStop`), task lifecycle (`TaskCreated`, `TaskCompleted`), termination (`Stop`, `StopFailure`), and idle/refresh events (`TeammateIdle`, `ConfigChange`, `CwdChanged`, `FileChanged`, `WorktreeCreate`, `WorktreeRemove`, `PreCompact`, `PostCompact`, `Elicitation`, `ElicitationResult`, `SessionEnd`).

2. **Four handler types offer different integration patterns.** `command` handlers run shell scripts with JSON input on stdin; `http` handlers POST to an endpoint; `prompt` handlers run a single-turn LLM evaluation; `agent` handlers invoke a subagent with tool access. The `agent` type is unique in granting full tool access, making it the most powerful but also the riskiest.

3. **Block actions are constrained to critical lifecycle points.** Only `PreToolUse`, `PermissionRequest`, `UserPromptSubmit`, `Stop`, `TaskCreated`, `TaskCompleted`, and `ConfigChange` can block execution (exit code 2 or JSON decision: `block`). This prevents arbitrary interference with non-critical events while preserving guardrails at key decision points.

4. **Context injection and environment control are distinct capabilities.** Context injection (`SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `SubagentStart`) adds JSON to the agent's working context without altering the environment. Environment variable control (`SessionStart`, `CwdChanged`, `FileChanged`) writes to a named file (`CLAUDE_ENV_FILE`) that the agent reads as its environment, enabling persistent state across hooks.

5. **Reverse hook patterns prevent completion rather than gate initiation.** The `Stop` hook fires when Claude finishes responding — it can BLOCK the stop, forcing continuation. The `TeammateIdle` hook fires when an agent teammate is idle — it can prevent the idle state, keeping the agent working. These are "reverse" because they extend work rather than starting it.

6. **Composition is built on matchers and filters.** Handlers can use exact string matchers, pipe-separated lists, or JavaScript regex patterns. MCP tool matching follows the `mcp__server__tool` naming convention. The `if` filter supports bash-style syntax (e.g., `Bash(rm *)`) and Claude Code's `Edit(*.ts)` pattern. Identical handlers run only once (deduplication). Scope hierarchy (user → project → local → plugins → policies) ensures predictable override ordering.

7. **MCP tool integration enables dynamic server control.** The `Elicitation` and `ElicitationResult` events allow hooks to influence MCP tool selection dynamically — for example, to inject context before an MCP server is invoked or to modify the result before it reaches the agent.

## Deep Analysis

### Event Categories

Events can be grouped by functional role:

- **Session management:** `SessionStart`, `SessionEnd`, `PreCompact`, `PostCompact`
- **User interaction:** `UserPromptSubmit`, `InstructionsLoaded`, `Elicitation`, `ElicitationResult`
- **Tool lifecycle:** `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PostToolUseFailure`, `PermissionDenied`
- **Task lifecycle:** `TaskCreated`, `TaskCompleted`
- **Agent lifecycle:** `SubagentStart`, `SubagentStop`, `TeammateIdle`
- **Environment change:** `ConfigChange`, `CwdChanged`, `FileChanged`, `WorktreeCreate`, `WorktreeRemove`
- **Termination:** `Stop`, `StopFailure`

### Handler Type Characteristics

| Type | Invocation | stdin/stdout | Network | Risk |
|---|---|---|---|---|
| `command` | Shell script | JSON on stdin | Optional (subprocess) | Low |
| `http` | HTTP POST | JSON body | Required (localhost or remote) | Medium |
| `prompt` | Single-turn LLM | JSON in, string out | Internal (LLM API) | Medium |
| `agent` | Subagent invocation | Full tool access | Internal (agent system) | High |

The `command` type is stateless and easiest to debug; the `http` type enables external tooling integration; the `prompt` type allows lightweight LLM evaluation without spawning a subagent; the `agent` type is the only one with full tool access.

### Blockable Events and Decision Protocol

The seven blockable events share a decision protocol:

- **Exit code 2** (shell scripts): Immediate termination
- **JSON decision: `block`**: Structured response with optional message

Example (shell script):
```bash
#!/bin/bash
# Read JSON on stdin
input=$(cat)
# Decision: block or allow
echo '{"decision": "block"}'
exit 2
```

Example (HTTP handler response):
```json
{
  "decision": "block",
  "message": "User prompt rejected: contains prohibited content"
}
```

### Scope Hierarchy and Precedence

Handlers are resolved in this order (later overrides earlier):

1. **User settings** (global per-operator): `~/.claude/hooks.json`
2. **Project settings** (per repository): `.claude/hooks.json`
3. **Local settings** (per directory): `.claude/hooks.json`
4. **Plugins** (installed Claude Code plugins)
5. **Policies** (organizational policy layer)

Each level can define handlers for any of the 26 events. When multiple handlers target the same event, the system deduplicates identical handler definitions but merges distinct ones.

### Match Engine

The match engine supports:

- **Exact string match:** `"matcher": "claude-code"`
- **Pipe-separated list:** `"matcher": "claude-code|cline"`
- **JavaScript regex:** `"matcher": "/^claude-.*/"`

MCP tools are matched by the pattern `mcp__server__tool`. For example, `mcp__filesystem__read` matches the filesystem server's `read` tool.

### `if` Filter Syntax

Filters support:

- **Bash-style:** `Bash(rm *)` — matches when the command matches the glob
- **Claude Code path:** `Edit(*.ts)` — matches when the edit target matches the pattern
- **JSON path:** `$.event == "PreToolUse"` — JSONPath-style conditions

Filters are evaluated before handler execution; if any filter returns false, the handler is skipped.

### Async Execution

Only `command` handlers support async execution via `"async": true`. When async is enabled, the handler runs in the background and does not block the agent. This is useful for logging, metrics, or notifications that don't need to influence the current cycle.

Example:
```json
{
  "event": "PostToolUse",
  "type": "command",
  "command": "/usr/local/bin/hook-logger.sh",
  "async": true
}
```

### Reverse Hook Patterns in Practice

The `Stop` and `TeammateIdle` hooks invert the typical "start → execute → finish" model:

- **Stop hook:** Fires after Claude has finished responding. If the hook blocks, Claude continues (e.g., to generate a follow-up or take another turn). This enables infinite loops or extended conversations triggered by a single user prompt.

- **TeammateIdle hook:** Fires when a subagent teammate enters an idle state. If the hook blocks, the agent continues working instead of waiting for user input. This keeps long-running agents active.

These patterns are powerful but must be used carefully to avoid infinite loops or unintended resource consumption.

### Security and Audit Considerations

- **Permissions:** Hooks can block `PermissionRequest` events, allowing operators to enforce fine-grained tool use policies without modifying Claude Code's default permissions.
- **Environment isolation:** Hook handlers run in their own process context; environment variables written via `CLAUDE_ENV_FILE` are read by the agent at the next lifecycle event, not during the hook execution itself.
- **Audit trail:** Every hook invocation (success, skip, block, error) can be logged by the handler, providing a full audit trail of agent behavior modifications.

## Open Questions

- How does the hook system interact with Claude Code's multi-agent team composition? Are there events specific to team coordination?
- What is the performance overhead of a fully populated hook set (26 events × 4 handler types)? Is there a measurable latency increase per request?
- Can hooks modify the agent's system prompt or core instructions, or are they limited to runtime context and environment?
- Are there hook events for tool invocation failures that occur after the `PostToolUseFailure` event (e.g., retry exhaustion)?

## Relationships

- RELATES TO: [[model-claude-code|Model — Claude Code]]
- RELATES TO: [[subagent-architecture|Subagent Architecture]]
- RELATES TO: [[structured-context-is-proto-programming-for-ai-agents|Structured Context Is Proto-Programming for AI Agents]]
- RELATES TO: [[agent-failure-taxonomy|Agent Failure Taxonomy]]
- RELATES TO: [[mcp-tool-integration|Model — MCP Tool Integration]]

## Backlinks

[[model-claude-code|Model — Claude Code]]
[[Subagent Architecture]]
[[structured-context-is-proto-programming-for-ai-agents|Structured Context Is Proto-Programming for AI Agents]]
[[Agent Failure Taxonomy]]
[[Model — MCP Tool Integration]]
[[src-axtonliuaxton-obsidian-visual-skills|Source — Obsidian Visual Skills Pack — Claude Code Canvas/Excalidraw/Mermaid Generator]]
