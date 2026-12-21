---
title: "Synthesis — Design.md Pattern Research Notes (Google Stitch 9-Section Spec & Markdown-as-AI-Configuration)"
aliases:
  - "Design.md Pattern Research"
  - "Synthesis — Design.md Pattern Research"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-design-md-research
    type: article
    url: https://github.com/VoltAgent/awesome-design-md
    file: raw/articles/design-md-pattern-research.md
    title: "Design.md Pattern — Research Notes (compiled 2026-04-08)"
    description: "Compiled research notes on the DESIGN.md pattern: origins at Google Stitch (Google Labs), the canonical 9-section document structure, how Stitch feeds a DESIGN.md to Gemini as binding constraints, the ecosystem of 58 captured design systems, and the broader markdown-as-AI-configuration trend with CLAUDE.md and AGENTS.md."
    ingested: 2026-04-08
tags:
  - design-md
  - design-system
  - google-stitch
  - awesome-design-md
  - markdown-config
  - ui-consistency
  - agents-md
  - claude-md
  - source-synthesis
relationships:
  - verb: documents
    targets:
      - Design.md Pattern
  - verb: relates to
    targets:
      - Synthesis — awesome-design-md — 58 Design Systems for AI Agents
      - Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md — Three-Layer Agent Context Architecture
      - Infrastructure as Code Patterns
---

# Synthesis — Design.md Pattern Research Notes

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Design.md Pattern — Research Notes (internal compilation) |
> | Compiled | 2026-04-08 |
> | Underlying sources | GitHub VoltAgent/awesome-design-md, MindStudio blog, Google Stitch blog |
> | Type | Research-notes compilation (secondary synthesis of primary sources) |
> | Concept page | [[Design.md Pattern\|design-md-pattern]] (this synthesis is its dedicated source page) |

## Summary

These are the foundational research notes that seeded the vault's Design.md Pattern concept. They define DESIGN.md as a plain-text design-system document, introduced by Google Stitch (Google Labs), that AI coding agents read to generate visually consistent UI without specialized design tools or exports. The notes capture the canonical 9-section structure, the mechanism by which Stitch treats the file as binding constraints passed alongside every prompt to Gemini, the surrounding ecosystem (58 design systems in the VoltAgent/awesome-design-md repository, companion preview files, and the consuming tools), and the relationship of DESIGN.md to CLAUDE.md and AGENTS.md. Their closing insight is the one the vault has carried forward: project-root markdown files are becoming persistent AI configuration, with CLAUDE.md first, DESIGN.md extending the pattern to visual design, and AGENTS.md extending it to build processes.

## Key Insights

> [!tip] The core claim
>
> The broader pattern is not "a design file format" but **project-root markdown files as persistent AI context**. CLAUDE.md was first (agent behavior), DESIGN.md extends it to visual design, AGENTS.md extends it to build processes. The ecosystem is converging on "markdown as AI configuration."

### The 9-section DESIGN.md structure (per awesome-design-md)

> [!abstract] Canonical sections
>
> 1. **Visual Theme & Atmosphere** — design philosophy and mood
> 2. **Color Palette & Roles** — semantic colors with hex values and functional purposes
> 3. **Typography Rules** — font families and complete type hierarchy
> 4. **Component Stylings** — button, card, input, and navigation specs with states
> 5. **Layout Principles** — spacing scales, grids, whitespace approaches
> 6. **Depth & Elevation** — shadow systems and surface hierarchies
> 7. **Do's and Don'ts** — design guardrails and anti-patterns
> 8. **Responsive Behavior** — breakpoints, touch targets, collapse strategies
> 9. **Agent Prompt Guide** — quick color references and ready-to-use prompts

The list is a specification skeleton: each section converts one dimension of a design system into text an agent can consume as constraints. Sections 1–6 describe the system; sections 7–9 enforce and operationalize it (guardrails plus a prompt-ready usage layer).

### How Google Stitch uses it — constraint injection, not suggestion

When a prompt is submitted to Stitch, the service passes **the prompt plus the full design.md** to Gemini, and the model treats the design file as binding constraints. This is the mechanism insight behind the pattern: DESIGN.md is not documentation a human skims — it is context the model is expected to obey, which is why the format invests in explicit hex values, named roles, and explicit don'ts rather than prose mood-boarding.

### The ecosystem around the format

