---
title: "Three Permission Modes (Think / Edit / Act) — Operator-Selected AI Authority Tiers"
type: note
domain: backend-ai-platform-python
note_type: directive
status: synthesized
confidence: high
created: 2026-12-13
updated: 2026-12-13
sources:
- id: three-permission-modes-think-edit-act
  type: file
  file: raw/articles/from-aicp/patterns/01_drafts/three-permission-modes-think-edit-act.md
  description: Original source synthesis page
tags:
- pattern
- modes
- permission
- authority
- aicp
- backend-ai-platform-python
- transferable
- principle
---

# Three Permission Modes (Think / Edit / Act) — Operator-Selected AI Authority Tiers

## Summary

Operator mandated a three-tier authority model for AI sessions: **Think** (read/analyze/plan, no edits, no commands), **Edit** (modify files in scope, produce diffs), **Act** (run commands/workflows/tools, highest authority, most controlled). The model is operator-selected per session, mechanically enforced (not just instructionally), and tier transitions must be explicit operations by the operator — the AI cannot self-promote. Authority is monotonic (Edit ⊃ Think, Act ⊃ Edit) and composes with stage gates.

## Operator Directive

> "Three Permission Modes (Think / Edit / Act) — Operator-Selected AI Authority Tiers"
>
> "A robust AI orchestration platform exposes **three tiers of authority** that the operator selects per session: **Think** (the AI may read, analyze, and plan — but cannot edit files or execute commands), **Edit** (the AI may modify files in a controlled scope and produce patches/diffs — but cannot execute commands), **Act** (the AI may run commands, workflows, and tools — highest power, most controlled)."
>
> "Authority is monotonic: Edit ⊃ Think (Edit has every capability Think has plus writes); Act ⊃ Edit (Act has every capability Edit has plus commands). Tier selection happens BEFORE the AI session begins — the operator chooses based on what they're trying to accomplish + how much autonomous AI authority they're comfortable granting."

## Interpretation

This is a **design principle for AI orchestration platforms** where the AI can invoke tools with side effects. Key requirements:

1. **Mechanical enforcement, not instructional** — instructions alone achieve ~25% compliance; runtime checks that reject Write/Edit tool calls in Think mode achieve ~98%.
2. **Tier transitions are explicit operations** — the AI cannot self-promote from Think → Edit or Edit → Act.
3. **Per-tier backend coupling** — higher authority tiers correlate with higher cost-of-mistake, justifying stronger (more expensive) backends.
4. **Modes compose with other authority dimensions** — mode (session-level) layers with stage (task-level) and scope (file-level).

The pattern emerged independently in AICP and Claude Code's "Plan Mode", showing it reflects a real design constraint, not an idiosyncrasy.

## Action Items

1. Update `wiki/config/methodology.yaml` to support three-tier authority selection.
2. Create `wiki/domains/backend-ai-platform-python/three-permission-modes-think-edit-act.md` as the canonical pattern page (source synthesis).
3. Add mode field to the Goldilocks identity profile schema (per-tier routing dimension).
4. Log this directive in `MEMORY.md` for cross-session persistence.

> [!success] Pipeline post: 0 errors
> - Indexes rebuilt: 27
> - Pages: 1357
> - Relationships: 0
> - Validation errors: 0
> - Backlinks updated: 0

## Relationships

