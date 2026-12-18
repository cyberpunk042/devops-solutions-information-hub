---
title: Architecture Context
type: source-synthesis
domain: development
status: draft
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: six-file-architecture
    type: file
    file: raw/dumps/Six-File+Context+Methodology/templates/context/architecture.md
tags:
  - architecture
  - design
  - system-boundaries
  - six-file-methodology
relationships:
  - verb: is-part-of
    targets:
      - Six-File Context Methodology
  - verb: complements
    targets:
      - AI Workflow Rules
---

## Summary

A structured template for documenting system architecture decisions in AI-assisted development projects. It captures technology stack, folder responsibilities, storage models, access control, and enforceable invariants.

## Key Insights

- **Stack documentation**: Use a table to define each layer with its technology and role
- **Folder ownership**: Each folder should document what it owns and is responsible for
- **Storage categories**: Two main categories — Database (metadata, ownership, relationships) and Blob/File Storage (generated files, media)
- **Enforceable invariants**: List rules the codebase must never violate (e.g., request handlers don't run long-lived work)

## Relationships

- **Six-File Context Methodology** [[BUILDS ON]]: This page is part of the Six-File Context Methodology template suite
- **AI Workflow Rules** [[COMPLEMENTS]]: Provides architectural constraints that guide the implementation workflow
