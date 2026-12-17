---
title: "Synthesis — OpenFleet Methodology — Five-Stage Task Lifecycle"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: openfleet-methodology-scan
    type: documentation
    url: https://github.com/openfleet/openfleet
    file: raw/articles/openfleet-methodology-scan.md
    description: "Deep research scan of OpenFleet's methodology system, documenting the five-stage task lifecycle (CONVERSATION → ANALYSIS → INVESTIGATION → REASONING → WORK), agent identity onion architecture, and cross-document relationship patterns."
    ingested: 2026-04-09
tags:
  - methodology
  - agent-workflow
  - task-lifecycle
  - openfleet
  - ai-agents
  - 2026
  - source-synthesis
---

# Synthesis — OpenFleet Methodology — Five-Stage Task Lifecycle

## Summary

OpenFleet implements a **five-stage task methodology** that structures AI agent work into deliberate cognitive phases: CONVERSATION, ANALYSIS, INVESTIGATION, REASONING, and WORK. This methodology enforces structural prevention by blocking tools outside their designated stages, ensuring agents follow proper workflow discipline. Combined with an 8-layer agent identity onion architecture and a cross-document relationship system, the methodology creates a predictable, auditable, and scalable agent operations framework.

## Key Insights

**1. Stage-gated workflow prevents premature action.**

Every task progresses through five cognitive stages. Each stage has explicit MUST/MUST NOT/CAN lists that control tool availability. The MCP tools enforce this at the infrastructure level:
- `fleet_commit` blocked in CONVERSATION stage only (should be stages 2-5)
- `fleet_task_complete` blocked in all stages except WORK

This is "Line 1 anti-corruption" — structural prevention, not just policy.

**2. Agent identity follows an 8-layer onion architecture.**

Each agent has a structured file set with deliberate injection order:
```
IDENTITY.md   (who you are, deepest grounding)
SOUL.md       (values, 10 anti-corruption rules)
CLAUDE.md     (role rules, max 4000 chars)
TOOLS.md      (chain-aware tool reference, generated)
AGENTS.md     (colleague knowledge, generated)
context/      (dynamic fleet state + task data, every 30s)
HEARTBEAT.md  (action protocol, outermost behavioral instruction)
```

**3. Documentation is organized in three layers.**

OpenFleet uses a deliberate documentation hierarchy:
- Layer 1: Wiki (LLM-friendly, planning-first with YAML frontmatter)
- Layer 2: Docs (front-facing, architecture and systems reference)
- Layer 3: Code Docs (inner, collocated with code)

**4. Knowledge map enables intent-driven context injection.**

A metadata system controls what content gets injected into agent context based on situation (role + stage + model + context size). Four injection profiles support different context budgets from 1K to 50K tokens while preserving methodology completeness.

## The Five Stages

### 1. CONVERSATION

**Purpose:** Understand the requirement, ask questions, extract knowledge.

**MUST:**
- Discuss, ask specific questions, identify gaps, propose understanding

**MUST NOT:**
- Write code, commit, create PRs, produce finished deliverables

**Advance when:** PO confirms understanding, verbatim requirement populated

### 2. ANALYSIS

**Purpose:** Examine what exists (codebase, architecture, dependencies).

**MUST:**
- Read and examine codebase, produce analysis document with file references

