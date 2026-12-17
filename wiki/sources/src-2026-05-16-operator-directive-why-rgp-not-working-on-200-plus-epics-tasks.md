---
title: "Directive — Why is RGP not working on the 200+ epics/tasks?"
type: source-synthesis
domain: log
status: active
confidence: authoritative
created: 2026-05-16
updated: 2026-12-15
sources:
  - id: operator-directive-2026-05-16-rgp-200-epics-not-being-worked
    type: directive
    file: raw/notes/2026-05-16-operator-directive-why-rgp-not-working-on-200-plus-epics-tasks.md
tags: [operator-directive, root-ghostproxy, rgp, ai-assistant-not-working, 200-plus-epics, "2026-05-16"]
---

# Directive — Why is RGP not working on the 200+ epics/tasks? (2026-05-16)

## Summary

Operator directive from 2026-05-16 questions why the root-ghostproxy (RGP) AI assistant is not working on 200+ epics and tasks needed to fix the root-ghostproxy project, logging "doing nothing" and "over a year of work" as unresolved backlog.

## Key Insights

1. **Scale of backlog**: 200+ epics and tasks are identified as needed to fix root-ghostproxy, representing approximately one year of work.
2. **Assistant inactivity**: The RGP AI assistant is not executing on this backlog despite the workload being logged, creating a critical productivity gap.
3. **Root cause unknown**: The directive explicitly requests investigation into whether the issue is installation, enabling, cron-firing, or actual task selection behavior.
4. **Four-point diagnostic checklist**:
   - Where are the 200+ epics/tasks located?
   - Is the RGP profile installed, enabled, and firing via cron post-gateway-fix?
   - If cron is firing, what is RGP actually doing in those runs (or not doing)?
   - What is the gap between "RGP fires" and "RGP picks up + acts on the 200+ epics"?

## Relationships

- [[2026-05-05 Blockers Channel Progress Tracker Decisions Logbook With SRP]] — governance layer structure that should surface this issue
- [[2026-05-08 Pain Points Inventory From Root Failed Conversation Master Aggregate]] — pain-point catalog that may include RGP inactivity
- [[Root-ghostproxy]] — the project this directive addresses; RGP is the assistant profile assigned to it
- [[2026-05-16 Operator Correction Profile State Framing CR Wasnt That Bad RGP Really Bad All Early Prototypes]] — state assessment of the four profiles, noting RGP as particularly problematic
