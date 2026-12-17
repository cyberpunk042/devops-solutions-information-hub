---
title: "Mega Vision Directive — Wiki LLM Gateway and Structured Context (2026-04-12)"
type: source-synthesis
domain: cross-domain
status: active
confidence: high
created: 2026-04-12
updated: 2026-12-11
sources:
  - id: 2026-04-12-mega-vision-directive
    type: note
    url: "file://raw/notes/2026-04-12-mega-vision-directive.md"
    ingested: 2026-04-12
    description: "Operator directive outlining vision for Wiki LLM gateway tools, SDLC customization, and structured context as proto-programming."
tags:
  - directive
  - wiki-llm
  - gateway
  - sdlc
  - structured-context
  - proto-programming
related:
  - wiki/domains/methodology/methodology-standards.md
  - wiki/domains/context-engineering/structured-context-as-proto-programming.md
  - wiki/patterns/validation-matrix.md
---

## Summary

Operator directive (2026-04-12) outlining a "mega vision" for Wiki LLM infrastructure: Python-based gateway tools for internal/external operations, SDLC customization by project scale (POC→MVP→Staging→Production, 10k→15M codebases), three-tier SDLC chains (simplified, middle ground/default, full), agent participation in second-brain contribution, and structured context as proto-programming for AI behavior. Key insight: consistent structure across all injections (not just content) enables extractability, traceability, and AI coherence.

---

## Background

**Context**: After critique that current work was "10% finished" with only "5% research" and "50% work on that 5%," operator outlined vision for Wiki LLM gateway infrastructure and structured context practices.

**Key themes**: 
- Python gateway tools for internal operations (archive, move, update refs, backup, factory reset) + external API
- SDLC customization by project scale and phase
- Structured context as proto-programming for AI coherence
- Agent participation in second-brain contribution

---

## Key Requirements Extracted

### 1. Python Gateway Tools

**Internal operations** (for every project, including second-brain):
- Archive documents
- Move things between folders
- Update all references automatically
- Backup and factory reset with targeted folders or whole wiki
- Location mapping memory for automatic bridges when things move
- Always trace provenance of information sources

**External API** (for other projects → second-brain):
- Query everything about one stage or domain and stage
- Query list of stages for one domain or whole list
- Query required documents and artifacts per stage
- Query requirements from those artifacts/documents (expected contents)
- Query whole chain with all branches and leaves for one task type or all
- Query backlog status, logs, lessons in adapted ways
- Query config files visualized as markdown or yaml

**Interface requirements**:
- Same gateway serves human, AI agent, and MCP
- Human-readable manual + programmatic API
- Instructed that gateway exists as "gateway into information"
- Always trace where information comes from and how it connects

### 2. AI Agent Participation

Agents can WRITE to second-brain via gateway or manually:
- Leave remarks
- Contribute lessons or learnings
- Report things not in second-brain
- Report things that seem wrong in some situation

### 3. Operational Views

- Backlog status and content
- Logs status
- Lessons status
- Config file visualization (markdown or yaml per desired section/group)
- Easily get templates
- Tool documentation manuals in Wiki LLM (existing tools + new)

### 4. SDLC Rules and Structure

**Customization by project characteristics**:
- Type of project
- Size of repository
- Complexity
- Phases: POC → MVP → Staging → Production
- Codebase scale: 10k → 100k → 1M → 5M → 15M lines

**Scale impact**:
- Early development (POC, small codebase): flexible, shorter loops, fewer docs, major changes easy
- Late stage (Production, large codebase): more wrapping, more documents, processes required, traceability and security layers

**Three SDLC chains**:
- Simplified chain
- Middle ground chain (DEFAULT)
- Full chain

### 5. Structured Context as Proto-Programming

**Markdown as AI programming language**:
- Markdown offers proto-programming (AI does best)
- Consistent structure enables extractability
- Patterns emerge in AI context from structured inputs
- Custom field blocks + section structure = programmatic AI behavior

**The magic trick**:
- Consistent structure across ALL injections (not just content)
- Start/branching of tasks has consistent structure
- Extractable, trackable, AI remains "level headed"

### 6. Validation Matrix Reference

OpenFleet's `validation-matrix` has learnings but hasn't fully understood the structured context principle. OpenArms also hasn't fully grasped it yet.

---

## Key Insights

1. **Gateway tooling must serve three consumers**: human, AI, MCP — same interface, different access patterns
2. **Location mapping is non-negotiable**: when documents move, automatic bridge via memory mapping required
3. **Agent contribution is bidirectional**: agents can write to second-brain (lessons, corrections, additions)
4. **SDLC must be customizable by scale**: POC vs 15M lines need radically different rigor
5. **Three SDLC tiers exist**: simplified, middle ground (default), full chain
6. **Structured context is proto-programming**: consistency across all injections enables AI coherence
7. **Templates should exemplify rich usage**: not empty skeletons but examples of what good looks like
8. **OpenFleet/OpenArms gap**: both haven't fully grasped structured context principle yet

---

## Proposed Implementation Path

1. **Python gateway toolset** (internal operations + external API)
2. **Location mapping memory layer** (automatic bridges when documents move)
3. **Human + AI + MCP interface** (one gateway serving all three)
4. **Agent contribution flow** (gateway endpoint for agents to write to second-brain)
5. **SDLC customization system** (scale-aware defaults: POC→15M codebases)
6. **Structured context standards** (frontmatter, section, callout patterns)
7. **Template exemplars** (templates that ARE examples of rich usage)
8. **Tool documentation** (manuals in Wiki LLM for all tools)

---

## Relationships

* DERIVED_FROM: [[2026-04-12-mega-vision-directive]]
* BUILDS_ON: [[methodologystandards]] — SDLC customization by methodology
* BUILDS_ON: [[contextengineering]] — structured context as proto-programming
* RELATES_TO: [[validationmatrix]] — OpenFleet validation-matrix reference
* CONTAINS: [[gatewaytooling]] — Python gateway tools
* CONTAINS: [[locationmapping]] — automatic bridge memory layer
* CONTAINS: [[sdldcustomization]] — scale-aware SDLC defaults
* CONTAINS: [[agentcontribution]] — agents can write to second-brain
