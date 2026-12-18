---
title: AI Workflow Rules
type: source-synthesis
domain: development
status: draft
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: six-file-ai-workflow-rules
    type: file
    file: raw/dumps/Six-File+Context+Methodology/templates/context/ai-workflow-rules.md
tags:
  - workflow
  - agile
  - development-process
  - six-file-methodology
relationships:
  - verb: is-part-of
    targets:
      - Six-File Context Methodology
  - verb: extends
    targets:
      - AI agents
---

## Summary

A concise template defining rules for AI-assisted software development workflows. It enforces disciplined, incremental development through clear scoping rules, protected files, and verification criteria before moving to the next development unit.

## Key Insights

- **Spec-driven workflow**: Always implement against defined specs — do not infer or invent behavior from scratch
- **Scoping discipline**: Work on one feature unit at a time; prefer small, verifiable increments over large speculative changes
- **Split when uncertain**: If a change combines multiple unrelated concerns or cannot be verified quickly, split the scope
- **No invention of behavior**: Do not invent product behavior not defined in context files

## Relationships

- **Six-File Context Methodology** [[BUILDS ON]]: This page is part of the Six-File Context Methodology template suite
- **AI agents** [[ENABLES]]: Provides workflow rules specifically designed for AI-assisted development
