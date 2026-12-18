---
title: UI Context
type: source-synthesis
domain: development
status: draft
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: six-file-ui-context
    type: file
    file: raw/dumps/Six-File+Context+Methodology/templates/context/ui-context.md
tags:
  - ui
  - design-system
  - styling
  - six-file-methodology
relationships:
  - verb: is-part-of
    targets:
      - Six-File Context Methodology
  - verb: implements
    targets:
      - Code Standards
---

## Summary

A UI context template that establishes the visual language for AI-assisted development projects. It defines theme, colors as CSS custom properties, typography, border radius scale, component library, layout patterns, and icon guidelines.

## Key Insights

- **CSS custom properties**: All components must use these tokens — no hardcoded hex values
- **Component library**: Use CLI to add new components rather than writing from scratch (e.g., shadcn/ui)
- **Layout patterns**: Document common patterns (editor split, fixed-width sidebars, centered modals)
- **Icon guidelines**: Specify stroke-based icons with consistent sizing (h-4 w-4 inline, h-5 w-5 buttons)

## Relationships

- **Six-File Context Methodology** [[BUILDS ON]]: This page is part of the Six-File Context Methodology template suite
- **Code Standards** [[IMPLEMENTS]]: Provides UI-specific standards that implement general coding standards
