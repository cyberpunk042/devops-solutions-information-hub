---
title: "Synthesis — Claude Design System — Design System Inspired by Claude (Anthropic)"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: claude-design-md-example
    type: article
    url: https://code.claude.com/docs/en/design-md/example
    file: raw/articles/claude-design-md-example.md
    description: "Detailed technical documentation of Anthropic's Claude design system — visual theme, color palette, typography, components, layout principles, and implementation guidance for AI product interfaces."
    author: Anthropic
    published: 2026-04-14
    ingested: 2026-04-14
tags:
  - anthropic
  - design-system
  - user-interface
  - visual-design
  - typography
  - color-palette
  - component-library
  - 2026
  - source-synthesis
---

# Synthesis — Claude Design System

## Summary

This document serves as the complete technical specification for Anthropic's Claude design system — a deliberate departure from conventional AI product aesthetics that prioritizes warmth, intellectual gravitas, and editorial pacing over cold, futuristic interfaces. Rather than a typical AI product page, Claude's interface is described as a "literary salon reimagined as a product page" built on a parchment-toned canvas that evokes high-quality paper. The system centers around custom typefaces (Anthropic Serif for headlines, Anthropic Sans for UI, Anthropic Mono for code), a deliberately warm-neutral color palette with exclusively yellow-brown undertones (no cool blue-grays), and terracotta brand accents. Depth and visual richness emerge from ring-based shadows (`0px 0px 0px 1px`) rather than traditional drop shadows, organic hand-drawn illustrations, and light/dark section alternation creating chapter-like page rhythm. The design system explicitly rejects gradients, geometric illustrations, cool tones, and sharp corners in favor of warmth, softness, and literary reading experiences.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Design System Inspired by Claude (Anthropic) |
> | Type | Technical documentation and style guide |
> | Date | Ingested 2026-04-14 |
> | Key claim | The design system is fundamentally warm, editorial, and anti-tech — every gray has a yellow-brown undertone, depth comes from ring shadows, and sections alternate between light and dark environments like book chapters |

## Key Insights

**1. Warmth is the core personality — every element carries yellow-brown undertones.**

The palette is exclusively warm-toned: every gray (`#5e5d59`, `#87867f`, `#4d4c48`, `#3d3d3a`, `#b0aea5`) has a yellow-brown undertone; borders are cream-tinted (`#f0eee6`, `#e8e6dc`); even "black" surfaces (`#141413`, `#30302e`) carry barely perceptible olive warmth. The only cool color is `#3898ec` (Focus Blue) for input focus rings — used purely for accessibility, not aesthetics. This chromatic consistency creates a space that feels "lived-in and trustworthy" rather than cold or futuristic.

**2. Depth comes from ring shadows and background color shifts, not drop shadows.**

Claude uses `0px 0px 0px 1px` ring shadows — a border-like halo that's technically a shadow — for interactive states. When drop shadows appear, they're extremely soft (`rgba(0,0,0,0.05) 0px 4px 24px`) — barely visible lifts. The most dramatic depth effect comes from alternating between Parchment (`#f5f4ed`) and Near Black (`#141413`) sections — entire sections shift elevation by changing the ambient light level, creating a reading rhythm like chapters in a book.

**3. Typography establishes editorial pacing — serif for authority, sans for utility.**

