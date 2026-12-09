---
title: "OpenArms Methodology YAML Reference — Stage Protocol, Task Types, and Execution Modes"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: openarms-methodology-yaml-full
    type: documentation
    url: "file://raw/articles/openarms-methodology-yaml-full.md"
    ingested: 2026-04-09
    author: openarms-agent
tags:
  - openarms
  - methodology
  - agent-workflow
  - stage-gates
  - task-hierarchy
---

# Synthesis: OpenArms Methodology YAML Reference — Stage Protocol, Task Types, and Execution Modes

## Summary

The OpenArms Methodology YAML defines a **5-stage workflow** for autonomous AI agents operating on task-based backlogs. It specifies explicit stage boundaries with ALLOWED/FORBIDDEN rules per stage, a task-type-based stage requirement matrix, item hierarchy rules (epic → module → task), and 8 execution modes ranging from fully autonomous to document-only.

This methodology emerged from early agent execution failures (April 2026) that revealed the need for:
- Stage-level progress tracking instead of binary done/not-done
- Parent item status computed from children, not manually set
- Explicit stage boundaries to prevent scope creep
- Git safety rules in shared workspaces
- Observability mechanisms for agent activity

## Key Structure

### The 5 Stages (in order)

| Stage | Readiness Range | Required Artifacts | Forbidden |
|-------|-----------------|-------------------|-----------|
| **document** | 0-25% | Wiki page with concept/feature, infrastructure mapping, gap analysis | Implementation code, new source files |
| **design** | 25-50% | Design decision doc, target config shape, interface/type sketches | Implementation code |
| **scaffold** | 50-80% | Type definitions, .env.example entries, example config snippets, empty test files with describe blocks | Business logic, test implementations |
| **implement** | 80-95% | Implementation code, passing type checks, passing lint | — |
| **test** | 95-100% | Test implementations, passing test suite, verification existing tests pass | — |

### Task Types and Required Stages

| task_type | Required stages |
|-----------|----------------|
| epic | document, design, scaffold, implement, test |
| module | document, design, scaffold, implement, test |
| task | scaffold, implement, test |
| bug | document, implement, test |
| spike | document, design (research only, no code) |
| docs | document (documentation only) |
| refactor | document, scaffold, implement, test |

### Item Hierarchy Rules

1. An **EPIC** is a container — never done by itself. Done ONLY when ALL children done AND acceptance criteria met.
2. A **MODULE** is a scoped deliverable within an epic. Same rule.
3. A **TASK** is the atomic work unit. Tasks go through stages. Done when all required stages complete.
4. **READINESS flows UPWARD**. Epic readiness = AVERAGE of children's readiness. Never set manually.
5. **STATUS flows UPWARD**: any child in-progress → parent in-progress. ALL children done → parent moves to review (not done). Parent done ONLY after human review confirms.
6. You WORK ON TASKS, not epics. To advance an epic, pick a task and complete the next stage.
7. An epic may stay in-progress for weeks. Normal.
8. When an epic has no tasks left but isn't at 100%, CREATE NEW TASKS to cover the gap.

### Task Frontmatter (Required Fields)

```yaml
status: in-progress          # draft | active | in-progress | review | done
task_type: task              # docs | spike | task | bug | refactor
current_stage: scaffold
readiness: 50
stages_completed: [scaffold]
artifacts:
  - path/to/file.ts
```

### Execution Modes

| Mode | Description | Stop | Human Review | End Condition |
|------|-------------|------|-------------|---------------|
| autonomous | Default. Works through all stages, picks next task | null | false | backlog-empty |
| full-autonomous | Skips document stage on tasks (not epics/modules) | null | false | backlog-empty |
| semi-autonomous | Stops after each task for human review | null | true | backlog-empty |
| document-only | Runs document stage only | document | false | backlog-empty |
| design-only | Runs through design stage | design | false | backlog-empty |
| scaffold-only | Runs through scaffold | scaffold | false | backlog-empty |
| plan | Alias for design-only | design | false | backlog-empty |
| custom | Ephemeral, per-run config | null | false | null |

### End Conditions

- **backlog-empty**: all tasks done or archived
- **stage-reached**: current task has reached specified stage
- **time-limit**: N hours
- **cost-limit**: $N on API calls
- **task-count**: N tasks completed

