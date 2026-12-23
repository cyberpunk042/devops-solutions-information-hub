---
title: "Synthesis — Methodology Standards Founding Note (2026-04-11): Standards + Exemplar per Artifact Type, Agent-Compliance Diagnosis, Operations-vs-Design Plans, and the Approved Four-Epic Structure"
aliases:
  - "Synthesis — Methodology Standards & Agent Compliance Framework Founding Directive (2026-04-11)"
  - "Directive — Methodology Standards & Agent Compliance Framework (2026-04-11)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: directive-2026-04-11-methodology-standards-founding
    type: directive
    file: raw/notes/2026-04-11-methodology-standards-directive.md
    title: "Directive: Methodology Standards & Agent Compliance Framework (2026-04-11, 72 lines)"
    description: "The founding note of the Methodology Standards Initiative, captured verbatim: establish standards + an example document per artifact type; validate structural minimums automatically; the agent-compliance diagnosis (AI ignores methodology 'mostly do to comfusion and broadness vs generic and order of thigs and start and ending and format used'); the operations-plan-vs-design-plan distinction; the 'magic tricks' of structural formatting; the CLAUDE.md-as-control-surface question; the OpenArms methodology.yaml handed over explicitly as 'a first draft... full of random or hardcoded specific stuff... we want better'; four brainstorm clarifications (second-brain scope, dynamic artifact chains, compliance-as-work-in-progress, deferred magic tricks); and the approved four-epic structure (A: Artifact Type System, B: Portable Methodology Engine, C: Agent Compliance Framework, D: Standards-by-Example) with 'Absolutely all 4 of them and with the most effort and complexity point.'"
    ingested: 2026-04-11
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - methodology
  - meta-methodology
  - agent-compliance
  - standards-by-example
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - "[[src-2026-04-11-methodology-standards-initiative-feedback|Synthesis — Operator Feedback (2026-04-11): Hardcoded the Solution + Massive Standards Gap]]"
      - "[[src-2026-04-11-13-methodology-standards-documentation-standards-decision-queue-directives|Synthesis — Operator Directive Cluster (2026-04-11 → 2026-04-13)]]"
      - "[[hardcoded-instances-fail-build-frameworks-not-solutions|Lesson — Hardcoded Instances Fail: Build Frameworks, Not Solutions]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-09-methodology-framework-and-standards-research-directives|Synthesis — Operator Directives (2026-04-09): The Flexible Methodology Framework Mandate]]"
      - "[[methodology-standards-initiative-gaps|Concept — Methodology Standards Initiative: Gap Analysis]]"
      - "[[methodology-standards-initiative-honest-assessment|Concept — Methodology Standards Initiative: Honest Assessment]]"
---

# Synthesis — Methodology Standards Founding Note (2026-04-11)

## Summary

This page restores the **standalone provenance** of the founding note of the Methodology Standards Initiative: `raw/notes/2026-04-11-methodology-standards-directive.md` (72 lines, verbatim operator words + logged interpretation + approved epic structure). Its content had previously been consumed only *through* two other syntheses — as Directive 1 inside the [[src-2026-04-11-methodology-full-directive-log|full directive log]] and as one of three entries inside the [[src-2026-04-11-13-methodology-standards-documentation-standards-decision-queue-directives|2026-04-11→13 directive-cluster synthesis]] — leaving this raw file with no direct `file:` reference of its own. Per the L0-sacrosanct convention the raw file is not amended; this synthesis quotes the operator verbatim and registers what the note contains.

**The founding mandate, in the operator's words:** "we need to establish a strong method of work with the Wiki LLM structure and Methodology structure and execution and we need to establish standards for everything with example of document on top of the standards documents for each artifact type." The purpose clause follows immediately: "This way not agent must always meet a model and we can even automatic / validate that the structure and a minimum is meet at least" — i.e., standards are not documentation taste but **enforcement inputs**: an agent must meet a model, and the structural minimum should be machine-checkable.

**The compliance diagnosis** is the note's most reusable content: the AI "keep[s] ignoring in certain cases even completely the directives given from the methodlogy but its mostly do to comfusion and broadness vs generic and order of thigs and start and ending and format used" — confusion, broadness-vs-generic, ordering, start/end, and format as the named failure causes. The note also records that "magic tricks" of structural formatting (content division, imbrication) "strangely serve a purpose" but are deferred ("That would break you right now..."), and that compactness has a sweet spot: "the more compact the harder but also when too large naturally can lead to confusion."

**Operations plan vs design plan** is separated here for the first time: operations are "basically jsut a todo list... that could at the very least be a dumber agent maybe, done on the fly in process," while "a real plan in methodlogy is not brainless robotic operations.. its much more complex than this." The note demands both be "properly define[d]... for each documents."

