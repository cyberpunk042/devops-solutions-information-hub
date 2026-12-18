---
title: Code Standards
type: source-synthesis
domain: development
status: draft
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: six-file-code-standards
    type: file
    file: raw/dumps/Six-File+Context+Methodology/templates/context/code-standards.md
tags:
  - coding-standards
  - typescript
  - api-design
  - six-file-methodology
relationships:
  - verb: is-part-of
    targets:
      - Six-File Context Methodology
  - verb: implements
    targets:
      - AI Workflow Rules
---

## Summary

A comprehensive code standards template covering general principles, TypeScript rules, framework conventions, styling, API routes, data storage, and file organization for AI-assisted development projects.

## Key Insights

- **General principles**: Keep modules small, fix root causes, avoid mixing unrelated concerns
- **TypeScript rules**: Strict mode required, avoid `any`, validate external input at boundaries
- **Framework conventions**: Default to server components, use `use client` only when needed
- **Data storage rules**: Metadata in database, large content in file/blob storage

## Relationships

- **Six-File Context Methodology** [[BUILDS ON]]: This page is part of the Six-File Context Methodology template suite
- **AI Workflow Rules** [[IMPLEMENTS]]: Provides specific coding standards that implement the workflow rules
