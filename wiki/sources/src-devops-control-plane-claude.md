---
title: "Synthesis — devops-control-plane CLAUDE.md: Agent-Governance Contract — Mandatory Reading, Workflow Routing, and the Never-/tmp Output Rule"
aliases:
  - "Synthesis — devops-control-plane CLAUDE"
  - "devops-control-plane CLAUDE.md"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: devops-control-plane-claude
    type: file
    file: raw/articles/devops-control-plane-claude.md
    project: devops-control-plane
    path: CLAUDE.md
    title: "devops-control-plane — CLAUDE.md (repo-root agent contract)"
    ingested: 2026-04-08
tags:
  - devops-control-plane
  - claude-md
  - agents-md
  - agent-governance
  - mandatory-reading
  - workflow-routing
  - file-output-rule
  - postmortems
  - immune-system
  - anti-rogue-constraints
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-devops-control-plane-architecture|Synthesis — devops-control-plane ARCHITECTURE]]"
      - "[[src-devops-control-plane-readme|Synthesis — devops-control-plane README]]"
      - "[[immune-system-rules|Immune System Rules]]"
      - "[[devops-control-plane|devops-control-plane]]"
  - verb: EVIDENCE FOR
    targets:
      - "[[immune-system-rules|Immune System Rules]]"
---

# Synthesis — devops-control-plane CLAUDE.md: Agent-Governance Contract

## Summary

The repo-root `CLAUDE.md` of the devops-control-plane project (73 lines, captured 2026-04-08 from `/home/jfortin/devops-control-plane/CLAUDE.md`) is a compact **agent-governance contract**: a hard-constraint preamble ("Read every file listed below before doing anything else. These are not suggestions."), a **MANDATORY reading list** of 21 `.agent/rules/*.md` files that must be read at session start, a **workflow-routing table** that maps task type to the correct pre-change checklist, a **file-output rule** banning `/tmp` writes outright, and a **project reference** pointing at the exploration report, 16 AI postmortems, architecture docs, and per-package READMEs. It is the third leg of the devops-control-plane capture trio in this hub: the README synthesis covers the capability tour, the ARCHITECTURE synthesis covers the structural contract, and this page covers the governance layer — the ancestor of the [[immune-system-rules|immune-system]] lineage.

> [!info] Reference card
>
> | Property | Value |
> |---|---|
> | Artifact | Repo-root `CLAUDE.md` |
> | Length / style | 73 lines; near-total enumeration (rule filenames, routing targets, output locations) |
> | Tone | Hard constraints — "not suggestions" |
> | Mandatory reading | 21 rule files under `.agent/rules/` |
> | Signature rule | **NEVER write files to /tmp** — all output inside the project |
> | Postmortem corpus | 16 `AI-POSTMORTEM-IMPORTANT-*.md` files referenced |

## The mandatory-reading block

The core mechanism is a fenced list of 21 rule files with an explicit session-start read mandate. The rule filenames are **self-describing directives**, not neutral names — each one encodes its own requirement:

