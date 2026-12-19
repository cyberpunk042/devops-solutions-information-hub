---
title: "Synthesis — Claude Managed Agents: Tools Reference (Built-in Toolset, Custom Tools, and Tool-Design Best Practices)"
aliases:
  - "Synthesis — Managed Agents Tools Reference"
  - "Claude Managed Agents — Built-in and Custom Tools"
type: source-synthesis
domain: tools-integration
status: synthesized
confidence: high
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: tools-claude-api-docs-managed-agents
    type: article
    title: "Managed Agents — Tools Reference (Claude Docs)"
    file: raw/articles/tools-claude-api-docs.md
    url: "https://platform.claude.com/docs/en/managed-agents/tools"
    ingested: 2026-04-14
tags:
  - claude-managed-agents
  - agent-toolset
  - custom-tools
  - built-in-tools
  - tool-design
  - anthropic
  - tools-integration
  - agent-runtime
---

# Synthesis — Claude Managed Agents: Tools Reference

## Summary

This source is the official Claude documentation page for **Managed Agents tools** (ingested 2026-04-14): the reference for how tools are exposed to a Claude agent running inside a Managed Agents session. It documents the eight **built-in tools** (`bash`, `read`, `write`, `edit`, `glob`, `grep`, `web_fetch`, `web_search`) shipped in the `agent_toolset_20260401` toolset, how to enable/disable individual tools or invert the toolset to allow-list mode, and how to extend an agent with **custom tools** — user-defined JSON-schema tools whose execution happens in the caller's application, with results fed back to the model. It closes with four tool-design best practices (detailed descriptions, consolidated operations, namespacing, high-signal returns) and notes examples exist in nine languages.

> [!info] Reference Card
> **Source:** https://platform.claude.com/docs/en/managed-agents/tools
> **Raw file:** `raw/articles/tools-claude-api-docs.md` (99 lines, ingested 2026-04-14)
> **Product:** Claude Managed Agents (requires the `managed-agents-2026-04-01` beta header)
> **Toolset type:** `agent_toolset_20260401` (built-ins) + `custom` (application-executed tools)
> **Example model:** `claude-sonnet-4-6`

## Built-in Tools

All eight built-ins are enabled by default when the toolset is included:

| Tool | Name | Description |
|------|------|-------------|
| Bash | `bash` | Execute bash commands in a shell session |
| Read | `read` | Read a file from the local filesystem |
| Write | `write` | Write a file to the local filesystem |
| Edit | `edit` | Perform string replacement in a file |
| Glob | `glob` | Fast file pattern matching using glob patterns |
| Grep | `grep` | Text search using regex patterns |
| Web fetch | `web_fetch` | Fetch content from a URL |
| Web search | `web_search` | Search the web for information |

The set is a coding-agent-shaped toolset: six local file/shell primitives plus two web primitives. There is no built-in browser/computer-use tool at this API surface.

## Configuring the Toolset

Two configuration modes, both via `configs` entries on the toolset:

> [!tip] Disable-one vs allow-list
> To turn off a single built-in, set `{"name": "web_fetch", "enabled": false}` in `configs`. To run an allow-list, set `default_config.enabled: false` on the toolset and then enable only the specific tools you want (`bash`, `read`, …). The allow-list pattern is the right control for least-privilege agents — e.g. a read-only research agent that must never touch the shell.

## Custom Tools

Custom tools extend the agent with capabilities the platform does not provide. The contract is a structured-request loop: **Claude emits a structured tool request; your application code executes the operation; the result flows back into the session.** A custom tool is declared with `type: "custom"`, a `name`, a natural-language `description`, and an `input_schema` (JSON Schema — e.g. a `get_weather` tool with a required `location` string). They coexist with the built-in toolset in the same `tools` array.

## Tool-Design Best Practices

The docs give four explicit recommendations for custom tools:

1. **Provide extremely detailed descriptions** — 3–4+ sentences per tool; more context improves the model's tool selection.
2. **Consolidate related operations** — group actions into fewer tools with action parameters instead of many narrow tools.
3. **Use meaningful namespacing** — prefix names with the resource (`db_query`, `storage_read`).
4. **Return only high-signal information** — semantic identifiers and only the fields the model needs for its next step.

> [!warning] Custom-tool execution is your responsibility
> Built-in tools run inside the managed session; custom tools run in *your* application. Anything the custom tool does — side effects, permissions, error handling, timeouts — is on the caller's side of the boundary. The docs specify the request/result contract but nothing about sandboxing or retry semantics, so those must be designed by the integrator.

## Key Insights

> [!tip] Description length is the primary tool-selection lever
> The strongest claim in the doc is prose-level, not schema-level: 3–4+ sentence descriptions materially improve which tool Claude picks. Tool-description engineering belongs with prompt engineering in a Managed Agents deployment.

The `agent_toolset_20260401` naming mirrors the `managed-agents-2026-04-01` beta header — the toolset is versioned in lockstep with the API, so tool-surface changes arrive as new dated toolset types rather than mutable behavior.

Examples for the whole surface ship in nine languages (curl, CLI, Python, TypeScript, C#, Go, Java, PHP, Ruby), signalling that Managed Agents targets heterogeneous backends, not just the Python/TypeScript SDK crowd.

## Relationships

BUILDS ON [[src-claude-managed-agents-dreaming-outcomes-multiagent-2026-05|Synthesis — Claude Managed Agents Update (2026-05-07): Dreaming, Outcomes, Multiagent Orchestration]] — that synthesis covers the capability layer added on top of the platform; this reference covers the foundational tool surface (built-in toolset + custom tools) every managed agent starts from.

COMPLEMENTS [[src-agent-sdk-reference-python-claude-code-docs|Claude Agent SDK — Python Reference]] — the Agent SDK is the library-level programmatic surface for running agents; Managed Agents is the hosted session surface, and this page documents its tool configuration model.

RELATES TO [[src-cline-sdk-open-source-agent-runtime-2026-05-13|Synthesis — Cline SDK: Open-Source Agent Runtime]] — contrast point: Cline SDK ships the same class of file/shell/web tools as an open, vendor-independent runtime, while Managed Agents packages them as a hosted, versioned toolset with application-executed custom tools.
