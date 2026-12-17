---
title: OpenArms Hook Count is 4 Not 5 — Enforcement Hook Patterns Reference Card
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
created: '2026-04-16'
updated: '2026-12-14'
sources:
  - id: 2026-04-16-openarms-correction-hook-count
    type: note
    file: raw/notes/2026-04-16-openarms-correction-hook-count.md
tags:
  - openarms
  - methodology
  - correction
  - hook-patterns
---

# OpenArms Hook Count is 4 Not 5 — Enforcement Hook Patterns Reference Card

Source [[wikilink:src-2026-04-16-openarms-correction-hook-count.md]]

This note corrects a misunderstanding about OpenArms hook implementation: the pattern count (5) should not be conflated with the actual hook file count (4). Pattern 5 (Race Prevention Guard) is an extension of Pattern 2 (Write Guard), not a separate hook.

## Summary

The Enforcement Hook Patterns reference card correctly lists four hook patterns in its summary (Scope Guard, Write Guard, Artifact Tracker, Context Rebuilder). The OpenArms implementation has four hook files (pre-bash, pre-write, post-write, post-compact), but implements five patterns. The newly added Pattern 5 (Race Prevention Guard) is implemented within the same 106-line `pre-write.sh` file as Pattern 2 (Write Guard), not as a separate hook file. Therefore, Pattern 5 should be documented as a refinement or extension of Pattern 2 rather than as a fifth independent hook.

## Key Insights

- **Hook files vs. patterns**: OpenArms has 4 hook FILES implementing 5 PATTERNS.
- **Pattern 5 implementation**: Race Prevention Guard is implemented within the same `pre-write.sh` file as Write Guard (Pattern 2).
- **Documentation guidance**: The reference card should note that Pattern 5 is typically implemented as an extension of Pattern 2, not as a separate hook.

## Relationships

- RELATES TO: [[enforcement-hook-patterns|Enforcement Hook Patterns]]
- RELATES TO: [[model-registry|Model Registry]]

## Backlinks

[[enforcement-hook-patterns|Enforcement Hook Patterns]]
[[model-registry|Model Registry]]
