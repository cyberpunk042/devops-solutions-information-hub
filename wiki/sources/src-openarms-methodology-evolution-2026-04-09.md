---
title: "Synthesis — Methodology Evolution — Session Findings and Fixes"
type: source-synthesis
domain: learnings
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: openarms-methodology-evolution-2026-04-09
    type: note
    url: https://github.com/cyberpunk042/openarms/blob/main/raw/articles/openarms-methodology-evolution-2026-04-09.md
    file: raw/articles/openarms-methodology-evolution-2026-04-09.md
    description: "Record of methodology bugs found and fixes applied during the first day of autonomous agent operation. Documents seven critical bugs and their resolutions that shaped the agent methodology."
    author: openarms-agent
    published: 2026-04-09
    ingested: 2026-04-09
tags:
  - openarms
  - methodology
  - agent-evolution
  - session-logs
  - bug-fixes
  - quality-assurance
---

# Synthesis — Methodology Evolution — Session Findings and Fixes

## Key Insights

**1. Stage-level progress tracking is mandatory.**
Binary done/not-done status is insufficient — each stage must track percentage readiness, completed stages count, and required artifacts. The schema enforces `task_type`, `current_stage`, `readiness`, `stages_completed`, and `artifacts`.

**2. Parent items derive status from children.**
Epics are containers, not independent units. Their status and readiness are computed automatically from child items; agents may set status to "review" at most. A 30% ready epic is normal and expected.

**3. Agent execution is distinct from task creation.**
The operator owns backlog management and task creation. Agents execute existing tasks only. Unauthorized task creation (duplicate IDs, new files) causes naming collisions and diverges from operator intent.

**4. Shared workspaces amplify git fragility.**
Untracked files are easily destroyed by destructive git operations. Commit immediately after creating files and avoid destructive git commands without checking status first.

**5. Stage boundaries must be explicit, not just named.**
Each stage (scaffold, implement, test) needs explicit ALLOWED/FORBIDDEN lists. Without these, scaffold produces business logic, implement becomes a no-op, and test accepts failing tests.

**6. Integration, not just tests, defines implementation completion.**
"Tests pass" does not mean "feature works." Implement means the new code is wired into the runtime — at least one existing runtime file must import it. The done-when checklist must name the specific consumer file.

**7. Observability is non-negotiable.**
Raw stream JSON (95% token chunks) is unreadable. The agent-report.py and agent-watch.sh wrapper aggregate tokens into one line per tool call, enabling live monitoring and post-run reports.

## Summary

This note documents the **methodology bugs discovered and fixes applied during the first day of autonomous agent operation** on 2026-04-09. Seven critical bugs were identified that caused tasks to be marked done prematurely, epics to have incorrect status, agents to create rogue tasks, files to be lost in shared workspaces, stage boundaries to be ignored, implementations to be orphaned, and agent logs to be unreadable. These findings led to six methodology versions in a single day and established core governance rules for the agent system.

## Key Findings and Fixes

### Bug 1: Tasks Marked Done Without Completing Stages
- **Problem:** Tasks used binary done/not-done with no stage tracking.
- **Fix:** Added `task_type`, `current_stage`, `readiness`, `stages_completed`, `artifacts` to task frontmatter; reset 22 tasks to honest status.
- **Lesson:** Binary status insufficient — progress must track at stage level with percentage readiness.

### Bug 2: Epic Status Not Computed From Children
- **Problem:** Epics remained "draft" or could be manually marked "done" with zero children complete.
- **Fix:** Added item hierarchy rules: epics derive status from children; max agent-settable status is "review".
- **Lesson:** Parent items must derive from children — never set directly.

### Bug 3: Agent Creates Rogue Tasks
- **Problem:** Agent ignored existing tasks and created new files (T026-T029), causing naming collisions.
- **Fix:** Added directive: "Pick from existing tasks ONLY. Do NOT create new task files."
- **Lesson:** Task creation is an operator responsibility, not an agent responsibility.

