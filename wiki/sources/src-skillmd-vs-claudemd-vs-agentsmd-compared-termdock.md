---
title: "Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md — Three-Layer Context Architecture — Termdock"
aliases:
  - "Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md"
  - "SKILL.md vs CLAUDE.md vs AGENTS.md"
type: source-synthesis
domain: ai-agents
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: termdock-skillmd-vs-claude-md-vs-agents-md
    type: article
    url: https://www.termdock.com/blog/skill-md-vs-claude-md-vs-agents-md
    file: raw/articles/skillmd-vs-claudemd-vs-agentsmd-compared-termdock.md
    title: "SKILL.md vs CLAUDE.md vs AGENTS.md — Compared"
    authors: "Termdock"
    published: 2026-04-14
    ingested: 2026-04-14
tags: [agent-context, multi-tool-ecosystem, claude-code, codex-cli, copilot-cli, gemini-cli, agentic-ai-foundation]
---

# Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md — Three-Layer Context Architecture

## Summary

Termdock's Apr 2026 guide clarifies three distinct markdown files that serve complementary purposes in AI agent configuration: **CLAUDE.md** (Claude-specific project context, always loaded), **AGENTS.md** (cross-tool universal context, always loaded), and **SKILL.md** (on-demand task-specific capabilities, loaded conditionally). The guide documents a three-layer architecture where AGENTS.md serves as the canonical source, CLAUDE.md remains minimal and references AGENTS.md, and Skills provide detailed workflows loaded only when relevant. This architecture balances token efficiency (conditional loading) with consistent context across tools. The synthesis also includes ETH Zurich research showing AI-generated context files reduce task success by ~3% compared to no context, while human-written files improve success by only 4% — underscoring the need for lean, well-crafted context files.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | SKILL.md vs CLAUDE.md vs AGENTS.md — Compared |
> | **Author** | Termdock |
> | **Publisher** | termdock.com blog |
> | **URL** | https://www.termdock.com/blog/skill-md-vs-claude-md-vs-agents-md |
> | **Published** | 2026-04-14 |
> | **Type** | Instructional guide |
> | **Ingested** | 2026-04-14 |

## Key Insights

### 1. Three-Layer Context Architecture

The guide establishes a clear division of responsibilities:

| Layer | File | Scope | Load Timing | Can Execute |
|-------|------|-------|-------------|-------------|
| **1. Universal** | AGENTS.md | Per-session, cross-tool | Always active | No |
| **2. Tool-Specific** | CLAUDE.md | Per-session, Claude only | Always active | No |
| **3. Task-Specific** | SKILL.md | Per-task, on-demand | Loaded conditionally | Yes |

**Core principle**: Keep each layer lean and focused. AGENTS.md should be <100 lines, CLAUDE.md <20 lines, SKILL.md <500 lines per skill.

### 2. ETH Zurich Research Finding

A Feb 2026 study found:
- **AI-generated context files reduced task success rates by ~3%** compared to no context file
- **Human-written files improved success by only 4%**

This underscores the importance of human curation and keeping context files minimal rather than relying on AI to generate dense documentation.

### 3. AGENTS.md as Canonical Source

The guide recommends:
- Maintain AGENTS.md as the single source of truth for project context
- CLAUDE.md should remain minimal and reference AGENTS.md
- Use AGENTS.md when using multiple AI tools (Codex CLI, Copilot CLI, Gemini CLI, Claude Code)

Claude Code reads BOTH CLAUDE.md and AGENTS.md, enabling teams to transition between tools without duplicating context management.

### 4. Three-Layer Architecture Implementation

```
Layer 1 (AGENTS.md): Always-on, cross-tool universal context (< 100 lines)
  ↓
Layer 2 (CLAUDE.md): Minimal Claude-specific instructions (< 20 lines)
  ↓
Layer 3 (SKILL.md): Detailed task workflows (< 500 lines each, loaded on demand)
```

