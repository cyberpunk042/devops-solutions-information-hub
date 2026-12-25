---
title: "Synthesis — Design System Inspired by Claude: A Complete Worked DESIGN.md Example (Parchment Palette, Serif Authority, Ring Shadows)"
aliases:
  - "Synthesis — Design System Inspired by Claude"
  - "Synthesis — Claude DESIGN.md Example"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-24
updated: 2026-12-24
sources:
  - id: src-claude-design-md-example
    type: article
    title: "Design System Inspired by Claude (Anthropic) — full DESIGN.md example"
    file: raw/articles/claude-design-md-example.md
    description: "A complete, filled-in DESIGN.md for Claude's interface following the canonical 9-section structure: warm parchment palette with terracotta accent, exclusively warm-toned neutrals, Anthropic Serif/Sans/Mono hierarchy, ring-based depth system, editorial layout philosophy, responsive breakpoints, and an agent prompt guide with copy-paste component prompts."
    ingested: 2026-04-09
tags:
  - design-md
  - design-system
  - claude
  - anthropic
  - ui-consistency
  - agents
  - source-synthesis
relationships:
  - verb: documents
    targets:
      - Design.md Pattern
  - verb: relates to
    targets:
      - Synthesis — Design.md Pattern Research Notes
      - Synthesis — awesome-design-md — 58 Design Systems for AI Agents
      - Synthesis — Claude Design (Anthropic Labs, 2026-04-17): Collaborative Visual Work Product Powered by Opus 4.7, with Brand-Aware Design System and Claude Code Handoff
---

# Synthesis — Design System Inspired by Claude: A Complete Worked DESIGN.md Example

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/articles/claude-design-md-example.md` — "Design System Inspired by Claude (Anthropic)" |
> | Type | Full worked DESIGN.md (one of the VoltAgent/awesome-design-md-style captures) |
> | Concept page | [[Design.md Pattern\|design-md-pattern]] |
> | Companion synthesis | [[src-design-md-pattern-research\|Design.md Pattern Research Notes]] |

## Summary

This raw article is the single most complete **filled-in example** of the DESIGN.md pattern captured in the vault: a full nine-section design-system document for Claude's interface, exactly as an AI coding agent would consume it. Where the research-notes synthesis defines the pattern abstractly (what DESIGN.md is, how Google Stitch feeds it to Gemini as binding constraints, the 58-system ecosystem), this page shows the pattern instantiated: a concrete brand's visual identity decomposed into hex values, a typography table, component specs, elevation levels, explicit do/don't guardrails, and ready-to-paste agent prompts. It is the best evidence in the corpus that DESIGN.md is not a checklist format but a *behavioral constraint language* — every section exists to stop an agent from guessing.

## Key Insights

> [!tip] The palette IS the personality
>
> The document's first claim is that Claude's identity is chromatic: a parchment canvas (`#f5f4ed`) that "evokes premium paper, not screens," a terracotta brand accent (`#c96442`) that is "deliberately earthy and un-tech," and — most distinctively — **exclusively warm-toned neutrals**: every gray carries a yellow-brown undertone (`#5e5d59`, `#87867f`, `#4d4c48`), with the single cool color (`#3898ec`) reserved strictly for accessibility focus rings. The don't-list operationalizes this: "don't use cool blue-grays anywhere." This is DESIGN.md doing real work — a color rule stated as a hard constraint, not a preference.

> [!tip] Typography as editorial voice, encoded in a table
>
> The typography section converts "reads like an essay, not a dashboard" into enforceable specs: a full role→font→size→weight→line-height hierarchy (Display 64px Serif w500 lh 1.10 down to Micro 9.6px Sans), plus principles — serif for authority / sans for utility, a **single weight (500) for all serifs** to create one consistent "author voice," and generous 1.60 body line-height vs. the typical 1.4–1.5. The agent doesn't choose; it consults the table.

> [!tip] Depth without drop shadows — the ring system
>
> Claude's elevation model is unusual and worth preserving: depth is communicated through **warm-toned ring shadows** (`0px 0px 0px 1px`) — "a shadow pretending to be a border, or a border that's technically a shadow" — plus whisper-soft lifts (`rgba(0,0,0,0.05) 0px 4px 24px`) and the most dramatic depth cue of all: alternating Parchment/Near-Black full sections ("entire sections shift elevation by changing the ambient light level"). The five-level table (Flat → Contained → Ring → Whisper → Inset) makes the system checkable by a linter or a reviewer agent.

> [!tip] The Agent Prompt Guide closes the loop
>
> Section 9 is the part that proves the document's purpose. It ships a quick color reference (name + hex for every token), five **example component prompts** already written in the document's own vocabulary ("Create a hero section on Parchment (#f5f4ed)…"), and a 7-step iteration guide ("reference specific color names — 'use Olive Gray (#5e5d59)' not 'make it gray'"). The DESIGN.md isn't documentation for humans about the design; it is a prompt library the agent draws from.

> [!warning] Do's and Don'ts are the enforcement layer
>
> Sections 7's paired lists are the most agent-relevant content: nine Do's and nine Don'ts, each phrased as a testable rule ("don't use bold 700+ weight on Anthropic Serif — weight 500 is the ceiling"; "don't use sharp corners < 6px"; "don't use pure white as a page background"). When an agent proposes a deviation, these are the lines a code review (e.g., CodeRabbit) would cite. This is how the markdown file becomes a reviewable contract rather than advisory prose.

## Notable Details

- **Gradient-free by design**: "Claude's design is gradient-free in the traditional sense" — richness comes from cream → sand → stone → charcoal → black section alternation, giving a "chapter-like" reading rhythm.
- **Component inventory is concrete**: five button variants (Warm Sand, White Surface, Dark Charcoal, Brand Terracotta, Dark Primary) with exact padding/radius/ring values; card radius scale 8/16/32px; asymmetric icon-first button padding (`0px 12px 0px 8px`).
- **Responsive section is fully specified**: five breakpoints (<479px → 992px+), 44×44px minimum touch targets, and a collapsing strategy (hero 64px → 36px → ~25px; 3-column model grid → stacked).
- **Naming discipline**: every token has a semantic name (Parchment, Ivory, Warm Sand, Olive Gray, Stone Gray, Warm Silver, Border Cream, Ring Warm…) — the naming is itself part of the prompt vocabulary, so agents emit `Warm Sand` rather than inventing hexes.

## Relationships

- INSTANTIATES the [[Design.md Pattern|Design.md Pattern]] concept — the most complete worked example in the vault.
- READS WITH [[src-design-md-pattern-research|Design.md Pattern Research Notes]] — pattern definition vs. pattern implementation.
- SITS ALONGSIDE [[src-awesome-design-md|awesome-design-md — 58 Design Systems]] — this capture is the Claude entry in that ecosystem, one of the 58.
- INFORMS the [[Synthesis — Claude Design (Anthropic Labs, 2026-04-17): Collaborative Visual Work Product Powered by Opus 4.7, with Brand-Aware Design System and Claude Code Handoff|Claude Design product synthesis]] — Anthropic's own product work product now consumes brand-aware design systems like this one.