---
title: "User Directive — 2026-04-08 — MCP Cost, Skills + CLI vs MCP, Design.md Concept"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: 2026-04-08-user-directive-mcp-cost-skills-design-md
    type: note
    url: "file://raw/notes/2026-04-08-user-directive-mcp-cost-skills-design-md.md"
    ingested: 2026-04-08
tags:
  - mcp
  - skills
  - cli
  - cost-analysis
  - design-md
  - operator-directive
related:
  - wiki/decisions/02_validated/methodology/methodology-framework-design-decisions.md
  - wiki/decisions/02_validated/methodology/mcp-vs-cli-tool-integration.md
---

# Synthesis: User Directive — 2026-04-08 — MCP Cost Discovery, Skills + CLI vs MCP, Design.md Concept

## Summary

The operator directive from 2026-04-08 delivers three critical insights that reshape the tool integration strategy:

1. **MCP Cost Discovery** — MCP is 12× more expensive and LESS accurate than CLI+Skills, making it unsuitable for individual tool calls
2. **Design.md Concept** — A new pattern for project-level design documentation to explore
3. **Self-Operability** — Operations should be executable via sub-agents and exposed as skills

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | MCP Cost, Skills + CLI vs MCP, Design.md Concept |
> | **Date** | 2026-04-08 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-08-user-directive-mcp-cost-skills-design-md.md` |
> | **Ingested** | 2026-04-08 |

## Key Insights

### 1. MCP Is 12× More Expensive, Less Accurate Than Skills + CLI

The directive states: *"mcp was so costly... in his example we are talking 12X more cost with less accuracy than skills + cli."*

This is a critical finding that flips the previous assumption that MCP is merely "slightly less efficient." Instead:
- **Cost delta:** 12× more expensive (not marginal)
- **Accuracy delta:** LOWER accuracy with MCP (not marginal)

This dramatically strengthens the existing wiki lesson "CLI Tools Beat MCP for Token Efficiency" and the decision page "MCP vs CLI for Tool Integration."

#### Implication

MCP is only suitable for:
- **Aggregated/grouped operations** — batch calls where the overhead is amortized
- **Not individual tool calls** — every individual MCP server add adds disproportionate cost

The operator directive concludes: *"don't mindlessly add them to the agents config but only the relevants and the rest is via skills and cli somehow."*

### 2. Design.md as a New Pattern

The directive introduces **Design.md** as a new concept to explore — a pattern for project-level design documentation, similar to CLAUDE.md but focused on design decisions and architecture.

#### Why Design.md Matters

- **CLAUDE.md** — agent instructions, operational guidance
- **Design.md** — architecture decisions, component relationships, tradeoffs, evolution history

This is a broader topic to ingest, explore, and retrieve — a knowledge domain in itself.

### 3. Self-Operability via Sub-Agents and Skills

The directive states: *"can you make things executable in sub-agents and everything doable with skills I guess?"*

This implies:
- The evolution pipeline and other operations should be self-executing
- Operators should be able to trigger operations without manual CLI/slash commands
- Skills should expose the full operational surface

This aligns with the "self-resuming system" quality gate — if human judgment is needed to restart the system, the system is incomplete.

## Deep Analysis

### The MCP Cost Discovery — Why It Changes Everything

Prior to this directive, the concern was token efficiency (MCP uses more tokens). This directive adds two new dimensions:

| Dimension | Prior Concern | New Finding |
|-----------|---------------|-------------|
| **Cost** | Slightly higher | 12× higher |
| **Accuracy** | Comparable | LOWER with MCP |

This transforms MCP from a "slightly less efficient option" to a "high-cost, low-quality option" — fundamentally changing the risk calculus.

### Skills + CLI vs MCP — When to Use Which

| Use Case | Recommended | Reason |
|----------|-------------|--------|
| Individual tool calls | Skills + CLI | 12× cheaper, higher accuracy |
| Aggregated/grouped operations | MCP | Cost amortization offsets overhead |
| Agent-to-agent communication | MCP | Native interface, no CLI wrapping |
| Real-time operator interaction | Skills + CLI | Lower latency, predictable cost |

### Design.md — The Missing Layer

The directive suggests a gap in the existing knowledge structure:

- **Raw material** → [[wiki/ingest]] → **Syntheses** → [[wiki/decisions]] → **Design decisions**
- **Missing**: **Design.md** — project-level architecture documentation

This is a new area to explore, similar to how the wiki explores methodology decisions but at a project granularity.

### Self-Operability — Quality Gate

The directive implies a quality gate: the system must be self-operable. This aligns with:

- **Self-resuming system** — any new session can resume without manual intervention
- **Sub-agent execution** — operations triggered automatically, not manually
- **Skill exposure** — all operations accessible via skills

## Implementation Requirements

### 1. MCP Server Selection Policy

- **Rule**: Only add MCP servers for aggregated/grouped operations
- **Rule**: Individual tool calls use Skills + CLI
- **Rule**: Evaluate new MCP servers for cost/accuracy tradeoff

### 2. Design.md Adoption

- **Pattern**: Create Design.md for new projects
- **Content**: Architecture decisions, component relationships, evolution history
- **Link**: Connect to wiki/decisions where appropriate

### 3. Self-Operability

- **Sub-agent triggers**: Operations triggered automatically (e.g., note added → ingestion)
- **Skill exposure**: All operations accessible via skills
- **Self-resuming**: No manual "where did we leave off?" intervention needed

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[mcp-vs-cli-tool-integration]] | This directive provides cost data that validates the CLI+Skills recommendation |
| [[methodology-framework-design-decisions]] | Design.md is a new pattern to explore within the methodology framework |
| [[continuous-evolution-loop]] | Self-operability is required for the continuous loop to function |

## See Also

- [[mcp-vs-cli-tool-integration]] — CLI+Skills recommendation with cost/accuracy data from this directive
- [[methodology-framework-design-decisions]] — Flexible methodology framework that could adopt Design.md
- [[continuous-evolution-loop]] — Self-operability requirement aligns with continuous loop quality gate

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