- **58 DESIGN.md files** in the VoltAgent/awesome-design-md repository (Claude, Stripe, Vercel, Linear, Figma, Spotify, Tesla, and others) — drop one into a project and agents build matching UI.
- **Companion division of labor**: AGENTS.md (how to build) vs DESIGN.md (how it should look).
- **Preview artifacts**: `preview.html` and `preview-dark.html` visual catalogs, allowing human verification of the captured design system.
- **Consuming tools**: Google Stitch, Claude Code, Cursor, Gemini CLI, Antigravity — the markdown format is the interoperability layer; any tool that reads markdown can use it.

### Relationship to CLAUDE.md and AGENTS.md

The notes position the three files as complementary, non-overlapping context dimensions:

| File | Answers | Read by |
|------|---------|---------|
| CLAUDE.md | Project instructions for coding-agent **behavior** | Claude Code at session start |
| DESIGN.md | **Visual design system** for UI consistency | Design-aware agents (Stitch, Cursor, Claude Code) |
| AGENTS.md | **Build instructions** — how to construct, not how it looks | Cross-tool CLI agents |

Together they give an AI agent complete project context without stuffing everything into a single file. This triad later became the vault's three-layer agent-context architecture (see [[Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md — Three-Layer Agent Context Architecture|the SKILL.md/CLAUDE.md/AGENTS.md synthesis]]).

## Deep Analysis

### Why this compilation matters

This raw note is a **secondary synthesis** — a research-notes distillation of three primary sources (the awesome-design-md repo, the MindStudio blog post on Stitch's design.md, and the Google Stitch blog). It is the oldest DESIGN.md material in the vault (compiled 2026-04-08) and is cited as a source by both the [[Design.md Pattern|Design.md Pattern]] concept page and [[Infrastructure as Code Patterns|Infrastructure as Code Patterns]]. Later ingests (the full awesome-design-md repository capture and the 312-line Claude DESIGN.md example) supplied the Layer-1 empirical evidence — actual design files — that this notes page could only describe. The division of labor in the vault is now: this page = the pattern's definition and rationale; the awesome-design-md syntheses = the corpus evidence; the concept page = the integrated, living synthesis.

### Constraint-based generation as the design principle

The most portable idea in the notes is that a markdown file passed as *binding context* changes generation behavior more than any fine-tuning would for a bounded domain. Stitch's mechanism — prompt + full design.md → Gemini, file treated as constraints — generalizes: any generation task can be steered by an explicit, structured, project-root specification file that the tool concatenates into the prompt. That generalization is exactly what the vault observed independently with CLAUDE.md (behavior) and AGENTS.md (build), and it is why DESIGN.md files are classified in this vault as IaC-style machine specifications rather than documentation.

### Limitations of the notes themselves

The notes predate the vault's depth-verification lesson (`Never Synthesize from Descriptions Alone`): they describe the format but contain no full instance of one. That gap was closed by the subsequent ingests of the awesome-design-md repository and the Claude DESIGN.md artifact, and it is why the concept page carries the detailed section-by-section anatomy while this page stays the definitional source. The notes also do not quantify token cost — a concern the concept page addresses by cross-referencing context-management knowledge (a full DESIGN.md can run ~1,000–3,000 tokens as always-loaded context).

## Open Questions

> [!question] Does the 9-section structure hold as a stable standard, or is it already diverging?
>
> The notes record the structure as canonical per awesome-design-md, but newer entrants (e.g., Anthropic's Claude Design productizing design systems at platform level, per [[src-claude-design-anthropic-labs-2026-04|the Claude Design synthesis]]) suggest the format may evolve beyond hand-written 9-section files. (Requires: tracking of design-md ecosystem changes over time.)

## Relationships

- **DOES-ON** [[Design.md Pattern|Design.md Pattern]] — this page is the dedicated source synthesis for the concept
- **SOURCES-EVIDENCE FOR** [[Infrastructure as Code Patterns|Infrastructure as Code Patterns]] (markdown files as machine-executable specifications)
- **RELATES TO** [[Synthesis — awesome-design-md — 58 Design Systems for AI Agents|Synthesis — awesome-design-md — 58 Design Systems]] (the corpus-level ingest of the same ecosystem)
- **RELATES TO** [[Synthesis — SKILL.md vs CLAUDE.md vs AGENTS.md — Three-Layer Agent Context Architecture|SKILL.md vs CLAUDE.md vs AGENTS.md]] (the three-file context triad this notes page helped originate)

## Backlinks

[[src-2026-04-08-user-directive-mcp-cost-skills-design-md|Synthesis — Operator Directive (2026-04-08): MCP Cost Analysis (12x Costlier, Less Accurate Than Skills+CLI) + Design.md Exploration + Sub-Agent/Skill Operability]]