**The handover warning is explicit and load-bearing.** The OpenArms `methodology.yaml` is cited as the thing to look at — and then immediately disclaimed: "(We need to re-use this but do the best solution, clearly this one was a first draft and its full of random or hardcoded specific stuff... we want better....)" This is the exact warning the same-day sprint later violated (see [[src-2026-04-11-methodology-standards-initiative-feedback|the hardcoding correction]]), and the origin quote behind the validated lesson [[hardcoded-instances-fail-build-frameworks-not-solutions]].

**The four brainstorm clarifications** (verbatim in the note) fix the scope: (Q1) "BOTH.. REMEMBER WE ARE THE SECOND BRAIN.. NOT ONLY WILL WE SHOW THE WAY, WE WIL SHOW HOW TO HARNESS IT AND HOW TO INFORCE IT"; (Q2) the artifact chain is "dynamic," flattened-by-the-agent, missing order and dependencies — "We are talking multiple EPICs here"; (Q3) compliance is "a work in progress" the wiki must solve HERE "before fleet and openarms have to solved them individually"; (Q4) the magic-tricks discussion is deferred. The note closes with the **approved epic structure** — A: Artifact Type System, B: Portable Methodology Engine, C: Agent Compliance Framework, D: Standards-by-Example ("The wiki eats its own cooking") — and the effort directive: "Absolutely all 4 of them and with the most effort and complexity point. do we give them their appropriate room in our level of effort." The logged corrections section records six agent-side misunderstandings (flattened chain, treating the OpenArms YAML as the answer, framing compliance as broken, single-task compression, the wiki-as-laboratory role, and the unteachable-cold nature of the formatting tricks).

> [!info] Source Reference
>
> | Field | Value |
> |-------|-------|
> | **Raw note** | `raw/notes/2026-04-11-methodology-standards-directive.md` (72 lines) |
> | **Type** | Operator founding directive (verbatim + logged interpretation + approved epic structure) |
> | **Date** | 2026-04-11 |
> | **Referenced inside** | [[src-2026-04-11-methodology-full-directive-log|full directive log]] (Directive 1) · [[src-2026-04-11-13-methodology-standards-documentation-standards-decision-queue-directives|directive-cluster synthesis]] (entry 1) |

## Key Insights

1. **Standards are enforcement inputs, not documentation.** The founding purpose clause — "not agent must always meet a model and we can even automatic / validate that the structure" — establishes that every standard defined by the initiative must ship with a validation rule. This is why Epic D (Standards-by-Example: "every standard we define must ship with a gold-standard exemplar that passes its own rules") is a compliance requirement, not a style preference.

2. **The compliance diagnosis names five mechanism classes.** Confusion, broadness-vs-generic, ordering, start/end definition, and format are the operator's named causes of agent methodology-ignoring. Everything downstream — CLAUDE.md structural patterns, enforcement hooks, skill injection (Epic C) — is a response to these five, which makes them the earliest statement of the wiki's agent-compliance theory.

3. **The anti-harding warning predates the violation by hours.** The parenthetical "its full of random or hardcoded specific stuff... we want better" was given in the founding note itself. The same-day sprint that re-emitted the OpenArms values as a "generic" framework (9 models, 5 stages, 17 types) disobeyed an instruction that was already on the record — which is precisely why [[src-2026-04-11-methodology-standards-initiative-feedback|the correction note]] quotes the warning back at the agent.

4. **Operations vs design plans is a two-agent-split design.** The note suggests operations execution "could at the very least be a dumber agent," while a real plan "is much more complex" — an early argument that methodology work should be decomposed by *plan type*, matching the later model-selection vocabulary (cheap sequential executor vs reasoning planner).

5. **The wiki is the laboratory, projects are the consumers.** Clarification Q3 states the cross-ecosystem contract explicitly: solve compliance problems here "before fleet and openarms have to solved them individually" — the same prove-then-consume cascade the ecosystem later formalized.

## Relationships

- FEEDS INTO: [[src-2026-04-11-methodology-standards-initiative-feedback|Operator Feedback (2026-04-11)]] — the same-day corrections measured this founding note against the sprint output
- FEEDS INTO: [[src-2026-04-11-13-methodology-standards-documentation-standards-decision-queue-directives|Directive Cluster (2026-04-11 → 2026-04-13)]] — this note is entry 1 of that cluster, now with standalone provenance
- FEEDS INTO: [[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail]] — the origin quote of the framework-vs-instance rule is in this note
- RELATES TO: [[src-2026-04-09-methodology-framework-and-standards-research-directives|2026-04-09 Framework Mandate]] — the research-first method this founding note builds on
- RELATES TO: [[methodology-standards-initiative-gaps|Gap Analysis]] · [[methodology-standards-initiative-honest-assessment|Honest Assessment]] — the two assessment concepts derived from this directive chain

## Backlinks

[[Operator Feedback (2026-04-11)]]
[[Directive Cluster (2026-04-11 → 2026-04-13)]]
[[Hardcoded Instances Fail]]
[[2026-04-09 Framework Mandate]]
[[Gap Analysis]]
