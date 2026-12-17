---
title: "Synthesis — OpenArms Methodology — Staged Development, Auto-Loop, and LLM Wiki as Task Queue"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: openarms-methodology-scan
    type: documentation
    url: https://github.com/openarms/openarms
    file: raw/articles/openarms-methodology-scan.md
    description: "Deep research scan of OpenArms methodology system covering CLAUDE.md, AGENTS.md, CONTRIBUTING.md, wiki structure, and automation patterns"
    author: openarms maintainers
    published: 2026-04-09
    ingested: 2026-04-09
tags:
  - openarms
  - methodology
  - staged-development
  - auto-loop
  - llm-wiki
  - task-queue
  - agent-behavior
  - workflow-orchestration
---

# Synthesis — OpenArms Methodology — Staged Development, Auto-Loop, and LLM Wiki as Task Queue

## Summary

**OpenArms Methodology** is a comprehensive agent execution framework that treats the wiki as a first-class task queue and knowledge control surface. It implements a five-stage staged development protocol (document → design → scaffold → implement → test) enforced through protocol instructions rather than tool blocking, combined with an "infinite auto-loop" pattern where agents use the methodology to build the features that improve the methodology itself. The system emphasizes verbatim operator directives, progressive boundary context through co-located AGENTS.md files, and stage-gated commits with one commit per stage.

## Key Insights

### 1. Wiki as Task Queue and State Machine

OpenArms uses YAML frontmatter fields as a state machine for task tracking:
- `status`: `draft → active → in-progress → done → archived`
- `current_stage` + `stages_completed`: track precise progress through 5 stages
- `readiness` (0-100): derived from stage completion percentage
- `artifacts`: concrete file evidence of work done

No external board or MCP tool is required — state lives in wiki files themselves. Tasks are defined in `wiki/backlog/tasks/T001-T022.md` with 8 active epics tracking in `wiki/backlog/epics/E001-E008.md`.

### 2. Five-Stage Staged Development Protocol

The methodology enforces 5 explicit stages with hard boundaries:
| Stage | Readiness Range | What Agent Does | What Agent Produces | What Agent Must NOT Do |
|-------|----------------|-----------------|---------------------|------------------------|
| **Document** | 0–25% | Read code, understand the problem | Wiki page, gap analysis | Write implementation code |
| **Design** | 25–50% | Make decisions, define config shape | Design doc, type sketches in documentation | Write src/ files |
| **Scaffold** | 50–80% | Create the skeleton | Types, .env.example entries, empty test files | Implement business logic |
| **Implement** | 80–95% | Write the logic | Working implementation, passing compile + lint | Skip type checks |
| **Test** | 95–100% | Prove it works | Passing test suite, no regressions | Leave broken tests |

Each task type requires specific stages: `docs` needs document, `spike` needs document+design, `task` needs scaffold+implement+test, `bug` needs document+implement+test, `refactor` needs document+scaffold+implement+test. A task is NOT done until all required stages are in `stages_completed` AND readiness is 100.

### 3. The Infinite Auto-Loop Pattern

The core execution model for solo autonomous agents is self-hosting: the agent uses the methodology to build the features that make the methodology better.

**14-step work loop:**
1. Read CLAUDE.md → methodology.yaml → agent-directive.md → backlog/_index.md
2. Pick highest priority task (filter: epic/module scope, priority, dependencies; skip: done/archived/blocked)
3. Determine next required stage from methodology.yaml task_types
4. Read stage protocol from methodology.yaml
5. Execute ONLY that stage — produce ONLY the artifacts for that stage
6. Update task frontmatter (current_stage, stages_completed, readiness, artifacts, status)
7. Git: stage and commit ALL changed files — ONE COMMIT PER STAGE
8. VERIFY: re-read task file, confirm frontmatter is correct
9. If more stages remain, go to step 3
10. When all stages complete: set status "done", readiness 100
11. Update backlog index (move task to Completed)
12. Write completion log entry to wiki/log/
13. Check end condition — if not met, loop back to step 1
14. Final: commit remaining, print summary

### 4. Stage Boundaries Are Protocol-Enforced, Not Tool-Blocked

Unlike OpenFleet which enforces boundaries via MCP tools (fleet_commit blocked in wrong stage), OpenArms enforces via CLAUDE.md instructions:
- Document stage: wiki pages ONLY — no src/ files
- Design stage: design docs ONLY — no src/ files (type sketches go in documentation, not code)
- Scaffold stage: types + empty tests — NO business logic

### 5. Verbatim Operator Directive Pattern

All operator directives are stored verbatim in `wiki/log/` and referenced by date. These are treated as primary source of truth — quoted, never paraphrased. CLAUDE.md explicitly says operator directives live at `wiki/log/2026-04-08-initial-vision.md` and must never be paraphrased, diluted, or overridden.

This mirrors the verbatim logging methodology in the research wiki — the same operator established the same anti-paraphrase rule in both projects.

### 6. Progressive Boundary Context via AGENTS.md

Each major subsystem boundary has its own `AGENTS.md` file co-located with the code:
- `bundled-plugin-tree/AGENTS.md`
- `src/plugin-sdk/AGENTS.md`
- `src/channels/AGENTS.md`
- `src/plugins/AGENTS.md`
- `src/gateway/protocol/AGENTS.md`

