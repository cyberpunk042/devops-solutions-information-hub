---
title: "Cut AI token usage by 96%? Here's how AWS Strands Agents does it."
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: cut-ai-token-usage-by-96-here039s-how-aws-strands-agents-does-it-the-new-stack
    type: article
    url: "https://thenewstack.io/strands-agents-tool-design/"
    file: raw/articles/cut-ai-token-usage-by-96-here039s-how-aws-strands-agents-does-it-the-new-stack.md
    description: "AWS developer advocate Morgan Willis demonstrates how Strands Agents cut token usage by 96% via intent-based tools, remote MCP servers, and semantic search."
    author: Frederic Lardinois
    published: 2026-04-29
    ingested: 2026-05-06
tags:
  - aws-strands-agents
  - token-efficiency
  - intent-based-tools
  - mcp
  - tool-design
---

# Synthesis — Cut AI token usage by 96%? Here's how AWS Strands Agents does it.

## Summary

AWS developer advocate Morgan Willis demonstrated how Strands Agents reduced agent token usage by 96% (from ~52,000 to ~2,000) using three key tool-design iterations:

1. **Direct API-to-tool mapping** — Each API endpoint exposed as a separate tool. The agent needed five chained calls and burned ~52,000 tokens to answer a simple invoice query.

2. **Intent-based tools** — Tools wrapped around outcomes rather than data operations. Same query, one tool call, ~2,000 tokens.

3. **Remote MCP server + semantic search** — Tools hosted on a remote [[MCP]] server via [[AWS Agent Core Gateway]], with semantic search filtering the tool catalog. Only relevant tools were sent per query, halving token usage again compared to loading the full set of 16.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Cut AI token usage by 96%? Here's how AWS Strands Agents does it. |
> | URL | `https://thenewstack.io/strands-agents-tool-design/` |
> | Type | Article |
> | Date | Published 2026-04-29, ingested 2026-05-06 |
> | Key claim | Narrowly scoped agents and intent-aligned tools dramatically improve token efficiency in agentic workflows. |

## Key Insights

**1. Intent-based tools versus API-native tools.**  
Wrapping multiple API calls into a single intent-based tool reduces wrong-tool selection and improves reasoning. Willis notes: *"The fewer tools that you expose to your agent, the less likely it is to call the wrong one."*

**2. Remote MCP servers enable intelligent tool filtering.**  
Moving tools to a remote [[MCP]] server and enabling semantic search lets the agent receive only the tools relevant to each query. This cuts token usage roughly in half compared to loading the entire 16-tool catalog.

**3. Narrowly scoped agents outperform general-purpose ones.**  
When context efficiency, speed, and accuracy matter, narrowly defined agents designed for a small set of tasks consistently beat agents that try to do everything.

## Tool design principles

- Fewer, intent-aligned tools reduce cognitive load on the agent and minimize mis-dispatch.
- Tools should be aligned to tasks, not raw data operations.
- As tool catalogs grow, *which* tools an agent sees matters as much as *what* the tools are.

## Relationships

- [[Strands Agents]]
- [[AWS Agent Core Gateway]]
- [[Model Context Protocol|MCP]]
- [[Agent tool design]]
- [[Intent-based tools]]
- [[Token efficiency]]
