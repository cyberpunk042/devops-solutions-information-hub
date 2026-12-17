---
title: "Readiness vs Progress + Three PM Levels Directive — 2026-04-12"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
created: 2026-04-12
updated: 2026-12-12
sources:
  - id: 2026-04-12-readiness-progress-pm-levels-directive
    type: note
    file: raw/notes/2026-04-12-readiness-progress-pm-levels-directive.md
tags:
  - operator-directive
  - readiness-vs-progress
  - pm-levels
  - sdlc
  - harness-versions
  - 2026-04-12
---

> [!abstract] Summary
> This operator directive from 2026-04-12 establishes the dual-dimensional tracking model: **Readiness** (definition completeness on the SDLC left side) vs **Progress** (execution completeness on the SDLC right side). They evolve in parallel until converging at 100%, with 99→100 reserved for human adversarial review. The directive also outlines three PM levels: Wiki LLM (Level 1), Fleet System (Level 2), and Full PM Tool (Level 3), each corresponding to increasing harness versions with progressively stronger SDLC enforcement.

> [!info] Reference Card
> - **Directive Date:** 2026-04-12
> - **Type:** Operator directive — readiness vs progress, three PM levels
> - **Scope:** Two-dimensional tracking model, PM tier architecture, harness version progression
> - **Key Requirement:** Readiness must advance before progress; 99→100 requires human adversarial review

## Summary

The directive establishes two core concepts:

### Readiness vs Progress — Two-Dimensional Tracking

**Readiness** measures definition completeness (SDLC left side: requirements, design, planning). **Progress** measures execution completeness (SDLC right side: implementation, testing, delivery).

- They evolve in **PARALLEL** — readiness advances first, unblocks progress, then they converge toward 100%
- Tightly coupled toward the end — last percentages require both readiness and progress to converge
- **99→100 = HUMAN ONLY**. Adversarial review required before delivery
- Systems/harnesses must know when to delegate upward to human judgment

### Three Levels of PM Management

1. **Level 1: Wiki LLM** (project-level, in-repo)
   - CLAUDE.md directives, wiki backlog, methodology.yaml
   - Solo agent with directives
   - Barely enforced
   - Harness v1

2. **Level 2: Fleet System** (Mission Control / Ops / Kanban)
   - OpenFleet orchestrator, immune system, contribution gating, MCP tool blocking
   - Multi-agent
   - Can adhere properly to SDLC and methodologies
   - Harness v2

3. **Level 3: Full PM Tool** (DSPD / Plane)
   - Full SCRUM/agile, all projects visible
   - Time tracking, advanced integrations, group calls
   - Complete tool chains, recorded in time
   - Harness v3

### Harness Version Progression

- **v1** = standalone, Wiki LLM + second brain only, CLAUDE.md enforcement, barely bulletproof
- **v2** = harness with SDLC adherence, proper methodology + wiki usage enforcement
- **v3** = full SDLC integration, Plane/DSPD integration, complete traceability

### Frontmatter Fields

- All fields should be documented: what they mean, when required, what they enable
- Fields enable: automation, control, observability, advanced features
- Distinction between "needed" and "suggested" fields is important

## Verbatim Operator Words (Sacrosanct)

### Readiness vs Progress

> "I am pretty sure we also need to clarrify readiness vs progress on a task an epic a milestone and a module and a task and whatnot, so that its clear all the requirement of which and what mean what.."

> "Like readiness is one side of the sdlc and the progress is the other where after the information and definitions was ready to start working on / from. I dont know if I explained that well... but basically openfleet already does this and gate on task_readiness and then the task_progress can advance as after finished definition an Epic for example can start to be worked on iteratively to make advanced the progress after the readiness as already reached a certain stage that free / unblock the possibility to start doing work, and they evolving in paralelel till its more tightly coupled toward the last percentages."

> "99 to 100 can only be done by a human and a task must always be reviewed adverserially before being delivered. and systems or harnesses must know their responsabilities and when to delegate to the upper when present and for what is appropriate."

> "It all traceability and allow to enforce better the methodologies."

### Three Levels of PM

> "Lets remember they are also at least three level of PM. there the project level wiki LLM, there is the potential openfleet system (Mission control / Ops / Kanban Board) wrapping itself over it and the openarms arness and there is the dspd / Plane / The fulll project management tool with full SCRUM and agile capabilities and a real surfae not only for currenlty working on work but for all project and all levels and recorded in time and enable advanced integrations that complete tool chains and goup calls."

> "Openarms harness in standalone will only wotk with the Wiki LLM in the repo and the second brain / information-hub, and again barely,, you can enforte to some degree with the directives in the Claude file and such but its not bulletproof, if you enable the harness-v2 now at least you have a chance to at least adhere properly to the sdlc and methodologies and usage of LLM wiki and what it teaches (and what the second brain teaches -and instaured as a good source / ref). (maybe not sdlc yet in openarms through but eventually with the harness v3, it should, we will explain why and when to use and help with proper use of v1 vs v2 vs v3)"

> "So yeah through level of PM management that will interconnect and offer different degree and levels of capabilities / power / usable potential / scalability."

> "its important that we have and explain all the field that is 'needed' / suggested and enable advanced features and automations and control and observability"

## Key Insights

> [!tip] Readiness unblocks Progress
> Readiness measures definition completeness on the SDLC left side. Progress measures execution completeness on the right side. Readiness must advance before work begins; it unblocks progress.

> [!tip] They evolve in parallel
> Readiness and progress do not happen sequentially. They evolve in parallel until converging at 100%. This allows early work to begin while definitions continue to be refined.

> [!warning] 99→100 requires human adversarial review
> The final 1% can ONLY be done by a human. Systems/harnesses must delegate to human judgment for final delivery. This is non-negotiable.

> [!note] Harness version progression
> v1 (standalone, Wiki LLM) → v2 (SDLC adherence, methodology enforcement) → v3 (full SDLC integration, Plane/DSPD, complete traceability). Each version adds stronger enforcement capabilities.

## Relationships

- **BUILDS ON:** [[src-2026-04-08-user-directive-ingestion-queue]] — ingestion queue processes operator directives
- **RELATES TO:** [[src-2026-04-08-user-directive-integration-vision]] — integration vision includes harness progression
- **RELATES TO:** [[src-2026-04-11-methodology-full-directive-log]] — methodology governs SDLC stages
- **RELATES TO:** [[src-2026-04-12-structural-cleanup-directive]] — structural cleanup affects PM tier architecture
- **RELATES TO:** [[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys]] — modes operate within PM tier constraints

## See Also

- [[src-2026-04-08-user-directive-ingestion-queue]] — Operator directive ingestion pipeline
- [[src-2026-04-08-user-directive-integration-vision]] — Integration vision and harness design
- [[src-2026-04-11-methodology-full-directive-log]] — Full methodology directive log
- [[src-2026-04-12-structural-cleanup-directive]] — Structural cleanup directive
- [[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys]] — Modes as action personas

---

*Page synthesized from `raw/notes/2026-04-12-readiness-progress-pm-levels-directive.md` on 2026-12-12.*
