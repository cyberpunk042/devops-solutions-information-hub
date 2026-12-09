---
title: "Synthesis — Claude Agent SDK Python Reference"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: agent-sdk-python-reference
    type: documentation
    url: "https://code.claude.com/docs/en/agent-sdk/python"
    file: raw/articles/agent-sdk-reference-python-claude-code-docs.md
    description: "Claude Agent SDK Python Reference documentation — core functions, ClaudeSDKClient class, ClaudeAgentOptions configuration, session management, hooks, and agent definitions."
    author: Anthropic
    published: 2026-04-14
    ingested: 2026-04-14
tags:
  - claude-agent-sdk
  - python-sdk
  - agent-sdk
  - anthropic
  - agent-orchestration
  - mcp
  - hooks
  - permissions
  - session-management
  - tool-use
---

# Synthesis — Claude Agent SDK Python Reference

## Summary

The Claude Agent SDK (`claude-agent-sdk` Python package) is the official interface for embedding Claude-powered agents into applications. It exposes two interaction patterns — stateless `query()` for one-off tasks and stateful `ClaudeSDKClient` for continuous conversations — backed by comprehensive configuration via `ClaudeAgentOptions`. The SDK manages agent sessions, tools, permissions, hooks, thinking/effort quality knobs, named sub-agents, and MCP server integration. This synthesis documents the complete programmatic surface available to harness engineers.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Claude Agent SDK Python Reference |
> | URL | `https://code.claude.com/docs/en/agent-sdk/python` |
> | Type | Official Anthropic documentation |
> | Date | Ingested 2026-04-14 |
> | Key claim | Two interaction patterns serve fundamentally different use cases: stateless `query()` for pipelines, stateful `ClaudeSDKClient` for long sessions |

## Key Insights

**1. Stateless `query()` versus stateful `ClaudeSDKClient` — architectural decision point.**

`query()` creates a new session per call and returns an `AsyncIterator[Message]`. It is appropriate for one-off agent tasks where state continuity is neither needed nor wanted — pipeline stages, CI jobs, or independent queries. `ClaudeSDKClient` maintains a conversation session across multiple exchanges, supports interrupts, file rewinding, and live MCP server management. Choosing between them is the first architectural decision — conflating them creates either resource leaks (sessions left open) or context loss (session closed too early).

**2. `ClaudeAgentOptions` is the entire programmatic configuration surface in one object.**

The options object has twelve distinct concern areas: `tools`, `allowed_tools`, `system_prompt`, `mcp_servers`, `permission_mode`, `model`, `max_turns`, `max_budget_usd`, `can_use_tool`, `hooks`, `agents`, `thinking`, `effort`, `setting_sources`, `sandbox`, and `plugins`. This single object is the complete contract between the harness and the agent runtime. Understanding each field and its interaction effects is the central competency of harness engineering.

**3. The eight built-in Managed Agents tools are identical to what Claude Code uses internally.**

`bash`, `read`, `write`, `edit`, `glob`, `grep`, `web_fetch`, `web_search` — these are the same tools exposed to Claude Code's internal execution engine and to this wiki's pipeline tooling. The SDK-side `@tool` decorator and `create_sdk_mcp_server()` function allow custom tools to appear in the same namespace, making the tool surface extensible to any Python function.

**4. The permission system is a five-mode spectrum from fully supervised to fully autonomous.**

`default` — standard approval flow. `acceptEdits` — auto-approve file edits only. `plan` — plan before acting. `dontAsk` — auto-approve all `allowed_tools`. `bypassPermissions` — unrestricted. The `can_use_tool` callback is a sixth escape hatch: a Python function called before every tool execution, returning `PermissionResultAllow` (optionally with mutated input) or `PermissionResultDeny` (with interrupt signal).

**5. Ten hook event types map directly onto the agent execution lifecycle.**

`PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `UserPromptSubmit`, `Stop`, `SubagentStop`, `PreCompact`, `Notification`, `SubagentStart`, `PermissionRequest`. These are instrumentation points on the agent's complete execution cycle. `PreCompact` is particularly notable: it fires before context is trimmed, allowing the harness to inject a summary or checkpoint before memory is lost.

**6. `AgentDefinition` enables named sub-agents with isolated capability profiles.**

The `agents` field in `ClaudeAgentOptions` accepts a dict of `AgentDefinition` objects, each specifying `description`, `prompt`, `tools`, `model` (sonnet/opus/haiku/inherit), `skills`, `memory` scope, and `mcpServers`. This enables multi-agent topologies entirely within a single SDK session — a coordinator agent can delegate to a specialized sub-agent with a smaller tool set and a cheaper model.

**7. `effort` and `thinking` are orthogonal quality knobs with cost implications.**

`effort` (`low`/`medium`/`high`/`max`) controls how hard the model tries within its token budget. `thinking` (`adaptive`/`enabled`/`disabled`) controls whether extended chain-of-thought reasoning is activated. These fields belong in harness configuration, not ad-hoc prompt modification.

**8. Session lifecycle management is explicit and type-safe.**

`ClaudeSDKClient` is a context manager (`async with ClaudeSDKClient() as client:`) that maintains the subprocess connection. `.reconnect_mcp_server()` and `.toggle_mcp_server()` allow runtime MCP reconfiguration without restarting the agent. The `ResultMessage` terminal event contains `total_cost_usd` and `num_turns` for observability and cost accounting.

## Deep Analysis

### Interaction Patterns — query() vs ClaudeSDKClient

| Feature | `query()` | `ClaudeSDKClient` |
|---------|-----------|-------------------|
| Session lifecycle | New session per call | Reuses same session |
| Conversation memory | Single exchange | Accumulates across exchanges |
| Interrupt support | No | Yes — `.interrupt()` |
| Continue a chat | No | Yes — `.query()` again |
| File rewind | No | Yes — `.rewind_files()` |
| MCP runtime control | No | Yes — toggle/reconnect servers |
| Async iterator | Yes — via `async for` | Yes — via `.receive_messages()` |
| Use case | Pipelines, one-shot CI | IDE integration, long sessions |

`query()` accepts either a plain `str` prompt or an `AsyncIterable[dict]` for streaming multi-part prompts. This makes it suitable for pipeline stages where the prompt is constructed dynamically from earlier outputs.

### ClaudeAgentOptions — Full Configuration Surface

| Field | Description |
|-------|-------------|
| `tools` | Tool configuration or preset |
| `allowed_tools` | Auto-approve list |
| `system_prompt` | Custom or preset system prompt |
| `mcp_servers` | MCP server configs |
| `permission_mode` | `default`, `acceptEdits`, `plan`, `dontAsk`, `bypassPermissions` |
| `model` | `sonnet`, `opus`, `haiku`, or `inherit` |
| `max_turns` | Circuit breaker on runaway agent loops |
| `max_budget_usd` | Hard cost cap per session |
| `can_use_tool` | Dynamic per-tool Python callback |
| `hooks` | Event hooks (`PreToolUse`, `PostToolUse`, etc.) |
| `agents` | Named `AgentDefinition` objects |
| `thinking` | `adaptive`, `enabled`, `disabled` |
| `effort` | `low`, `medium`, `high`, `max` |
| `setting_sources` | `["user", "project", "local"]` |
| `sandbox` | Sandbox execution settings |
| `plugins` | Plugin configurations |

### Built-in Toolset

The eight built-in Managed Agents tools (`agent_toolset_20260401`):

| Tool | Operation |
|------|-----------|
| `bash` | Execute bash commands in a shell session |
| `read` | Read a file from the local filesystem |
| `write` | Write a file to the local filesystem |
| `edit` | Perform string replacement in a file |
| `glob` | Fast file pattern matching |
| `grep` | Text search using regex patterns |
| `web_fetch` | Fetch content from a URL |
| `web_search` | Search the web for information |

Selective configuration uses a `default_config.enabled: false` plus an explicit list pattern to create whitelisted-only toolsets.

### Custom Tool Contract

1. **Declaration at agent creation time** — `type: custom`, `name`, `description` (3-4+ sentences recommended), `input_schema` (JSON Schema object)
2. **Claude emits structured `ToolUseBlock`** — contains `tool_name` and `input` dict validated against the declared schema
3. **Application executes the operation** — any Python function, external API call, database query
4. **Application returns `ToolResultBlock`** — success or error, serialized content

Best practices:
- Extremely detailed descriptions increase tool selection accuracy more than any other factor
- Consolidate related operations into one tool with an `action` parameter
- Namespace by resource (`db_query`, `storage_read`, `cache_invalidate`)
- Return only high-signal data

### Hook System — Ten Lifecycle Events

| Event | Fires when | Harness use case |
|-------|------------|------------------|
| `PreToolUse` | Before any tool is executed | Audit logging, dry-run mode, input validation |
| `PostToolUse` | After successful tool execution | Result caching, metrics, follow-up actions |
| `PostToolUseFailure` | After tool execution fails | Error escalation, retry logic, alerting |
| `UserPromptSubmit` | When user submits a prompt | Input sanitization, rate limiting |
| `Stop` | When agent session stops normally | Cleanup, result persistence, cost reporting |
| `SubagentStart` | When a named sub-agent is invoked | Sub-agent telemetry, capability audit |
| `SubagentStop` | When a named sub-agent completes | Sub-agent result aggregation |
| `PreCompact` | Before context window is compacted | Checkpoint injection, summary generation |
| `Notification` | When agent emits a notification | User-facing alerting, monitoring integration |
| `PermissionRequest` | When agent requests a permission | Escalation routing, approval workflows |

Hooks are defined via `HookMatcher` objects with three fields: `matcher` (pattern to match tool name or event type), `callback` (Python async function), and `timeout` (max execution time).

### AgentDefinition — Named Sub-Agents

```python
@dataclass
class AgentDefinition:
    description: str          # Human-readable purpose statement
    prompt: str               # System prompt for this sub-agent
    tools: list[str] | None   # Tool whitelist (subset of parent's tools)
    model: Literal["sonnet", "opus", "haiku", "inherit"] | None
    skills: list[str] | None  # Skill file references
    memory: Literal["user", "project", "local"] | None
    mcpServers: list[str | dict] | None  # MCP servers scoped to sub-agent
