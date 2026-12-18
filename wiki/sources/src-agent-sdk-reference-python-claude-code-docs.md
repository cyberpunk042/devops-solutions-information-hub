---
title: "Claude Agent SDK — Python Reference"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: agent-sdk-reference-python-claude-code-docs
    type: article
    title: "Claude Agent SDK — Python Reference"
    ingested: 2026-04-14
    file: raw/articles/agent-sdk-reference-python-claude-code-docs.md
    url: "https://code.claude.com/docs/en/agent-sdk/python"
    description: "Python SDK reference for Claude Agent SDK, covering core functions, session management, configuration options, and MCP server integration."
tags:
  - claude-agent-sdk
  - python-sdk
  - agent-sdk
  - mcp-server
  - session-management
  - permission-system
  - hook-events
relationships:
  - verb: is-documentation-for
    targets:
      - Claude Agent SDK
  - verb: relates-to
    targets:
      - MCP
      - Claude Code
---

# Claude Agent SDK — Python Reference

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Claude Agent SDK — Python Reference |
> | URL | https://code.claude.com/docs/en/agent-sdk/python |
> | File | raw/articles/agent-sdk-reference-python-claude-code-docs.md |
> | Ingested | 2026-04-14 |

## Summary

The Claude Agent SDK for Python provides a programmatic interface for building AI agents that integrate with Claude models. It offers two primary programming models:

1. **`query()`** — Stateless, one-off interactions that return an `AsyncIterator[Message]`
2. **`ClaudeSDKClient`** — Stateful session management for continuous conversations with support for interrupts, rewinds, and multiple turns

The SDK supports configurable tools via the `@tool()` decorator, custom MCP servers via `create_sdk_mcp_server()`, and comprehensive permission and hook systems for fine-grained control over agent behavior.

## Key Insights

### 1. Two Programming Models for Different Use Cases

The SDK provides two complementary approaches:

- **`query()`**: Stateless, stateless-per-call. Returns `AsyncIterator[Message]`. Best for one-off questions, independent tasks, fresh starts each time. No conversation history across calls.

- **`ClaudeSDKClient`**: Stateful session management. Maintains conversation context across multiple exchanges. Supports:
  - Interrupts (`interrupt()`)
  - File rewinds (`rewind_files()`)
  - Model switching per request (`set_model()`)
  - Task control (`stop_task()`)
  - MCP server management (`reconnect_mcp_server()`, `toggle_mcp_server()`)

Use `query()` for simple, isolated tasks. Use `ClaudeSDKClient` when you need multi-turn conversations or agent state persistence.

### 2. Flexible Tool Configuration and MCP Integration

The SDK decouples tool definition from execution:

- **`@tool()` decorator**: Type-safe tool registration with `name`, `description`, and `input_schema`
- **`create_sdk_mcp_server()`**: Creates an in-process MCP server for custom tools
- **MCP server configs**: Support for stdio (local process), SSE (Server-Sent Events), and HTTP transports

This separation allows agents to use pre-configured tools (via `tools` preset) or define custom tools dynamically.

### 3. Comprehensive Permission and Hook System

Fine-grained control over agent behavior:

- **Permission modes**: `"default"`, `"acceptEdits"`, `"plan"`, `"dontAsk"`, `"bypassPermissions"` control when the agent asks for user approval
- **Custom permission callback**: `can_use_tool` receives tool usage request and returns `PermissionResultAllow` or `PermissionResultDeny`
- **Hook events**: 10 event types (PreToolUse, PostToolUse, Stop, etc.) with pattern matching and timeouts enable observability and custom logic

### 4. Session Management and Message Types

The SDK provides robust session lifecycle management:

- **Session operations**: `list_sessions()`, `get_session_messages()`, `get_session_info()`, `rename_session()`, `tag_session()`
- **ResultMessage structure**: Includes `subtype`, `duration_ms`, `num_turns`, `total_cost_usd`, `result`, and `structured_output`
- **Content blocks**: TextBlock, ThinkingBlock, ToolUseBlock, ToolResultBlock for message composition

## Core Functions

### `query()`
Creates a new session for each interaction. Returns an `AsyncIterator[Message]` that yields messages as they arrive as they're produced by the model. Best for one-off questions and independent tasks.

### `@tool()` Decorator
Defines MCP tools with full type safety. Requires:
- `name`: Tool identifier
- `description`: Human-readable purpose
- `input_schema`: Type or JSON schema for input
- `annotations`: Optional metadata (e.g., tool categories)

### `create_sdk_mcp_server()`
Creates an in-process MCP server for custom tools. Configurable with server name, version, and a list of tools.

### Session Management Functions
Synchronous operations:
- `list_sessions()` — Enumerate all sessions
- `get_session_messages(session_id)` — Retrieve conversation history
- `get_session_info(session_id)` — Get session metadata
- `rename_session(session_id, new_name)` — Update display name
- `tag_session(session_id, tags)` — Add/remove tags

## ClaudeSDKClient Class

Stateful client that maintains conversation sessions across multiple exchanges:

