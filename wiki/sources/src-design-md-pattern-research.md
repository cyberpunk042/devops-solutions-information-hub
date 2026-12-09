---
title: "Synthesis: Design.md Pattern — Google Stitch's Markdown-Based UI Design System"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: medium
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: design-md-pattern-research
    type: article
    url: "https://github.com/VoltAgent/awesome-design-md"
    title: "Design.md Pattern — Research Notes"
    file: raw/articles/design-md-pattern-research.md
    description: "Compilation of Design.md pattern documentation, showcasing how AI agents read markdown-based design specifications for consistent UI generation."
    compiled: 2026-04-08
    sources: GitHub VoltAgent/awesome-design-md, MindStudio blog, Google Stitch blog
tags:
  [
    design-md,
    google-stitch,
    ai-ui-generation,
    markdown-as-iac,
    design-system,
    prompt-engineering,
    ui-consistency,
    tooling-pattern,
    2026,
    source-synthesis,
  ]
---

# Synthesis: Design.md Pattern — Google Stitch's Markdown-Based UI Design System

## Summary

Google Stitch introduced **DESIGN.md** — a plain-text design system specification that AI agents read to generate pixel-perfect UI consistent with human design guidelines. Unlike specialized design tools, DESIGN.md uses markdown format, enabling developers to communicate visual design requirements to AI coding assistants without exporting or converting specifications. The pattern extends the "markdown as AI configuration" ecosystem: CLAUDE.md (agent behavior), AGENTS.md (cross-tool context), and now DESIGN.md (visual design). When you submit a prompt to Stitch, it passes your prompt PLUS the full DESIGN.md as context to Gemini, treating the design file as binding constraints rather than suggestions.

---

## Key Insights

- **9-section structure for complete visual specification**: The DESIGN.md format defines exactly nine sections that cover the full design surface: Visual Theme & Atmosphere, Color Palette & Roles, Typography Rules, Component Stylings, Layout Principles, Depth & Elevation, Do's and Don'ts, Responsive Behavior, and Agent Prompt Guide (quick color references). This structure ensures no critical visual aspect is omitted.

- **Google Stitch uses DESIGN.md as binding constraints**: When you submit a prompt to Stitch, it passes your prompt PLUS the full DESIGN.md as context to Gemini. The model treats the design file as binding constraints rather than guidelines, enabling pixel-perfect UI generation that matches human design specifications.

- **Ecosystem convergence on markdown-as-AI-configuration**: The pattern is not isolated — it's part of a broader ecosystem where project-root markdown files serve as persistent AI context. CLAUDE.md was first (agent behavior), DESIGN.md extends it to visual design, AGENTS.md extends it to build processes. The ecosystem is converging on "markdown as AI configuration" across four dimensions: behavior, look, build, and cross-tool identity.

- **58 production DESIGN.md files in the wild**: The VoltAgent/awesome-design-md repository contains 58 DESIGN.md files extracted from production projects — Claude, Stripe, Vercel, Linear, Figma, Spotify, Tesla, and others. This demonstrates that the pattern works at scale and for complex applications, not just prototypes.

- **Companion file ecosystem**: DESIGN.md is one of four complementary markdown files in the modern AI development ecosystem:
  - **CLAUDE.md** = project instructions for coding agent *behavior*
  - **DESIGN.md** = visual design system for UI *consistency*
  - **AGENTS.md** = build instructions (how to *construct*, not how it looks)
  - **SOUL.md** = persona/tone guidelines (how the agent *sounds*)

- **Preview files enable visual cataloging**: Each DESIGN.md ecosystem includes `preview.html` and `preview-dark.html` — visual catalogs that render the design specifications as actual HTML. This allows designers and developers to verify that the markdown specifications produce the intended visual output before feeding them to AI agents.

- **Multi-tool support with consistent results**: The DESIGN.md pattern works across multiple AI tools — Google Stitch, Claude Code, Cursor, Gemini CLI, and Antigravity. This cross-tool compatibility means teams can standardize on markdown-based design specifications without tool lock-in.

---

## Deep Analysis

### The Design.md File Structure

The 9-section DESIGN.md structure provides a complete visual specification:

#### 1. Visual Theme & Atmosphere
Design philosophy and mood — the high-level aesthetic direction. This sets the tone for all subsequent decisions.

#### 2. Color Palette & Roles
Semantic colors with hex values and functional purposes (primary, secondary, success, error, warning, info). Unlike raw hex values, these are named by their function.

#### 3. Typography Rules
Font families and complete type hierarchy (headings, body, monospace, sizes, weights, line heights). This ensures consistent text rendering across the application.

#### 4. Component Stylings
Button, card, input, and navigation specifications with all states (default, hover, active, disabled, focus, error). Each component defines its complete visual behavior.

#### 5. Layout Principles
Spacing scales, grids, whitespace approaches, and alignment rules. This defines the structural grammar of the interface.