**MUST NOT:**
- Produce solutions (that's reasoning), write implementation code

**CAN PRODUCE:** Analysis documents, current state assessments, gap analysis

### 3. INVESTIGATION

**Purpose:** Research what's possible, explore multiple options.

**MUST:**
- Research solutions, explore MULTIPLE options, cite sources

**MUST NOT:**
- Decide on approach (that's reasoning), write implementation code

**CAN PRODUCE:** Research findings, option comparisons with tradeoffs

### 4. REASONING

**Purpose:** Plan the approach, create implementation plan.

**MUST:**
- Decide approach from all inputs, produce plan referencing verbatim

**MUST NOT:**
- Start implementing, commit code

**Required:** Contributions from specialists arrive here before WORK

### 5. WORK

**Purpose:** Execute the confirmed plan.

**Required tool sequence:** `fleet_read_context` → `fleet_task_accept` → `fleet_commit(s)` → `fleet_task_complete`

**MUST NOT:** Deviate from plan, add unrequested scope, skip tests

**Stage readiness:** Task readiness score (0-100) drives progression; PO confirms REASONING→WORK at readiness 99

## Methodology in Context

The brain injects stage-specific content (MUST/MUST NOT/CAN lists) into every agent context file. The methodology manual maps tools, skills, commands, MCP servers, and plugins to each stage. This is "ALWAYS full — never compress process."

## Agent Identity System

### The 10 Anti-Corruption Rules (in SOUL.md, sacrosanct)

Shared across all 10 agents verbatim:
1. Do not deform or summarize the PO's words
2. Do not replace words or compress verbatim
3. Do not add scope not in verbatim
4. Do not compress — reproduce full detail
5. Do not skip reading files before modifying
6. No code outside WORK stage
7. Three corrections = wrong direction (stop, ask)
8. Follow autocomplete chain
9. Ask don't guess
10. Not infallible — update assumptions

### CLAUDE.md — 8 Required Sections

1. Core Responsibility (ONE sentence)
2. Role-Specific Rules (largest, unique per role)
3. Stage Protocol (behavior per methodology stage)
4. Tool Chains (4-8 tools with chain patterns)
5. Contribution Model (gives/receives per synergy matrix)
6. Boundaries (min 3 explicit refusals with role redirects)
7. Context Awareness (both countdowns: context %, rate limit %)
8. Anti-Corruption (brief summary, reinforcement)

## Documentation Production Order

Based on the path-to-live and SPEC-TO-CODE methodology:

### Phase 0: Vision + Strategy (done first, enables everything)
1. PO verbatim requirements log (sacrosanct — never paraphrased)
2. Fleet vision architecture (code-verified system map, 43 sections)
3. Fleet master diagrams (18 diagrams)

### Phase 1: Design Specifications (before any code)
4. Per-system design specs (fleet-elevation/02-31)
5. Per-subsystem specs (methodology, immune, teaching, context)
6. Strategic system designs (storm, budget, router, labor, challenge, models)

### Phase 2: Standards (before implementing per-type work)
7. Per-type quality standards (claude-md-standard, heartbeat-md-standard, etc.)
8. Master standards index

### Phase 3: Architecture Reference (code-verified, after code exists)
9. Per-system reference docs (docs/systems/01-22)
10. Architecture document (system map with interconnections)
11. SPEC-TO-CODE mapping (living alignment document)

### Phase 4: Milestone Tracking (continuously updated)
12. Milestone documents per system/feature
13. MASTER-INDEX.md
14. STATUS-TRACKER.md (source of truth, per-session updates)
15. Path-to-live (24-step ordered execution plan)

### Phase 5: Knowledge Map (after systems are understood)
16. Agent manuals (per-role manual with mission, tools, chains)
17. Methodology manual (per-stage tool/skill/command recommendations)
18. Standards manual (dense reference)
19. Module manuals
20. Cross-references.yaml (machine-readable relationship graph)
21. Intent-map.yaml (situation → injection rules)
22. Injection-profiles.yaml (context tier → depth rules)

## Cross-Document Relationship Patterns

### PO Requirements → Design Specs → Standards → Code → System Docs

Every design spec traces back to a PO requirement (quoted verbatim).
Every standard gates a specific set of spec implementations.
Every system doc is code-verified (not spec fiction).
The SPEC-TO-CODE doc bridges all three.

### Living Document Principle

Key documents are explicitly "living":
- `SPEC-TO-CODE.md` — "As specs are implemented, status changes from ❌ to ⚠️ to ✅"
- `STATUS-TRACKER.md` — last updated date, per-session changes
- `MASTER-INDEX.md` — "honest assessment of every document and milestone"
- `fleet-vision-architecture.md` — built from reading actual code, not summaries

### The "Not Live Tested = Not Finished" Rule

From MASTER-INDEX.md: "Rule: 'Not live tested = not finished.' Code existing ≠ done."
This is enforced in the milestone status symbols. A system with 90 unit tests is still
marked 🔨 (code exists) not ✅ (verified). This prevents false completion signals.

### Verbatim Preservation Chain

PO requirements flow verbatim through the system:
1. PO says something → logged verbatim in `po-vision-{date}-verbatim.md`
2. Verbatim quote appears in design spec that addresses it
3. `requirement_verbatim` field set on OCMC task (TaskCustomFields)
4. Agents read verbatim from task context
5. Fleet-ops verifies agent work AGAINST verbatim (not their interpretation)
6. SPEC-TO-CODE.md cites PO quotes to justify design decisions

## Gaps and What's Missing (as of 2026-04-07)

From SPEC-TO-CODE.md and path-to-live.md:

### Critical Blockers (before any live test)
1. **Gateway injection order not implemented** — gateway reads ONLY CLAUDE.md + context/. Does NOT read IDENTITY, SOUL, TOOLS, AGENTS, HEARTBEAT. (2-4 hours to fix)
2. **0/10 agent CLAUDE.md follow spec** — none have correct 8 sections, stage protocol, contribution model, anti-corruption (20-40 hours total)
3. **Contribution flow not built** — `fleet_contribute` MCP tool doesn't exist. Brain doesn't create contribution subtasks. (8-16 hours)

### Major Missing Systems
- Autocomplete chain builder (`autocomplete.py`) — not built
- Trail recorder (`trail_recorder.py`) — not built
- Session manager (`session_manager.py`) — not built
- Phase system (`phase_system.py`) — not built
- 5 MCP tools not built: fleet_contribute, fleet_request_input, fleet_gate_request, fleet_phase_advance, fleet_transfer
- 7/11 disease detections not implemented

### Zero Live Tests
Despite 2075+ unit tests and 23 integration tests: **zero end-to-end live tests** with real agents doing real work through the full lifecycle.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | OpenFleet Methodology Scan — Deep Research Findings |
> | **Type** | Research scan documentation |
> | **Ingested** | 2026-04-09 |
> | **Source** | `/home/jfortin/openfleet/raw/articles/openfleet-methodology-scan.md` |

## Relationships

- **ENABLES** [[openfleet|Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration]] — Foundation for agent orchestration
- **RELATES TO** [[agent-identity-patterns]] — 8-layer onion architecture
- **RELATES TO** [[multi-agent-systems]] — Production-scale deployment with governance
- **RELATES TO** [[spec-to-code-methodology]] — Cross-document relationship patterns
- **INFORMS** [[vibe-managing]] — Deterministic orchestration paradigm

## Key Takeaways

1. **Five-stage methodology** — Structured cognitive workflow with stage-gated tool access
2. **Structural prevention** — MCP tools block operations outside appropriate stages
3. **8-layer agent identity** — Deliberate injection order from deepest (IDENTITY) to outermost (HEARTBEAT)
4. **Three-layer documentation** — Wiki (LLM-friendly), Docs (front-facing), Code Docs (inner)
5. **Intent-driven context injection** — Four profiles (1K-50K tokens) based on model and situation
6. **Verbatim preservation chain** — PO requirements flow unchanged through the entire system
7. **Not live tested = not finished** — Code existence alone does not mean done
8. **Cross-document relationship patterns** — Design specs → Standards → Code → System Docs

## Backlinks

[[openfleet|Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration]]
[[spec-to-code-methodology]]
[[agent-identity-patterns]]
[[multi-agent-systems]]
[[vibe-managing]]