- **Anti-rogue / authority rules:** `MANDATORY_READING--ANTI-ROGUE-CONSTRAINT`, `core--USER-drives-YOU-obey-STOP-means-DISCARD-your-model-ANSWER-means-ANSWER` (the operator's STOP means discard the model's answer; ANSWER means answer, don't act).
- **No-shortcut rules:** `main--NO-silent-assumptions-NO-compression-NO-fast-over-right-NO-scope-drift`, `no-abstraction--PROCESS-users-EXACT-words-NOT-your-interpretation`, `APPLY-rules-to-THIS-prompt-not-just-acknowledge-them`, `RESHAPE-RULES-INTO-AN-EXECUTION-MODEL-EVERYTIME`.
- **Investigation-before-action rules:** `ECHO-FIRST--state-the-users-request-before-acting`, `GREP-FIRST-before-any-analysis-when-user-reports-a-bug`, `READ-ALL-callers-TRACE-state-BEFORE-writing-code`, `ONE-SCOPE-find-ALL-sites-before-fixing`, `refactoring-integrity--NEVER-generate-from-memory-always-READ-then-EXECUTE`, `dont-reinvent--CHECK-existing-API-parameters-BEFORE-building-new-logic`, `KNOWLEDGE-MAP--check-README-and-agent-docs-BEFORE-guessing`.
- **Ambiguity-handling rules:** `meanings--REDO-can-mean-EVOLVE-or-REVOLVE-read-context-ASK-if-unsure`, `meanings--dont-assume-scope-of-REDO-ASK-when-ambiguous` — the contract explicitly routes ambiguous verbs to the operator instead of guessing.
- **Recovery / safety-net rules:** `STOP-CONTEXT-WAS-TRUNCATED`, `POST-CHECKPOINT-QUARANTINE--checkpoint-is-reference-NOT-direction`, `CORRECTION-ESCALATION--3-corrections-means-CORRUPTED` (three corrections in a row = the context is corrupted, escalate rather than continue).
- **Environment facts:** `THE-ADMIN-WEB-PANEL-IS-ON-PORT-8000`, `NEVER-use-tmp--all-output-goes-inside-the-project`.

The `CORRECTION-ESCALATION` rule is a concrete instance of the [[immune-system-rules|immune-system]] idea: a quantitative tripwire (3 corrections) that forces the agent to treat its own session as compromised rather than plow on.

## Workflow routing — task type → checklist

A second block routes by task type instead of dumping every rule into every session:

| Task | Target |
|---|---|
| Any code change | `.agent/workflows/before-change/common.md` |
| Backend Python | `.agent/workflows/before-change/backend.md` |
| Frontend JS templates | `.agent/workflows/before-change/frontend.md` |
| Refactoring / splitting files | the refactoring-integrity rule |
| Debugging a comparison | `.agent/workflows/debug-by-tracing.md` |
| Context truncated | `.agent/workflows/STOP-CONTEXT-WAS-TRUNCATED.md` |

This is progressive disclosure in the CLAUDE.md sense: the root file is a **router**, and the detail lives in per-task checklists loaded only when the task type matches. It is the same structural pattern the [[src-devops-control-plane-architecture|ARCHITECTURE synthesis]] documents for the codebase itself (strict boundaries, one place per concern).

## The never-/tmp file-output rule

The contract's sharpest single rule: **never write files to /tmp**; all outputs go inside the project, with an explicit location table:

| Type | Location |
|---|---|
| Reports / explorations | `.agent/docs/` |
| Plans | `.agent/plans/` |
| Specs | `.agent/specs/` |
| Workflow / process docs | `.agent/workflows/` |

The governance rationale: anything an agent writes is part of the project's audit surface. `/tmp` is ephemeral, invisible to the repo's version history, and unreviewable — output written there is output the operator can never audit. Routing reports/plans/specs into `.agent/` keeps the agent's working artifacts versioned, discoverable, and postmortem-able alongside the code.

## Project reference block

The final block points the agent at the project's evidence base: the exploration report (`.agent/docs/exploration-report.md`), **16 AI postmortems** (`.agent/workflows/failures/AI-POSTMORTEM-IMPORTANT-*.md`), architecture docs (`.agent/reference/`), and package READMEs (`src/<layer>/<domain>/README.md`). A failure corpus of that size at repo root signals the same lesson the hub's own [[immune-system-rules|immune-system]] concept page records: the rules exist because failures were catalogued first, codified second.

## Key Insights

1. **Rule filenames are the interface.** Every mandatory rule names its own requirement in the filename; the reading list is simultaneously a table of contents and a summary of the governance model.
2. **A router, not an encyclopedia.** Mandatory reading is a bounded set; task-specific checklists are loaded by routing. This matches the structural-patterns evidence that agents follow short routing rules under context pressure and fail on instruction dumps.
3. **Output locality is an audit rule, not a hygiene rule.** The /tmp ban exists to keep all agent output inside the versioned, reviewable project surface.
4. **Escalation tripwires beat persistence.** The 3-corrections rule and the truncated-context stop rule institutionalize "when in doubt, halt and ask" as machine-checkable conditions.
5. **The governance ancestor.** Per the [[src-devops-control-plane-architecture|architecture synthesis]], this file's mandatory-reading + routing + output-locality trio is the governance ancestor of the immune-system rules lineage that later appears in OpenFleet's CLAUDE.md and the hub's own operating conventions.

## Relationships

- **COMPLETES:** [[src-devops-control-plane-architecture|devops-control-plane ARCHITECTURE synthesis]] and [[src-devops-control-plane-readme|README synthesis]] — this is the third capture of the trio (governance layer).
- **EVIDENCE FOR:** [[immune-system-rules|Immune System Rules]] — the correction-escalation tripwire, truncated-context stop, and postmortem corpus are early instances of the same behavioral-security lineage.
- **RELATES TO:** [[devops-control-plane|devops-control-plane concept page]] — the governance contract sits above the layered/hexagonal structure the architecture doc describes.

*Source synthesized from `raw/articles/devops-control-plane-claude.md` (73 lines, read in full). Ingested 2026-04-08; synthesized 2026-12-19.*