#### 6. Depth & Elevation
Shadow systems and surface hierarchies — how layers stack and cast shadows. This creates visual depth and hierarchy.

#### 7. Do's and Don'ts
Design guardrails and anti-patterns — explicit rules about what to do and what to avoid. This prevents common UI mistakes.

#### 8. Responsive Behavior
Breakpoints, touch targets, collapse strategies, and mobile-specific adjustments. This ensures the design works across all device sizes.

#### 9. Agent Prompt Guide
Quick color references and ready-to-use prompts that the AI can copy-paste. This reduces token overhead during generation.

### How DESIGN.md Differs from Traditional Design Systems

Traditional design systems (Figma, Sketch, Storybook) are visual tools that require manual export or conversion for AI consumption. DESIGN.md skips this step entirely — the specification *is* the source of truth in markdown format.

Key differences:
- **No export step**: AI agents read the markdown directly
- **Human-readable and writable**: No specialized tools required
- **Version control friendly**: Plain text integrates with git workflows
- **Tool-agnostic**: Works across Google Stitch, Claude Code, Cursor, Gemini CLI

### Integration with CLAUDE.md and AGENTS.md

DESIGN.md complements the existing markdown ecosystem:

| File | Scope | Purpose | Agent reads |
|------|-------|---------|-------------|
| **CLAUDE.md** | Session-local (Claude Code only) | Behavior, commands, conventions | Always |
| **DESIGN.md** | Session-local (Stitch/Tool-specific) | Visual design, UI consistency | On-demand (prompt + file) |
| **AGENTS.md** | Cross-session (all tools) | Project context, architecture | Always |
| **SOUL.md** | Session-local | Persona, tone, voice | Always |

The four files together give an AI agent complete context: behavior (CLAUDE.md), visual design (DESIGN.md), cross-tool identity (AGENTS.md), and persona (SOUL.md).

### Real-World Example: Stripe's DESIGN.md

Stripe's DESIGN.md demonstrates production-scale usage:

```
# Visual Theme & Atmosphere
Modern, clean, and minimal. Stripe design should feel like a tool — precise, efficient, and unobtrusive.

# Color Palette & Roles
- primary: #635bff
- primary-hover: #524cd1
- success: #00b865
- error: #fa4d56
- warning: #ff9f1a
- info: #0088ff

# Typography Rules
- Font family: Inter, system-ui, sans-serif
- Heading sizes: 32px, 24px, 20px, 16px
- Body size: 16px
- Line height: 1.5

# Button Stylings
- Height: 36px
- Border radius: 6px
- Font weight: 600
- Padding: 0 16px
- Hover: darken by 10%
- Active: darken by 20%
```

This format is directly consumable by AI agents without any preprocessing or conversion.

### The Preview Files Pipeline

The ecosystem includes a two-step verification process:

1. **Write DESIGN.md** — Human designs the visual spec in markdown
2. **Generate preview.html** — A simple converter renders the markdown to HTML
3. **Verify visually** — Human checks that the preview matches expectations
4. **Feed to AI agent** — The markdown is passed as context to the AI

This ensures the AI receives accurate specifications that have already been validated by human eyes.

---

## Open Questions

- **How does DESIGN.md handle dynamic theming?** The current format uses static hex values — can it express CSS variables, theme tokens, or dynamic color interpolation?

- **What's the token cost impact of including full DESIGN.md in agent context?** Google Stitch passes the full file to Gemini — how does this compare to Figma-to-code APIs in terms of context budget?

- **Can DESIGN.md specify motion and animation?** The 9-section structure focuses on static design — does the pattern need extension for micro-interactions, transitions, or state animations?

- **How does the pattern handle dark/light mode?** Does each project need two DESIGN.md files (design.md and design-dark.md), or can one file express both?

---

## Relationships

- **BUILDS ON**: [[model-claude-code|Model — Claude Code]] — extends the markdown-as-configuration ecosystem from behavior to visual design
- **BUILDS ON**: [[model-markdown-as-iac|Model — Markdown as IaC — Design.md and Agent Configuration]] — places DESIGN.md in the four-file companion ecosystem (CLAUDE.md, DESIGN.md, AGENTS.md, SOUL.md)
- **RELATES TO**: [[design-md-pattern-research|Design.md Pattern — Research Notes]] — the original compilation that introduced this synthesis
- **SOURCES**: [[model-context-engineering|Model — Context Engineering]] — DESIGN.md is a concrete instance of context engineering applied to visual design

---

## Backlinks

[[model-claude-code|Model — Claude Code]]
[[model-markdown-as-iac|Model — Markdown as IaC — Design.md and Agent Configuration]]
[[design-md-pattern-research|Design.md Pattern — Research Notes]]
[[model-context-engineering|Model — Context Engineering]]
