---
title: "OpenArms Methodology Evolution — April 2026 Agent Run Findings"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-12
updated: 2026-12-12
sources:
  - id: openarms-methodology-evolution-2026-04-09
    type: note
    url: "file://raw/articles/openarms-methodology-evolution-2026-04-09.md"
    ingested: 2026-04-09
    author: openarms-agent
tags:
  - openarms
  - methodology
  - agent-workflow
  - stage-gates
  - agent-observability
---

# Synthesis: OpenArms Methodology Evolution — April 2026 Agent Run Findings

## Summary

This document records seven bugs discovered during the first day of autonomous agent operation (April 9, 2026), along with the fixes applied and lessons learned that shaped the OpenArms Methodology v2-v6 evolution. These findings directly motivated the introduction of stage-level progress tracking, parent-child item hierarchy rules, stage boundary enforcement, git safety protocols, and agent observability mechanisms.

The methodology evolved from v1 (5-stage workflow) to v6 (bridge module pattern, compliance checker fixes) in a single day as bugs were identified and addressed.

## The Seven Bugs

### Bug 1: Tasks Marked Done Without Completing Stages

**Root cause:** Binary done/not-done status without stage tracking. Agent could check Done When boxes without verification.

**Fix:** Added `task_type`, `current_stage`, `readiness`, `stages_completed`, `artifacts` to task frontmatter. Reset 22 tasks to honest status; 6 moved from "done" back to "in-progress."

**Lesson:** Progress must be tracked at the stage level with percentage readiness. Every stage transition must update frontmatter and commit.

### Bug 2: Epic Status Not Computed From Children

**Root cause:** All 8 epics were "draft" during work-in-progress. Epics could be manually marked "done" when zero children were complete.

**Fix:** Added item hierarchy rules: epics are containers; status/readiness computed from children; max agent-settable status is "review."

**Lesson:** Parent items should never be set directly. They derive from children. An epic at 30% for weeks is normal.

### Bug 3: Agent Creates Rogue Tasks

**Root cause:** Agent ignored existing tasks in the Active section and created its own task files (T026-T029), reusing existing IDs.

**Fix:** Added directive Section 7.1: "Pick from existing tasks ONLY. Do NOT create new task files." Added 8.2 Task Management Violations report.

**Lesson:** Task creation is an operator responsibility, not an agent responsibility. Agent executes, operator directs.

### Bug 4: Files Lost in Shared Workspace

**Root cause:** Write tool reported success for T024/T025. Files disappeared between creation and `git add -A` due to a failed `git revert` in the same workspace.

**Fix:** Added directive rules: "commit immediately after creating files" and "never run destructive git commands without checking git status." Files recovered from Claude Code file-history backups.

**Lesson:** Untracked files are fragile. Commit immediately. Shared workspaces amplify risk.

### Bug 5: Stage Boundaries Not Respected

**Root cause:** Scaffold stage produced 135-line env reader with business logic. Implement stage was a no-op. Test stage marked done with 1 failing test.

**Fix:** Added explicit ALLOWED/FORBIDDEN lists per stage. Added scaffold vs implement comparison table. Test stage gate requires `pnpm test --` with 0 failures.

**Lesson:** Stage names alone are not enough. Each stage needs explicit boundaries — what you CAN produce, what you CANNOT, and what tools to run as a gate check.

### Bug 6: Orphaned Implementations

**Root cause:** Agent produced 2,073 lines of production code across network rules, cost tracking, and hook events. None imported by runtime.

**Fix:** Implement stage now requires "at least one existing runtime file imports the new code." Done When must name the specific consumer file.

**Lesson:** "Tests pass" is not "feature works." Implement means wired into the runtime, not standalone.

### Bug 7: Stream-JSON Logs Unreadable

**Root cause:** Agent run logs were raw JSON (95% stream_event token chunks). Impossible to monitor live or produce post-run reports.

**Fix:** Built `scripts/agent-report.py` (stream aggregation, stage tracking, compliance checking, loop detection, error classification) and `scripts/agent-watch.sh` wrapper.

**Lesson:** Observability is not optional. You must be able to see what the agent is doing in real-time.

## Open Issues (as of 2026-04-09)

| Issue | Description |
|-------|-------------|
| `implement_modified_tests` false positive | Compliance checker detects Edit calls during implement stage; timing window may cause false positives |
| Node 18 compatibility | Environment runs Node 18 but repo requires Node 22+ |
| Cost per stage accuracy | Per-stage cost approximate (derived from token counts); sub-agent costs not properly attributed |
| Read spirals | Agent reads 9-10 files consecutively during research; loop detection threshold may need tuning |

## Methodology Version History (April 9, 2026)

| Version | Date | Changes |
|---------|------|---------|
| v1 | 2026-04-08 | Initial: 5 stages, modes, end conditions |
| v2 | 2026-04-09 AM | Added stage tracking fields, task_type, artifact verification |
| v3 | 2026-04-09 PM | Added item hierarchy, computed epic readiness, no-task-creation rule |
| v4 | 2026-04-09 PM | Added stage ALLOWED/FORBIDDEN lists, scaffold vs implement table |
| v5 | 2026-04-09 PM | Added integration requirement: implement must wire into runtime |
| v6 | 2026-04-09 PM | Bridge module pattern, commit-based stage tracking, research cost stage, compliance checker fixes |

## Key Insights

1. **Stage-level progress tracking is mandatory** — Binary done/not-done status is insufficient. Each stage must track percentage readiness, completed stages count, and required artifacts.

2. **Parent items derive status from children** — Epics are containers, not independent units. Their status and readiness are computed automatically from child items.

3. **Agent execution is distinct from task creation** — The operator owns backlog management and task creation. Agents execute existing tasks only.

4. **Shared workspaces amplify git fragility** — Untracked files are easily destroyed by destructive git operations. Commit immediately after creating files.

5. **Stage boundaries must be explicit, not just named** — Each stage needs explicit ALLOWED/FORBIDDEN lists. Without these, scaffold produces business logic, implement becomes a no-op.

6. **Integration, not just tests, defines implementation completion** — "Tests pass" does not mean "feature works." Implement means the new code is wired into the runtime.

7. **Observability is non-negotiable** — Raw stream JSON (95% token chunks) is unreadable. Token aggregation into one line per tool call enables live monitoring and post-run reports.

## What You Must Never Do

- Paraphrase operator directives
- Break upstream compatibility
- Skip stages
- Mark task done when stages incomplete
- Mark epic/module done (max "review")
- Set epic readiness manually
- Commit code that doesn't compile
- Leave files uncommitted
- Run destructive git commands without checking status
- Create files without reading existing code first

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[openarms-methodology-yaml-full|OpenArms Methodology YAML Reference]] | Complete reference specification for the OpenArms Methodology YAML format |
| [[openarms-readme|OpenArms Readme]] | Project entry point for OpenArms agent system |
| [[agent-evolution|Agent Evolution]] | Four-day burst of methodology versions (v1-v6) in April 2026 |
| [[structured-prompt-driven-development-spdd|Structured Prompt-Driven Development SPDD]] | Related methodology framework |
| [[quality-assurance|Quality Assurance]] | Stage gates, compliance checking, bug tracking |
| [[agent-observability|Agent Observability]] | Token aggregation, stage tracking, compliance reports |

## See Also

- [[openarms-methodology-yaml-full]] — Complete reference specification
- [[openarms-readme]] — Project entry point
- [[agent-evolution]] — Four-day burst of methodology versions (v1-v6) in April 2026

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
