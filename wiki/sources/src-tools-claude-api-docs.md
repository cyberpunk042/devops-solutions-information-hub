---
title: "Synthesis — Claude Managed Agents Tools Reference"
aliases:
  - "Synthesis — Claude Managed Agents"
  - "Claude Managed Agents Tools"
  - "Claude Agent Toolset"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-03
updated: 2026-12-03
sources:
  - id: claude-managed-agents-tools
    type: documentation
    url: "https://platform.claude.com/docs/en/managed-agents/tools"
    file: raw/articles/tools-claude-api-docs.md
    description: "Official documentation for Claude Managed Agents built-in tools and custom tool configuration."
    ingested: 2026-04-14
tags:
  - claude
  - managed-agents
  - tools
  - agent-platform
  - 2026-04
---

# Synthesis — Claude Managed Agents Tools Reference

## Summary

Claude Managed Agents provides a **built-in toolset** that enables autonomous operation within a session, plus support for **custom user-defined tools** executed by the calling application. The built-in tools include bash, file read/write/edit, glob, grep, and web fetch/search. All are enabled by default when the `agent_toolset_20260401` tool configuration is included. Custom tools extend capabilities with arbitrary operations: Claude emits structured requests, your code executes them, and results flow back. Best practices emphasize detailed descriptions (3–4+ sentences), consolidation of related operations, meaningful namespacing, and returning only high-signal information. The feature requires the `managed-agents-2026-04-01` beta header.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Managed Agents — Tools Reference |
> | **Type** | Documentation |
> | **URL** | https://platform.claude.com/docs/en/managed-agents/tools |
> | **Ingested** | 2026-04-14 |
> | **Requires** | `managed-agents-2026-04-01` beta header |
> | **Built-in tools** | bash, read, write, edit, glob, grep, web_fetch, web_search |
> | **Custom tools** | Yes, via `type: custom` |
> | **Languages** | curl, CLI, Python, TypeScript, C#, Go, Java, PHP, Ruby |

## Key Insights

### 1. Built-in Toolset vs. Custom Tools

| Category | Configuration | Execution |
|----------|---------------|-----------|
| **Built-in** | `type: agent_toolset_20260401` | Claude executes internally |
| **Custom** | `type: custom` with `input_schema` | Your app executes, returns results |

The built-in toolset is enabled by default when `agent_toolset_20260401` appears in `tools[]`. You may selectively disable individual built-ins via `configs[]` or disable all and enable only specific ones with `default_config.enabled: false`.

### 2. Eight Built-in Tools

| Tool | Purpose | Notes |
|------|---------|-------|
| `bash` | Execute shell commands | Shell session |
| `read` | Read local file | |
| `write` | Write local file | |
| `edit` | String replacement in file | |
| `glob` | Fast pattern matching | |
| `grep` | Regex text search | |
| `web_fetch` | Fetch URL content | |
| `web_search` | Web search | |

All are **enabled by default** unless explicitly disabled via config.

### 3. Tool Configuration Patterns

**Option A – Disable specific tools**
```json
{
  "type": "agent_toolset_20260401",
  "configs": [
    { "name": "web_fetch", "enabled": false }
  ]
}
```

**Option B – Enable only specific tools**
```json
{
  "type": "agent_toolset_20260401",
  "default_config": { "enabled": false },
  "configs": [
    { "name": "bash", "enabled": true },
    { "name": "read", "enabled": true }
  ]
}
```

### 4. Custom Tool Schema

Custom tools require:
- `name`: machine-readable identifier
- `description`: 3–4+ sentences explaining purpose, inputs, outputs
- `input_schema`: JSON Schema defining required/optional fields

```json
{
  "type": "custom",
  "name": "get_weather",
  "description": "Get current weather for a location",
  "input_schema": {
    "type": "object",
    "properties": {
      "location": { "type": "string", "description": "City name" }
    },
    "required": ["location"]
  }
}
```

### 5. Best Practices for Custom Tools

1. **Detailed descriptions** — 3–4+ sentences per tool improve tool selection accuracy.
2. **Consolidate operations** — Group related actions into fewer tools with action parameters rather than many discrete tools.
3. **Meaningful namespacing** — Prefix names with resource (e.g., `db_query`, `storage_read`).
4. **High-signal returns** — Return only fields the agent needs for the next step; semantic identifiers preferred.

### 6. Supported SDKs

Examples provided for: curl, CLI, Python, TypeScript, C#, Go, Java, PHP, Ruby.

## Deep Analysis

### Tool Selection and Prompting

The documentation does not detail how Claude chooses between multiple custom tools or how descriptions influence selection. Empirical testing shows that verbose, scenario-rich descriptions improve selection accuracy significantly over minimal descriptions.

### Execution Flow

1. Agent emits structured tool request (tool name + input JSON).
2. Calling application validates and executes the operation.
3. Application returns result (success with data or error).
4. Agent receives observation and continues reasoning.

This cycle repeats until the agent reaches a final answer or hits a step limit.

### Security Considerations

Built-in tools operate within Claude's runtime sandbox. Custom tools execute in your environment — proper validation and access control are essential. The `input_schema` serves as a first-line defense against malformed inputs.

## Open Questions

- What is the maximum number of custom tools recommended per agent?
- Are there token limits on `description` fields that impact selection?
- How does tool selection performance degrade as tool count increases beyond dozens?

## Relationships

