---
title: 'Skills as the primary AICP extension pattern (over MCP-everywhere or hooks-only)'
type: source-synthesis
domain: backend-ai-platform-python
layer: 6
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
- id: src-skills-as-primary-extension-pattern
  file: raw/articles/from-aicp/decisions/01_drafts/skills-as-primary-extension-pattern.md
  type: raw
  description: AICP decision synthesis source
tags:
- decision
- skills
- extension
- mcp
- architecture
- aicp
- backend-ai-platform-python
- transferable
- pattern
---

# Skills as the primary AICP extension pattern (over MCP-everywhere or hooks-only)

## Summary

AICP exposes capability through three mechanisms: 78 conditional **skills** (`.claude/skills/`) loaded just-in-time per task, 11 always-available **MCP tools** (`aicp/mcp/server.py`) for cross-conversation programmatic access, and **guardrails** (`aicp/guardrails/`) that enforce permission modes structurally. Skills are the primary extension pattern; MCP is reserved for capabilities that need programmatic access from external clients (fleet agents, other projects); guardrails are reserved for fail-closed enforcement that must survive any reasoning. This split is correct because: skills load conditionally (no per-message context cost), MCP tools load eagerly (justified only for external interop), and guardrails are deterministic (instructions can be reasoned around). Mixing the patterns — exposing every skill as MCP, or putting domain knowledge in guardrails — defeats each pattern's purpose.

## Ingested source

[[raw/articles/from-aicp/decisions/01_drafts/skills-as-primary-extension-pattern.md]]

## Synthesis notes

This page synthesizes the AICP decision document on extension architecture. Key synthesis points:

- **Conditional loading** is the only way 78 capabilities fit in a context window. Skills load only when triggered; CLAUDE.md loads every message and must be <200 lines.
- **MCP for external interop** pays for its eager-load cost (11 tools). The 67 project-internal capabilities don't justify the schema overhead (12x cost differential measured between CLI+skills and MCP-everywhere).
- **Guardrails complement skills** with fail-closed enforcement. Skills teach (60% compliance), guardrails enforce (98% compliance) — three-layer defense per Quality Standards.
- **78 skills** is large but in the same order of magnitude as OpenArms (50+ skills). The boilerplate problem (47% identical generic Process boilerplate per 2026-04-17 audit) is a quality-bar issue, not a pattern flaw.

## Key Insights

- **Conditional loading** is the only way 78 capabilities fit in a context window
- **MCP for external interop** pays for its eager-load cost (11 tools); 67 project-internal capabilities don't justify schema overhead
- **Guardrails complement skills** with fail-closed enforcement (skills: 60%, guardrails: 98% compliance)
- **78 skills** is large but in same order of magnitude as OpenArms (50+ skills); boilerplate is a quality-bar issue, not pattern flaw

## Relationships

- BUILDS ON: [[model-claude-code]] (Claude Code agent model)

## See also

- [[src-localai-over-ollama-vllm-for-multi-model-orchestration.md]]
- [[src-4-tier-router-with-profiles-over-hardcoded-routing.md]]
- [[src-profile-as-coordination-bundle.md]]
- [[src-single-active-backend-with-lru-eviction.md]]
- [[src-three-permission-modes-think-edit-act.md]]
- [[src-aicp-active-state-mechanism-for-hooks.md]]
- [[src-asymmetric-kv-cache-quantization-q4-keys-q2-values.md]]
- [[src-pretooluse-hooks-layered-approach.md]]
- [[src-qwen3-8b-as-main-reasoning-model.md]]
- [[src-per-backend-circuit-breaker-with-failover-chain.md]]
- [[src-per-day-jsonl-dlq-with-retry-budget.md]]

## Backlinks

[[model-claude-code|model-claude-code]]