### Defaults

- Mode: autonomous
- End condition: backlog-empty
- Priority order: P0, P1, P2, P3
- Max stage retries: 2
- Commit style: conventional

## The Work Loop (14 Steps)

1. Read `wiki/backlog/tasks/_index.md` — find highest priority undone task
2. Read task file — check task_type, current_stage, stages_completed, readiness
3. Determine NEXT required stage from methodology.yaml
4. Read stage protocol
5. Execute ONLY that stage — produce ONLY artifacts for that stage
6. Update task frontmatter (current_stage, stages_completed, readiness, artifacts, status)
7. Git: stage and commit ALL changed files
8. VERIFY: re-read task file, confirm frontmatter correct
9. If more stages remain, go to step 3
10. When all stages complete: status=done, readiness=100
11. Update `_index.md` (move to Completed table)
12. Report: write completion note to wiki/log/
13. Check end condition — if not met, go to step 1
14. Final: commit remaining changes, print summary

## Stage Enforcement

- MUST NOT skip stages
- MUST NOT advance until: artifacts produced, committed, frontmatter updated, gate passes
- MUST NOT mark done unless: ALL stages in stages_completed, ALL Done When items verified, readiness=100

## Git Management

- **ONE COMMIT PER STAGE** (not per task)
- **COMMIT IMMEDIATELY** after creating files
- NEVER destructive git commands without git status first
- Conventional commit messages: `feat(wiki): T0XX stage-name — description`

## Quality Gates Per Stage

- **document**: wiki page exists with Summary + gap analysis
- **design**: decision doc exists, config shape defined, types sketched IN DOCS
- **scaffold**: types compile, .env entries added, empty test files exist
- **implement**: code compiles, lint passes
- **test**: scoped tests pass, no regressions

## Key Insights

1. **Stage-level progress tracking is mandatory** — Binary done/not-done status is insufficient. Each stage must track percentage readiness, completed stages count, and required artifacts. The schema enforces `task_type`, `current_stage`, `readiness`, `stages_completed`, and `artifacts`.

2. **Parent items derive status from children** — Epics are containers, not independent units. Their status and readiness are computed automatically from child items; agents may set status to "review" at most. A 30% ready epic is normal and expected.

3. **Agent execution is distinct from task creation** — The operator owns backlog management and task creation. Agents execute existing tasks only. Unauthorized task creation (duplicate IDs, new files) causes naming collisions and diverges from operator intent.

4. **Shared workspaces amplify git fragility** — Untracked files are easily destroyed by destructive git operations. Commit immediately after creating files and avoid destructive git commands without checking status first.

5. **Stage boundaries must be explicit, not just named** — Each stage (scaffold, implement, test) needs explicit ALLOWED/FORBIDDEN lists. Without these, scaffold produces business logic, implement becomes a no-op, and test accepts failing tests.

6. **Integration, not just tests, defines implementation completion** — "Tests pass" does not mean "feature works." Implement means the new code is wired into the runtime — at least one existing runtime file must import it. The done-when checklist must name the specific consumer file.

7. **Observability is non-negotiable** — Raw stream JSON (95% token chunks) is unreadable. The agent-report.py and agent-watch.sh wrapper aggregate tokens into one line per tool call, enabling live monitoring and post-run reports.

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
| [[openarms-readme|OpenArms Readme]] | Project entry point for OpenArms agent system |
| [[openarms-first-agent-run-findings|OpenArms First Agent Run Findings]] | Early operational experience that shaped this methodology |
| [[openarms-lesson-methodology-model-right-sizing|OpenArms Methodology Model Right Sizing]] | Refinements to methodology structure |
| [[agent-evolution|Agent Evolution]] | Four-day burst of methodology versions (v1-v6) in April 2026 |
| [[quality-assurance|Quality Assurance]] | Stage gates, compliance checking, bug tracking |
| [[agent-observability|Agent Observability]] | Token aggregation, stage tracking, compliance reports |

## See Also

- [[openarms-readme]] — Project entry point for OpenArms agent system
- [[openarms-first-agent-run-findings]] — Early operational experience
- [[agent-evolution]] — Four-day burst of methodology versions (v1-v6) in April 2026
- [[methodology-version-history]] — Complete evolution from v1 to v6 with dates and changes

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