**SKILL.md characteristics**:
- Located in `.claude/skills/`
- Can execute scripts (unlike CLAUDE.md/AGENTS.md)
- Auto-triggered by description matching
- Standard format recognized by multiple tools (Claude Code, Codex CLI, Copilot CLI, Gemini CLI, Cursor)

### 5. Common Implementation Errors

The guide identifies five frequent mistakes:

1. **Oversized CLAUDE.md files** — 300+ lines reduce agent performance
2. **Neglecting skills entirely** — missing specialized workflow capabilities
3. **Content duplication** across multiple files requiring synchronization
4. **AI-generated context files** that underperform hand-written versions
5. **Tool lock-in** from relying exclusively on CLAUDE.md instead of AGENTS.md

### 6. Decision Flowchart

```
Does it apply to every project task?
  ├─ YES → AGENTS.md or CLAUDE.md
  └─ NO → Is it a specialized multi-step workflow?
          ├─ YES → SKILL.md (especially if it needs script execution)
          └─ NO → Not context material
```

**Multi-tool usage rule**: Use AGENTS.md as primary, CLAUDE.md only for Claude-specific details.

## Deep Analysis

### Tool Ecosystem Compatibility

The guide notes that AGENTS.md has been adopted across **60,000+ open-source repositories** under Linux Foundation stewardship as the Agentic AI Foundation standard. This adoption level makes it a de facto cross-tool convention.

**Compatible tools** (per the source):
- Codex CLI
- Copilot CLI
- Gemini CLI
- Cursor
- Claude Code

### Working Example: Database Migration Skill

The guide provides a concrete example of a SKILL.md format:
- YAML frontmatter with `name` and `description` fields
- Structured workflow instructions
- Clear success/failure criteria

This example demonstrates how skills provide more detail than CLAUDE.md/AGENTS.md while remaining focused and executable.

### Tradeoff: Token Efficiency vs. Context Consistency

The three-layer architecture solves a tension:
- **CLAUDE.md/AGENTS.md**: Always loaded → consistent context but higher token cost
- **SKILL.md**: Conditionally loaded → lower token cost but requires careful trigger design

The optimal approach uses all three layers in concert:
1. AGENTS.md: Universal constants (project overview, architecture, conventions)
2. CLAUDE.md: Claude-specific hooks (minimal, references AGENTS.md)
3. SKILL.md: Task workflows (loaded only when triggered by description match)

## Open Questions

- Has the 3% performance penalty for AI-generated context files been empirically replicated across different model families (not just the ETH Zurich study)?
- How does the three-layer architecture scale to projects with 50+ skills? Does conditional loading remain effective?
- What metrics determine whether a workflow belongs in AGENTS.md vs a SKILL.md? The guide provides a flowchart but lacks quantitative thresholds.
- How do teams manage the synchronization overhead when a change in AGENTS.md requires updating CLAUDE.md references?

## Relationships

- **ENABLES** [[multi-tool-ecosystem]] — Provides the framework for consistent context across multiple AI tools
- **SOURCES** [[agent-context-management]] — Core guidance for structuring AI agent configuration
- **RELATED** [[claude-code]] — Shows how CLAUDE.md integrates with the broader context system
- **RELATED** [[agentic-ai-foundation]] — AGENTS.md is standardized under this Linux Foundation initiative
- **ENHANCED_BY** [[right-process-for-right-context-the-goldilocks-imperative]] — The three-layer approach embodies the Goldilocks principle: lean context, loaded appropriately

## Key Takeaways

1. **Layer separation is critical** — Each layer serves a distinct purpose and must remain focused
2. **AGENTS.md is canonical** — When using multiple tools, it should be the primary source
3. **Human curation beats AI generation** — The ETH Zurich study shows AI-generated context underperforms human-written versions
4. **Lean files are essential** — Oversized CLAUDE.md (>300 lines) degrades performance
5. **Skills enable execution** — Only SKILL.md can run scripts; use them for multi-step workflows
6. **Cross-tool compatibility matters** — AGENTS.md has 60K+ repo adoption as a standard
