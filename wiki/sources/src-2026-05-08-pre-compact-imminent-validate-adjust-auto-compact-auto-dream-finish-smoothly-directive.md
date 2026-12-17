---
title: Operator Directive — 2026-05-08 — Pre-Compact Imminent Validate-Adjust Auto-Compact / Auto-Dream / Finish-Smoothly
type: source-synthesis
domain: automation
status: synthesized
confidence: high
created: '2026-05-08'
updated: '2026-12-12'
sources:
  - id: 2026-05-08-pre-compact-imminent-validate-adjust-auto-compact-auto-dream-finish-smoothly-directive
    type: note
    file: raw/notes/2026-05-08-pre-compact-imminent-validate-adjust-auto-compact-auto-dream-finish-smoothly-directive.md
tags:
  - operator-directive
  - sacrosanct
  - pre-compact-imminent
  - auto-compact-validate
  - auto-dream-validate
  - finish-smoothly-custom
  - regather-process
  - handoff-procedure
---

# Operator Directive — 2026-05-08 — Pre-Compact Imminent Validate-Adjust Auto-Compact / Auto-Dream / Finish-Smoothly

Source [[wikilink:src-2026-05-08-pre-compact-imminent-validate-adjust-auto-compact-auto-dream-finish-smoothly-directive.md]]

This note synthesizes an urgent operator directive captured at 5% token window remaining, requiring validation of automation hooks (auto-compact, auto-dream) and proposal of a custom /finish-smoothly variant for robust pre-compact recovery.

## Summary

This operator directive from 2026-05-08 captures an automation health-check at 5% token window remaining. It addresses three automation hooks:

1. **Auto-compact** — NOT disabled (still operational by harness default)
2. **Auto-dream** — NOT enabled (Q1 definition BLOCKER, pending Task #29)
3. **Finish-smoothly** — proposes a custom variant adapted to the pre-compact recovery situation

The custom /finish-smoothly variant should:
- Trigger when <10k tokens left of window
- Continue running until compaction occurs
- After compact, read handoff doc and perform full project-knowledge regather (not just the last task, but "general needed knowledge per-project")

The directive emphasizes: *"when it do the post-compact it should do the process and also read the handoff and do the group of operations needed to regather the context properly, not only the task at end but the general needed knowledge per-project before starting working or doing anything."*

## Key Insights

- **Self-resuming system**: If human judgment is needed to restart after compaction ("where did we leave off?"), the system is incomplete. The handoff + regather must be fully automated.
- **Pre-compact manual intervention**: When no PreCompact hook is wired (current state at /opt), the handoff doc must be authored MANUALLY before compaction hits.
- **Custom finish-smoothly triggers**: The 5% window is the right time to validate and adjust automation; waiting until failure is too late.
- **Regather scope**: Per-project knowledge regather (not just the last task) is essential for continuity across compaction events.

## Relationships


## Backlinks

[[src-2026-04-08-user-directive-integration-vision]]
[[src-2026-04-08-user-directive-continuous-evolution-loop]]
[[src-2026-05-08-pain-points-inventory-from-root-failed-conversation-master-aggregate]]
[[src-2026-04-10-directive-first-supermodel]]