All Anthropic Serif headings use weight 500 — no bold, no light — creating consistent "voice" across all headline sizes. Body text uses generous 1.60 line-height (vs. typical tech sites' 1.4–1.5), creating a reading experience closer to a book than a dashboard. Headings use tight line-heights (1.10–1.30) because serif letterforms need more breathing room than sans-serif fonts. Micro text (12px and below) uses deliberate letter-spacing (0.12px–0.5px) to maintain readability.

**4. The design is gradient-free — visual richness comes from surface tone interplay.**

Claude avoids traditional gradients entirely. Instead, depth and visual richness emerge from the interplay of warm surface tones, organic illustrations, and light/dark section alternation. The palette itself creates a "gradient" effect as the eye moves through cream → sand → stone → charcoal → black sections without explicit gradients.

**5. Components follow a warm, soft, generous aesthetic.**

Buttons use comfortably rounded (8px) or generously rounded (12px) radii; cards use 8px–16px–32px scales; inputs use 12px radius; all interactive elements use warm-toned ring shadows. The border system has warm variants for light surfaces (`#f0eee6`, `#e8e6dc`) and dark surfaces (`#30302e`). Even the Focus Blue (`#3898ec`) is only used for accessibility, never for primary UI.

**6. Dark/light section alternation creates chapter-like page rhythm.**

The page alternates between Parchment light and Near Black dark sections — not randomly, but as deliberate structural devices. Each section feels like a distinct environment. This is the most dramatic depth effect and the primary reading rhythm mechanism, creating a magazine-like pacing with generous section spacing and serif-driven hierarchy.

## Design System Components

### Core Palette

| Role | Color | Hex | Description |
|------|-------|-----|-------------|
| Primary Background | Parchment | `#f5f4ed` | Primary page background — warm cream with yellow-green tint |
| Primary Text | Anthropic Near Black | `#141413` | Primary text color and dark-theme surface — warm olive-tinted dark |
| Brand Accent | Terracotta Brand | `#c96442` | Core brand color — burnt orange-brown for primary CTAs |
| Secondary Accent | Coral | `#d97757` | Lighter warm variant for text accents and links |
| Secondary Text | Olive Gray | `#5e5d59` | Secondary body text — warm medium-dark gray |
| Tertiary Text | Stone Gray | `#87867f` | Tertiary text, footnotes, metadata |
| Error | Error Crimson | `#b53333` | Deep warm red for error states |
| Focus (accessibility only) | Focus Blue | `#3898ec` | Only cool color — standard blue for input focus rings |

### Typography Scale

| Role | Font | Size | Weight | Line Height | Letter Spacing |
|------|------|------|--------|-------------|----------------|
| Display / Hero | Anthropic Serif | 64px (4rem) | 500 | 1.10 | normal |
| Section Heading | Anthropic Serif | 52px (3.25rem) | 500 | 1.20 | normal |
| Sub-heading | Anthropic Serif | 32px (2rem) | 500 | 1.10 | normal |
| Feature Title | Anthropic Serif | 20.8px (1.3rem) | 500 | 1.20 | normal |
| Body Serif | Anthropic Serif | 17px (1.06rem) | 400 | 1.60 | normal |
| Body Large | Anthropic Sans | 20px (1.25rem) | 400 | 1.60 | normal |
| Body Standard | Anthropic Sans | 16px (1rem) | 400–500 | 1.25–1.60 | normal |
| Caption | Anthropic Sans | 14px (0.88rem) | 400 | 1.43 | normal |
| Code | Anthropic Mono | 15px (0.94rem) | 400 | 1.60 | -0.32px |

### Border Radius Scale

| Use | Radius | Description |
|-----|--------|-------------|
| Sharp | 4px | Minimal inline elements |
| Subtly rounded | 6–7.5px | Small buttons, secondary interactive elements |
| Comfortably rounded | 8–8.5px | Standard buttons, cards, containers |
| Generously rounded | 12px | Primary buttons, input fields, nav elements |
| Very rounded | 16px | Featured containers, video players, tab lists |
| Highly rounded | 24px | Tag-like elements, highlighted containers |
| Maximum rounded | 32px | Hero containers, embedded media, large cards |

### Depth Levels

| Level | Treatment | Use |
|-------|-----------|-----|
| Flat (Level 0) | No shadow, no border | Parchment background, inline text |
| Contained (Level 1) | `1px solid #f0eee6` (light) or `1px solid #30302e` (dark) | Standard cards, sections |
| Ring (Level 2) | `0px 0px 0px 1px` ring shadows using warm grays | Interactive cards, buttons, hover states |
| Whisper (Level 3) | `rgba(0,0,0,0.05) 0px 4px 24px` | Elevated feature cards, product screenshots |
| Inset (Level 4) | `inset 0px 0px 0px 1px` at 15% opacity | Active/pressed button states |

### Button Styles

| Style | Background | Text | Padding | Radius | Shadow |
|-------|-----------|------|---------|--------|--------|
| Warm Sand (Secondary) | `#e8e6dc` | `#4d4c48` | 0px 12px 0px 8px | 8px | `#e8e6dc 0px 0px 0px 0px, #d1cfc5 0px 0px 0px 1px` |
| White Surface | `#ffffff` | `#141413` | 8px 16px | 12px | Hover shifts to secondary background |
| Brand Terracotta | `#c96442` | `#faf9f5` | - | 8–12px | `#c96442 0px 0px 0px 0px, #c96442 0px 0px 0px 1px` |
| Dark Primary | `#141413` | `#b0aea5` | 9.6px 16.8px | 12px | `1px solid #30302e` |

## Design Principles

### Do
- Use Parchment (`#f5f4ed`) as the primary light background — the warm cream tone IS the Claude personality
- Use Anthropic Serif at weight 500 for all headlines — the single-weight consistency is intentional
- Use Terracotta Brand (`#c96442`) only for primary CTAs and highest-signal brand moments
- Keep all neutrals warm-toned — every gray should have a yellow-brown undertone
- Use ring shadows (`0px 0px 0px 1px`) for interactive element states instead of drop shadows
- Maintain the editorial serif/sans hierarchy — serif for content headlines, sans for UI
- Use generous body line-height (1.60) for a literary reading experience
- Alternate between light and dark sections to create chapter-like page rhythm
- Apply generous border-radius (12–32px) for a soft, approachable feel
- Use organic, hand-drawn-feeling illustrations — never geometric/tech-style

### Don't
- Don't use cool blue-grays anywhere — the palette is exclusively warm-toned
- Don't use bold (700+) weight on Anthropic Serif — weight 500 is the ceiling for serifs
- Don't introduce saturated colors beyond Terracotta — the palette is deliberately muted
- Don't use sharp corners (< 6px radius) on buttons or cards — softness is core to the identity
- Don't apply heavy drop shadows — depth comes from ring shadows and background color shifts
- Don't use pure white (`#ffffff`) as a page background — Parchment (`#f5f4ed`) or Ivory (`#faf9f5`) are always warmer
- Don't use geometric/tech-style illustrations — Claude's illustrations are organic and hand-drawn-feeling
- Don't reduce body line-height below 1.40 — the generous spacing supports the editorial personality
- Don't use monospace fonts for non-code content — Anthropic Mono is strictly for code
- Don't mix in sans-serif for headlines — the serif/sans split is the typographic identity

## Layout Principles

### Spacing System
- Base unit: 8px
- Scale: 3px, 4px, 6px, 8px, 10px, 12px, 16px, 20px, 24px, 30px
- Button padding: asymmetric (0px 12px 0px 8px) or balanced (8px 16px)
- Card internal padding: approximately 24–32px
- Section vertical spacing: generous (estimated 80–120px between major sections)

### Grid & Container
- Max container width: approximately 1200px, centered
- Hero: centered with editorial layout
- Feature sections: single-column or 2–3 column card grids
- Model comparison: clean 3-column grid
- Full-width dark sections breaking the container for emphasis

### Whitespace Philosophy
- **Editorial pacing**: Each section breathes like a magazine spread — generous top/bottom margins create natural reading pauses
- **Serif-driven rhythm**: The serif headings establish a literary cadence that demands more whitespace than sans-serif designs
- **Content island approach**: Sections alternate between light and dark environments, creating distinct "rooms" for each message

## Responsive Behavior

| Breakpoint | Width | Key Changes |
|------------|-------|-------------|
| Small Mobile | <479px | Minimum layout, stacked everything, compact typography |
| Mobile | 479–640px | Single column, hamburger nav, reduced heading sizes |
| Large Mobile | 640–767px | Slightly wider content area |
| Tablet | 768–991px | 2-column grids begin, condensed nav |
| Desktop | 992px+ | Full multi-column layout, expanded nav, maximum hero typography (64px) |

### Touch Targets
- Buttons use generous padding (8–16px vertical minimum)
- Navigation links adequately spaced for thumb navigation
- Card surfaces serve as large touch targets
- Minimum recommended: 44x44px

## Agent Prompt Guide

### Quick Color Reference
- Brand CTA: "Terracotta Brand (#c96442)"
- Page Background: "Parchment (#f5f4ed)"
- Card Surface: "Ivory (#faf9f5)"
- Primary Text: "Anthropic Near Black (#141413)"
- Secondary Text: "Olive Gray (#5e5d59)"
- Tertiary Text: "Stone Gray (#87867f)"
- Borders (light): "Border Cream (#f0eee6)"
- Dark Surface: "Dark Surface (#30302e)"

### Example Component Prompts

- "Create a hero section on Parchment (#f5f4ed) with a headline at 64px Anthropic Serif weight 500, line-height 1.10. Use Anthropic Near Black (#141413) text. Add a subtitle in Olive Gray (#5e5d59) at 20px Anthropic Sans with 1.60 line-height. Place a Terracotta Brand (#c96442) CTA button with Ivory text, 12px radius."
- "Design a feature card on Ivory (#faf9f5) with a 1px solid Border Cream (#f0eee6) border and comfortably rounded corners (8px). Title in Anthropic Serif at 25px weight 500, description in Olive Gray (#5e5d59) at 16px Anthropic Sans. Add a whisper shadow (rgba(0,0,0,0.05) 0px 4px 24px)."
- "Build a dark section on Anthropic Near Black (#141413) with Ivory (#faf9f5) headline text in Anthropic Serif at 52px weight 500. Use Warm Silver (#b0aea5) for body text. Borders in Dark Surface (#30302e)."
- "Create a button in Warm Sand (#e8e6dc) with Charcoal Warm (#4d4c48) text, 8px radius, and a ring shadow (0px 0px 0px 1px #d1cfc5). Padding: 0px 12px 0px 8px."
- "Design a model comparison grid with three cards on Ivory surfaces. Each card gets a Border Warm (#e8e6dc) top border, model name in Anthropic Serif at 25px, and description in Olive Gray at 15px Anthropic Sans."

### Iteration Guide

1. Focus on ONE component at a time
2. Reference specific color names — "use Olive Gray (#5e5d59)" not "make it gray"
3. Always specify warm-toned variants — no cool grays
4. Describe serif vs sans usage explicitly — "Anthropic Serif for the heading, Anthropic Sans for the label"
5. For shadows, use "ring shadow (0px 0px 0px 1px)" or "whisper shadow" — never generic "drop shadow"
6. Specify the warm background — "on Parchment (#f5f4ed)" or "on Near Black (#141413)"
7. Keep illustrations organic and conceptual — describe "hand-drawn-feeling" style

## Relationships

- **RELATES TO** [[anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]]
- **RELATES TO** [[anthropic-releases-claude-opus-47-a-major-upgrade-for-agentic-coding-high-resolu|Synthesis — Anthropic — Claude Opus 4.7 — Major Upgrade for Agentic Coding]]
- **RELATES TO** [[model-claude-code|Model — Claude Code]]
- **FEEDS INTO** [[design-md-pattern-research|Design MD Pattern Research]]
- **ENABLES** [[user-interface-design|User Interface Design]]

## Backlinks

[[design-md-pattern-research|Design MD Pattern Research]]
[[anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]]
[[model-claude-code|Model — Claude Code]]
[[user-interface-design|User Interface Design]]