Each `AGENTS.md` is symlinked as `CLAUDE.md` in the same directory. This provides "progressive disclosure" of context — agents load only the boundary guide relevant to the code they're touching.

### 7. Autonomy Spectrum with End Conditions

Modes as a spectrum from `full-autonomous` to `plan`:
- `full-autonomous`: Skips document stage on tasks, no human review, backlog-empty end condition
- `autonomous` (default): All stages enforced, no stops, continues until end condition
- `semi-autonomous`: Pauses after each task for human review
- `document-only` / `design-only` / `scaffold-only`: Stop after that stage
- `plan`: Alias for design-only
- `custom`: Ephemeral, per-run configuration

Pluggable end conditions: `backlog-empty`, `stage-reached`, `time-limit`, `cost-limit`, `task-count`.

### 8. read_when Doc Metadata Pattern

Docs declare their own relevance context via `read_when:` frontmatter field. Agents know when to load a doc without reading everything. Example from `docs/concepts/architecture.md`:

```yaml
---
summary: "WebSocket gateway architecture, components, and client flows"
read_when:
  - Working on gateway protocol, clients, or transports
title: "Gateway Architecture"
---
```

### 9. Gate System with Architecture Policy Isolation

Three verification levels with explicit semantics:
1. **Local dev gate**: `pnpm check` — fast loop, excludes architecture policy guards
2. **Landing gate**: `pnpm check + test + build` — for pushing to main
3. **CI gate**: workflow-specific — `check`, `check-additional` (architecture policy), `build-smoke`

The architecture policy is deliberately excluded from local dev gate to avoid friction, but enforced in CI. This is a deliberate tradeoff between developer velocity and consistency.

### 10. Skill Self-Declaration with Anti-Triggers Pattern

Each skill's frontmatter `description` field encodes:
1. What the skill does (capability)
2. WHEN to activate it (trigger conditions)
3. When NOT to use it (explicit anti-triggers)

This is a deliberate design for LLM-readable skill routing without requiring vector search. Example from `skills/github/SKILL.md`:

```yaml
description: "GitHub operations via gh CLI: issues, PRs, CI runs..."
```

## Relationships

### BUILDS_ON
- [[openarms-methodology-evolution-2026-04-09]]
- [[openarms-vision]]

### DEPENDS_ON
- [[openarms-readme]] — core platform
- [[openarms-claude]] — agent runtime integration

### RELATES_TO
- [[karpathy-claude-code-10x]] — LLM Wiki pattern inspiration
- [[agent-sdk-reference-python-claude-code-docs]] — agent execution interface

### SUPERSEDES
- None — this is a methodology reference, not an evolution

## Deep Analysis

The OpenArms Methodology represents a sophisticated integration of several emerging patterns in agentic AI development:

**LLM Wiki as Control Surface**: By using the wiki not just for documentation but as the actual task queue and state machine, OpenArms eliminates the need for external task management tools. The YAML frontmatter provides a structured, machine-readable state representation that agents can parse and manipulate programmatically. This creates a self-contained control system where the knowledge base IS the workflow engine.

**Protocol vs Tool Enforcement**: The decision to enforce stage boundaries via CLAUDE.md instructions rather than MCP tool blocking reflects a deliberate philosophy: trust the agent to follow protocol rather than restrict its capabilities. This preserves flexibility while maintaining discipline. The contrast with OpenFleet's tool-blocking approach highlights two valid philosophies — OpenArms prioritizes agent autonomy, OpenFleet prioritizes structural integrity through constraint.

**Verbatim Directive Culture**: The insistence on quoting operator directives verbatim (never paraphrasing) creates an auditable trail of intent. This pattern, borrowed from the research wiki, establishes a clear chain of authority and prevents the erosion of foundational principles through interpretation. When a directive is sacrosanct, there's no ambiguity about what the operator intended.

**Progressive Disclosure Architecture**: The co-location of AGENTS.md at subsystem boundaries creates a clean separation of concerns. Agents load only the context they need, reducing cognitive load and improving performance. This pattern scales elegantly as the project grows, avoiding the "giant context file" anti-pattern that plagues many agentic systems.

**Gate System Tradeoffs**: The explicit decision to exclude architecture policy from the local dev gate (enforced only in CI) acknowledges the tension between developer velocity and consistency. This is a pragmatic tradeoff: local development must be fast and frictionless, but merges to main must pass architectural validation. The three-tier gate system (`local → landing → CI`) provides clear visibility into where in the pipeline failures occur.

**Auto-Notification Pattern**: The practice of having long-running agents append completion notifications to their own prompt triggers — `openarms system event --text "Done: [brief summary]" --mode now` — creates immediate wake events instead of waiting for scheduled heartbeat intervals. This pattern enables responsive long-running workflows while keeping the core system simple (no complex scheduling layer).

**ClawFlow Abstraction**: The Flow layer sits above tasks, providing job-level ownership with return context. Tasks form an execution ledger; flows provide job-level semantics. This separation allows authoring layers (Lobster, TypeScript helpers, acpx) to sit above both, creating a clean separation between orchestration and execution.

## Sources

Original raw source: `raw/articles/openarms-methodology-scan.md` (745 lines, scanned 2026-04-09)
Repository: https://github.com/openarms/openarms
