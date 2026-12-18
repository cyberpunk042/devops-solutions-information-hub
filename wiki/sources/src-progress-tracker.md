---
title: Progress Tracker
type: source-synthesis
domain: development
status: draft
confidence: high
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: six-file-progress-tracker
    type: file
    file: raw/dumps/Six-File+Context+Methodology/templates/context/progress-tracker.md
tags:
  - tracking
  - progress
  - six-file-methodology
relationships:
  - verb: is-part-of
    targets:
      - Six-File Context Methodology
  - verb: tracks
    targets:
      - AI Workflow Rules
---

## Summary

A lightweight progress tracking template that helps maintain continuity across AI-assisted development sessions. It tracks phases, goals, completed work, in-progress items, next steps, open questions, architecture decisions, and session notes.

## Key Insights

- **Session continuity**: This file should be updated after every meaningful implementation change
- **Open questions**: Any unresolved product or technical decisions must be captured
- **Architecture decisions**: Include WHY the decision was made, not just what was decided
- **Session notes**: Context needed to resume work in the next session

## Relationships

- **Six-File Context Methodology** [[BUILDS ON]]: This page is part of the Six-File Context Methodology template suite
- **AI Workflow Rules** [[TRACKS]]: Used to track progress and status within the defined workflow
