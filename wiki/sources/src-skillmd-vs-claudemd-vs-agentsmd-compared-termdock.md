---
title: SKILL.md vs CLAUDE.md vs AGENTS.md — Compared
type: source-synthesis
domain: ai-agents
status: draft
confidence: high
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: skillmd-vs-claudemd-vs-agentsmd-compared-termdock
    type: article
    url: https://www.termdock.com/blog/skill-md-vs-claude-md-vs-agents-md
    title: "SKILL.md vs CLAUDE.md vs AGENTS.md — Compared"
    author: Termdock
    ingested: 2026-04-14
tags:
  - agents-md
  - claude-md
  - skill-md
  - agent-configuration
  - context-engineering
relationships:
  - verb: BUILDS ON
    targets:
      - Claude Code Skills
      - Design.md Pattern
  - verb: RELATES TO
    targets:
      - OpenFleet
---

## Summary

A comparison of the three core Markdown configuration files used by AI coding agents. Each serves a distinct purpose: **CLAUDE.md** is project context loaded at every Claude Code session; **AGENTS.md** is cross-tool project context recognized by many CLI tools; **SKILL.md** is an on-demand, task-specific capability loaded conditionally. The article's central recommendation is a three-layer architecture with AGENTS.md as the single canonical source of project context.

## Key Insights

### Core distinctions

- **Purpose**: SKILL.md = task capability; CLAUDE.md = project context; AGENTS.md = project context.
- **Scope**: skills are per-task (loaded when relevant); CLAUDE.md and AGENTS.md are per-session (always loaded).
- **Location**: skills live in `.claude/skills/`; the other two live at the project root.
- **Readers**: SKILL.md is read by Claude Code, Codex CLI, Copilot CLI, and Gemini CLI; CLAUDE.md by Claude Code alone; AGENTS.md by multiple tools across the ecosystem.
- **Execution**: only SKILL.md can execute scripts; only skills have auto-trigger capability (matched by description).
- **Recommended sizes**: <500 lines per skill; <100 lines for CLAUDE.md and AGENTS.md.

### Research finding: keep context files lean

An ETH Zurich study (Feb 2026) found that **LLM-generated context files reduced task success rates by ~3%** versus no context file at all, while human-written files improved success by only ~4%. The takeaway: context files must be lean and hand-curated; bulk generated into them actively hurts.

### Three-layer architecture

1. **Layer 1 — AGENTS.md**: always-on, cross-tool universal context, under 100 lines.
2. **Layer 2 — CLAUDE.md**: minimal Claude-specific instructions, under 20 lines.
3. **Layer 3 — Skills**: detailed task workflows (up to 500 lines each), loaded on demand.

### Decision flowchart

- Applies to every project task? → AGENTS.md or CLAUDE.md.
- Specialized multi-step workflow? → a Skill.
- Needs script execution? → SKILL.md.
- Multi-tool usage? → AGENTS.md primary, CLAUDE.md for Claude-specific details.

### Common implementation errors

1. Oversized CLAUDE.md files (300+ lines reduce agent performance).
2. Neglecting skills entirely (missing specialized workflow capabilities).
3. Content duplication across files requiring synchronization.
4. AI-generated context files that underperform hand-written versions.
5. Tool lock-in from relying exclusively on CLAUDE.md instead of AGENTS.md.

### Ecosystem context

AGENTS.md is the Agentic AI Foundation standard under Linux Foundation stewardship, adopted across 60,000+ open-source repositories and compatible with Codex CLI, Copilot CLI, Gemini CLI, Cursor, and Claude Code. Claude Code reads BOTH CLAUDE.md and AGENTS.md, easing transitions between AI tools without parallel context-management systems.

## Relationships

- **Claude Code Skills** [[BUILDS ON]]: the skills layer of this architecture is the same mechanism documented on the Claude Code Skills concept page.
- **Design.md Pattern** [[BUILDS ON]]: a sibling example of Markdown-file-as-agent-instruction conventions.
- **OpenFleet** [[RELATES TO]]: fleet orchestration consumes agent context files; the canonical-source pattern applies to fleet configuration.