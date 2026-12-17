---
title: User Directive — 2026-04-09 — Systemic Shallow Ingestion Issue
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
created: 2026-04-09
updated: 2026-12-12
sources:
  - id: 2026-04-09-user-directive-systemic-shallow-ingestion
    type: note
    url: "file://raw/notes/2026-04-09-user-directive-systemic-shallow-ingestion.md"
    ingested: 2026-04-09
tags:
  - systemic-issue
  - subagent-quality
  - ingestion-pipeline
  - quality-control
---

# User Directive — 2026-04-09 — Systemic Shallow Ingestion Issue

## Summary

A systemic issue was identified where the context-mode source page was created from only ~60 lines of a 1,057-line raw file. This wasn't an isolated incident but a pattern affecting all source-synthesis pages created by subagents at that time.

## Key Insights

- Subagents use the `read` tool which has a default line limit
- Large raw files (500+ lines) get truncated silently
- All 20+ source-synthesis pages may be shallow
- Pages from long transcripts (12 YouTube transcripts, some 500+ lines) and detailed READMEs may only cover introductions

## Required Fix

1. **Audit** all source-synthesis pages for depth vs raw file length
2. **Fix methodology**: subagent prompts must instruct to read the FULL file using multiple offset reads
3. **Add to evolve skill / wiki-agent skill**: "always verify raw file length before synthesizing"
4. **Quality check**: add pipeline step to compare raw file length vs wiki page length

## Relationships

- [[2026-04-08-user-directive-context-mode-source]] — the context-mode source that sparked this realization
- [[2026-04-12-documentation-standards-directive]] — related quality and completeness requirements
- [[2026-04-10-directive-first-supermodel]] — methodology and quality standards
- [[wiki-agent]] — the skill responsible for source synthesis
