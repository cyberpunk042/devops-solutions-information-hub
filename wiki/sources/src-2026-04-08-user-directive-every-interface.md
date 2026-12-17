---
title: "User Directive — 2026-04-08 — Every Interface, Every Level"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: 2026-04-08-user-directive-every-interface
    type: note
    url: "file://raw/notes/2026-04-08-user-directive-every-interface.md"
    ingested: 2026-04-08
tags:
  - interface-design
  - documentation
  - multi-modal
  - accessibility
---

# Synthesis: User Directive — 2026-04-08 — Every Interface, Every Level

## Summary

On 2026-04-08, the operator established a core interface-design principle: every operation must be accessible from EVERY interface and DOCUMENTED at every level. This eliminates siloed functionality and ensures consistent access patterns across CLI, skills, slash commands, and MCP tools.

The directive has two equal requirements:
1. **Universal accessibility**: Operations must be available via all interface channels
2. **Universal documentation**: Each operation must be documented at every interface level

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Every Interface, Every Level |
> | **Date** | 2026-04-08 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-08-user-directive-every-interface.md` |
> | **Ingested** | 2026-12-10 |

## Interface Accessibility Matrix

Every operation must be reachable through these four channels:

| Interface | Access Pattern | Example |
|-----------|----------------|---------|
| **CLI** | Command-line execution | `python3 -m tools.pipeline chain continue` |
| **Skill** | Agent-readable skill definition | Claude Code reads the skill and knows how to resume |
| **Slash** | Conversation trigger | `/continue` in a conversation triggers the resume flow |
| **MCP** | External tool integration | `wiki_continue` tool callable from any MCP client |

## Documentation Levels

Each operation must have documentation at these five levels:

| Level | Purpose | Example |
|-------|---------|---------|
| **CLAUDE.md** | Agent-level reference | How the agent interprets the operation |
| **Skills** | Conversation context | Skill definitions Claude Code can execute |
| **CLI help** | Terminal documentation | `--help` output and man pages |
| **MCP tools** | External client integration | Tool descriptions for MCP clients |
| **SESSION artifact** | Cross-session continuity | State preservation and resume triggers |

## Key Insights

- **Interface parity**: No operation should exist at only one interface level — missing access = broken UX
- **Documentation symmetry**: Documentation must mirror accessibility — if it's accessible, it's documented
- **Cross-channel consistency**: Same operation, same semantics, different surface — no divergence
- **Self-service design**: Each channel can function independently, yet they harmonize when combined

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[continuity]] | Cross-session state preservation and resume |
| [[ingestion-queue]] | Priority-based ordering of ingestion candidates |
| [[integration-vision]] | The overarching strategy for sourcing and integration |
| [[continuous-evolution-loop]] | The principle of steady, incremental progress driven by identified need |

## See Also

- [[ingestion-queue]] — Priority-based ordering of ingestion candidates
- [[ecosystem-connections]] — How external references are linked and cross-referenced
- [[integration-vision]] — The overarching strategy for sourcing and integration

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
