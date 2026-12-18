---
title: Six-File Context Methodology
type: source-synthesis
domain: development
status: draft
confidence: high
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: six-file-ai-workflow-rules
    type: file
    file: raw/dumps/Six-File+Context+Methodology/README.md
    url: https://github.com/javascript-mastery-ai/ai-builders-playbook
tags:
  - methodology
  - workflow
  - development-process
  - six-file
  - specification-driven
relationships:
  - verb: extends
    targets:
      - AI agents
  - verb: is-related-to
    targets:
      - CLAUDE.md
  - verb: is-related-to
    targets:
      - spec-driven development
---

## Summary

The Six-File Context Methodology is a system for AI-driven software development that prevents "vibe coding collapse" and "feature drift" by establishing a documented system before the first prompt is sent. This guide, created by JavaScript Mastery alongside the Ghost AI build, teaches developers to bring the thinking first while letting AI execute at speed.

## Key Insights

### The Mindset Shift

- **You are the architect. The AI is the implementation engine.** The thinking — what you're building, how it fits together, what the rules are — stays with you. The AI executes that thinking at speed but does not replace it.

### Why Most AI Projects Fail

**Failure Mode 1: Vibe coding collapse** - Opening the agent with broad strokes, getting an initial burst of code, then spending more time untangling contradictions than building features.

**Failure Mode 2: Feature drift** - The agent forgets architectural decisions between sessions because there's no documented system to read at the start of every session.

### The Six-File Context System

Six files that travel with the project for its entire life, read by the coding agent before it does anything:

1. **project-overview.md** - Product definition: goals, user flow, features, scope, success criteria
2. **architecture.md** - System structure: technology stack, boundaries, storage model, invariants
3. **code-standards.md** - Implementation rules: conventions, patterns, file organization, styling
4. **ai-workflow-rules.md** - Development workflow: scoping rules, when to split work, verification
5. **ui-context.md** - Visual language: color tokens, typography, border radius, component conventions
6. **progress-tracker.md** - State management: current phase, completed work, open questions

### Spec-Driven Development

Breaking the build into specific, scoped, verifiable units before writing any code:

- **The Spec File Pattern** - Five sections: Goal, Design, Implementation, Dependencies, Verification checklist
- **The Build Plan** - Ordering units correctly: dependencies first, security before functionality, backend before frontend, UI shells before real data, install dependencies just in time
- **The Workflow in Brief** - One prompt to implement, one prompt to correct, one prompt to close

## Relationships

- **AI agents** [[ENABLES]]: Provides workflow rules specifically designed for AI-assisted development
- **CLAUDE.md** [[IS-PART-OF]]: The entry point that tells the coding agent where to look before it does anything
- **spec-driven development** [[IS-RELATED-TO]]: Core methodology for planning builds with specific, verifiable units