```

Named agents create a hierarchical capability model within a single SDK session.

### MCP Server Configuration Options

| Config Type | Transport | Use case |
|-------------|-----------|----------|
| `McpStdioServerConfig` | Local process | In-process tools, local binaries |
| `McpSSEServerConfig` | Server-Sent Events | Remote server, streaming required |
| `McpHttpServerConfig` | HTTP | Remote server, request-response sufficient |

All three share `url` or `command`/`args` fields plus optional `headers` dict for auth.

## Open Questions

- What is the versioning strategy for `agent_toolset_20260401`? Will a `20261001` toolset appear, and what migration path exists?
- How does `setting_sources: ["user", "project", "local"]` interact with `ClaudeAgentOptions` when both specify conflicting values for the same field?
- What is the maximum number of named `AgentDefinition` objects supported per session before context overhead becomes prohibitive?
- How does `PreCompact` interact with structured output requirements?
- Is `bypassPermissions` mode available in API-hosted Managed Agents sessions, or is it SDK-only?

## Relationships

- **PROVIDES** [[claude-agent-sdk|Claude Agent SDK]] — The official programmatic interface for embedding Claude agents
- **RELATES TO** [[anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]]
- **RELATES TO** [[anthropic-effective-harnesses-long-running-agents|Synthesis — Anthropic — Effective Harnesses for Long-Running Agents]]
- **RELATES TO** [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
- **RELATES TO** [[model-claude-code|Model — Claude Code]]
- **FEEDS INTO** [[harness-engineering-is-the-dominant-performance-lever|Harness Engineering Is the Dominant Performance Lever]]

## Backlinks

[[claude-agent-sdk|Claude Agent SDK]]
[[anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]]
[[anthropic-effective-harnesses-long-running-agents|Synthesis — Anthropic — Effective Harnesses for Long-Running Agents]]
[[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
[[model-claude-code|Model — Claude Code]]
[[harness-engineering-is-the-dominant-performance-lever|Harness Engineering Is the Dominant Performance Lever]]