| Method | Purpose |
|--------|---------|
| `connect(prompt=None)` | Initialize client, optionally with a prompt |
| `query(prompt, session_id="default")` | Send query to existing session |
| `receive_messages()` | Async iterator for incoming messages |
| `receive_response()` | Async iterator for assistant responses |
| `interrupt()` | Halt a long-running task |
| `set_permission_mode(mode)` | Change permission policy |
| `set_model(model)` | Override default model per request |
| `rewind_files(user_message_id)` | Remove uploaded files from session |
| `get_mcp_status()` | Check MCP server health |
| `reconnect_mcp_server(server_name)` | Restart disconnected server |
| `toggle_mcp_server(server_name, enabled)` | Enable/disable server |
| `stop_task(task_id)` | Cancel a specific task |
| `disconnect()` | Clean shutdown |

**Context manager support:** `async with ClaudeSDKClient() as client:`

### Session Reuse: `query()` vs `ClaudeSDKClient`

| Feature | `query()` | `ClaudeSDKClient` |
|---------|-----------|-------------------|
| Session | New each call | Reused across calls |
| Conversation | Single exchange | Multi-turn |
| Interrupts | Not available | Available |
| Continue Chat | No | Yes |

## ClaudeAgentOptions Configuration

Key configuration fields:

| Field | Type | Description |
|-------|------|-------------|
| `tools` | Tool config or preset | Tool configuration |
| `allowed_tools` | List[str] | Auto-approve tool list |
| `system_prompt` | str or preset | Custom prompt or preset |
| `mcp_servers` | List[MCP config] | MCP server definitions |
| `permission_mode` | string | "default", "acceptEdits", "plan", "dontAsk", "bypassPermissions" |
| `model` | string | Claude model to use (sonnet/opus/haiku) |
| `max_turns` | int | Turn limit |
| `max_budget_usd` | float | Cost cap |
| `can_use_tool` | Callable | Custom permission callback |
| `hooks` | List[HookMatcher] | Event hooks (PreToolUse, PostToolUse, Stop, etc.) |
| `agents` | Dict[str, AgentDefinition] | Named agent definitions |
| `thinking` | string | "adaptive", "enabled", "disabled" |
| `effort` | string | "low", "medium", "high", "max" |
| `setting_sources` | List[string] | ["user", "project", "local"] |
| `sandbox` | dict | Sandbox settings |
| `plugins` | List[Plugin config] | Plugin configurations |

## Message Types

Message variants:
- `UserMessage` — User input
- `AssistantMessage` — Assistant response
- `SystemMessage` — System-level events
- `ResultMessage` — Operation results
- `StreamEvent` — Streaming events
- `RateLimitEvent` — Rate limit exceeded

### ResultMessage Structure
```python
@dataclass
class ResultMessage:
    subtype: str              # "success", "error", etc.
    duration_ms: int
    is_error: bool
    num_turns: int
    session_id: str
    total_cost_usd: float | None
    result: str | None
    structured_output: Any = None
```

## Content Block Types

`ContentBlock` variants:
- `TextBlock` — Text content
- `ThinkingBlock` —Thinking trace
- `ToolUseBlock` — Tool invocation
- `ToolResultBlock` — Tool execution result

## Permission System

`PermissionMode` options:
- `"default"` — Ask for permission before tool use
- `"acceptEdits"` — Auto-approve edits, ask for other tools
- `"plan"` — Plan mode (no tool execution)
- `"dontAsk"` — Auto-approve all
- `"bypassPermissions"` — Full bypass (developer mode)

Custom permission handler via `can_use_tool` callback returns:
- `PermissionResultAllow(updated_input)` — Grant with optional modifications
- `PermissionResultDeny(message, interrupt)` — Deny with optional interrupt

## Hook Events

HookEvent types (used with `HookMatcher` pattern + callback + timeout):
- `PreToolUse` — Before tool invocation
- `PostToolUse` — After successful tool execution
- `PostToolUseFailure` — After tool failure
- `UserPromptSubmit` — User prompt received
- `Stop` — Task stopped
- `SubagentStop` — Sub-agent stopped
- `PreCompact` — Before context compaction
- `Notification` — General notification
- `SubagentStart` — Sub-agent started
- `PermissionRequest` — Permission requested

## AgentDefinition

```python
@dataclass
class AgentDefinition:
    description: str
    prompt: str
    tools: list[str] | None = None
    model: Literal["sonnet", "opus", "haiku", "inherit"] | None = None
    skills: list[str] | None = None
    memory: Literal["user", "project", "local"] | None = None
    mcpServers: list[str | dict] | None = None
```

## MCP Server Configs

| Config Type | Transport | Description |
|-------------|-----------|-------------|
| `McpStdioServerConfig` | stdio | Local process via stdin/stdout |
| `McpSSEServerConfig` | SSE | Server-Sent Events endpoint |
| `McpHttpServerConfig` | HTTP | HTTP endpoint with headers |

## ThinkingConfig Modes

- `adaptive` — Model decides when to enable extended thinking
- `enabled` — Always think with configurable `budget_tokens`
- `disabled` — No extended thinking

## Error Types

| Error | Description |
|-------|-------------|
| `ClaudeSDKError` | Base exception class |
| `CLINotFoundError` | CLI executable not found |
| `CLIConnectionError` | CLI connection failed |
| `ProcessError` | Process execution error |
| `CLIJSONDecodeError` | Malformed JSON response |

## Relationships

- **Claude Agent SDK** [[IS DOCUMENTATION FOR]]: This page documents the Python SDK for the Claude Agent SDK
- **MCP** [[RELATES TO]]: SDK supports MCP servers via `create_sdk_mcp_server()` and MCP server configs
- **Claude Code** [[RELATES TO]]: SDK integrates with Claude Code for agent tool usage