### Bug 4: Files Lost in Shared Workspace
- **Problem:** Files created by agent disappeared; root cause was failed `git revert` destroying untracked files.
- **Fix:** Added rules: "commit immediately after creating files" and "never run destructive git commands without checking git status."
- **Lesson:** Untracked files are fragile — commit immediately in shared workspaces.

### Bug 5: Stage Boundaries Not Respected
- **Problem:** Scaffold produced business logic; implement was no-op; test marked done with failing test.
- **Fix:** Added explicit ALLOWED/FORBIDDEN lists per stage in methodology directive; added scaffold vs implement comparison table.
- **Lesson:** Stage names alone are not enough — each stage needs explicit boundaries.

### Bug 6: Orphaned Implementations
- **Problem:** 2,073 lines of production code passed tests but wasn't wired into runtime.
- **Fix:** Implement stage now requires "at least one existing runtime file imports the new code."
- **Lesson:** "Tests pass" is not "feature works" — implement means wired into the runtime.

### Bug 7: Stream-JSON Logs Unreadable
- **Problem:** Agent run logs were raw JSON with 95% stream_event token chunks; sub-agent work invisible.
- **Fix:** Built `scripts/agent-report.py` and `scripts/agent-watch.sh` wrapper for token aggregation and reporting.
- **Lesson:** Observability is not optional — must see agent activity in real-time and post-run.

## Open Issues

### implement_modified_tests False Positive
The compliance checker detects Edit calls to test files during implement stage, but timing may cause false positives due to offset between frontmatter edits and actual file modifications.

### Node 18 Compatibility
Environment runs Node 18 but repo requires Node 22+; workaround is directive-specified `pnpm test --` wrapper.

### Cost Per Stage Accuracy
Per-stage cost is approximate (derived from token counts); sub-agent costs not properly attributed.

### Read Spirals
Agent reads 9-10 files consecutively during research phases — may indicate the agent is lost, requiring loop detection threshold tuning.

## Methodology Version History

| Version | Date          | Changes                                                                                                                       |
|---------|---------------|-------------------------------------------------------------------------------------------------------------------------------|
| v1      | 2026-04-08    | Initial: 5 stages, modes, end conditions                                                                                      |
| v2      | 2026-04-09 AM | Added stage tracking fields, task_type, artifact verification                                                                 |
| v3      | 2026-04-09 PM | Added item hierarchy, computed epic readiness, no-task-creation rule                                                          |
| v4      | 2026-04-09 PM | Added stage ALLOWED/FORBIDDEN lists, scaffold vs implement table                                                              |
| v5      | 2026-04-09 PM | Added integration requirement: implement must wire into runtime                                                               |
| v6      | 2026-04-09 PM | Bridge module pattern, commit-based stage tracking, research cost stage, integration point template, compliance checker fixes |

## Relationships

- **SOURCES** [[openarms-readme|OpenArms Readme]] — OpenArms is the project where these methodology bugs were discovered and fixed
- **RELATES TO** [[agent-evolution|Agent Evolution]] — First day of autonomous agent operation
- **RELATES TO** [[quality-assurance|Quality Assurance]] — Bug tracking, stage gates, compliance checking
- **RELATES TO** [[shared-workspace|Shared Workspace]] — File loss, git safety rules
- **RELATES TO** [[agent-observability|Agent Observability]] — Stream aggregation, stage tracking, compliance reports

## Key Takeaways

1. **Stage tracking is mandatory** — binary status insufficient; each stage needs percentage readiness and artifacts
2. **Parent items derive from children** — epics cannot be set directly; status computed automatically
3. **Agent execution only, not task creation** — operator owns backlog management
4. **Commit immediately** — untracked files are fragile in shared workspaces
5. **Stage boundaries explicit** — ALLOWED/FORBIDDEN lists prevent scope creep
6. **Integration requirement** — implement must wire into runtime, not just pass tests
7. **Observability first** — raw JSON logs unusable; require aggregation and reporting

## Backlinks

[[openarms-readme|OpenArms Readme]]
[[agent-evolution|Agent Evolution]]
[[quality-assurance|Quality Assurance]]
[[shared-workspace|Shared Workspace]]
[[agent-observability|Agent Observability]]
[[methodology-version-history|Methodology Version History]]
