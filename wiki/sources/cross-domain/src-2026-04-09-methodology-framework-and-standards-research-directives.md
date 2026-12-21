---
title: "Synthesis — Operator Directives (2026-04-09): The Flexible Methodology Framework Mandate and the Research-First Method — Container-of-Models, Per-Case Standards, Research Before Brainstorm"
aliases:
  - "Synthesis — Flexible Methodology Framework + Research-First Standards Directive (2026-04-09)"
  - "Operator Directive — Methodology Framework Mandate (2026-04-09)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: directive-2026-04-09-flexible-methodology-framework
    type: directive
    file: raw/notes/2026-04-09-user-directive-flexible-methodology-framework.md
    title: "User directive — 2026-04-09 — Flexible Methodology Framework ('this model is to be flexible... contains multiple model for multiple condition based of stage[s], phase[s]')"
    description: "Verbatim directive + logged interpretation establishing the methodology framework as a CONTAINER of multiple selectable/composable/nestable/adaptable methodology models — 'top of art' work, not a single fixed pipeline."
    ingested: 2026-04-09
  - id: directive-2026-04-09-methodology-standards-research
    type: directive
    file: raw/notes/2026-04-09-user-directive-methodology-standards-research.md
    title: "User directive — 2026-04-09 — Methodology Standards & Research-First ('define methodologies and group and order and cases and the documents and artifacts... research is key')"
    description: "Verbatim directive + logged interpretation establishing per-case artifact standards (what each artifact must contain, in what order, with which approach) and mandating RESEARCH-FIRST (external standards, ecosystem patterns, LLM-agent methodology patterns) before brainstorming or design."
    ingested: 2026-04-09
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - methodology
  - meta-methodology
  - framework-vs-instance
  - research-first
  - artifact-standards
  - methodology-framework
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - "[[methodology-framework|Methodology Framework]]"
      - "[[src-2026-04-13-sdlc-methodology-layer-correction-directives|Synthesis — SDLC Is NOT Methodology / Configs Are Slop / Configs Are Drafts (2026-04-13)]]"
  - verb: BUILDS ON
    targets:
      - "[[src-2026-04-09-user-directive-openarms-methodology-yaml|Synthesis — OpenArms Methodology YAML as the Reference Model (2026-04-09 directive)]]"
      - "[[src-2026-04-13-domain-chains-bias-directive|Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-11-methodology-standards-initiative-feedback|Synthesis — Operator Feedback (2026-04-11): Hardcoded the Solution + Massive Standards Gap]]"
      - "[[methodology-is-a-framework-not-a-fixed-pipeline|Lesson — Methodology Is a Framework, Not a Fixed Pipeline]]"
---

# Synthesis — Operator Directives (2026-04-09): The Flexible Methodology Framework Mandate and the Research-First Method

## Summary

Two sacrosanct operator directives issued the same day (2026-04-09) that together constitute the FOUNDING specification of the methodology-framework initiative — the pair that later lessons and the honest assessment measure everything else against. **(1) The flexibility mandate:** "this model is to be flexible... it is to be able to contain multiple model for multiple condition based of stage[s], phase[s], or any other condition structured we need it" — the methodology is NOT a single fixed pipeline but a CONTAINER of methodology models that can be selected per-condition, combined across sequences ("follow a 3 sequences inside the methodology group and also able to take a complete other sequence / group of methodology, into whatever adapted order and ranges"), nested (a group contains sub-groups with their own sequences), and adapted (order, ranges, readiness thresholds, required artifacts configurable per model). The logged interpretation names the four things the framework must define — what a methodology model IS, how models are SELECTED (task_type, phase, domain, scale), how models COMPOSE (sequential, nested, conditional), how models are ADAPTED per-instance — and grades the work "the highest level of the system — the meta-methodology... top of art. Not shortcuts. Not lazy." **(2) The research-first standards mandate:** "we need to be able to define methodologies and group and order and cases and the documents and artifacts and what they must contain and in what order and using which way... Its not set in stone its per-case, per-size, per-type" — per-case, per-size, per-type artifact standards, with the explicit method order: research existing standards FIRST (SDLC, Agile, TOGAF, C4, ADR), research the ecosystem's own projects (openfleet, AICP, OpenArms, control-plane), research emerging LLM-agent methodology patterns (superpowers, spec-driven dev, Skills, Design.md, AGENTS.md, LLM Wiki), THEN brainstorm, THEN design — "research is key, on our projects and online" and "I told you it require a lot of research." The directive also scopes the ambition: this is NOT just about the wiki — the methodology becomes a transferable standard shared across ALL ecosystem projects.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | Two raw notes: `2026-04-09-user-directive-flexible-methodology-framework.md` (33 lines) and `2026-04-09-user-directive-methodology-standards-research.md` (37 lines) — both read in full |
> | Type | Operator/user directives (verbatim, sacrosanct) + logged interpretations |
> | Date | 2026-04-09 (same-day pair) |
> | Key claim | Methodology = a process-DEFINITION framework (container of models), built research-first, standardized per-case, and transferable across the whole ecosystem |

## Verbatim Operator Directives (Sacrosanct)

**The flexibility mandate:**

> "lets reprocess everything I told you. I this model is to be flexible. this is a very important part. it is to be able to contain multiple model for multiple condition based of stage[s], phase[s], or any other condition structured we need it.
> E.g. able to follow a 3 sequences inside the methodology group and also able to take a complete other sequence / group of methodology, into whatever adapted order and ranges and whatnot..
>
> This is not a lazy task, this is the top of art"

**The research-first standards mandate:**

> "we need to be able to define methodologies and group and order and cases and the documents and artifacts and what they must contain and in what order and using which way.
> Like this requirements spec + artifactA, B, C, d,....
> Its not set in stone its per-case, per-size, per-type of task or project or epic or module....
> The more we are clear and we have a standard we can share the better and the more we can use the norms mantality like the Skills and Design and other things like LLM WIKI and so on, the better. research is key, on our projects and online.
>
> Then we can start brainstoming... and again.. I told you it require a lot of research...."

## The Four-Face Definition (from the logged interpretation of the flexibility mandate)

> [!abstract] What the framework must define — the mandate decomposed
>
> | Face | Requirement | Directive's example |
> |------|-------------|---------------------|
> | **Model identity** | What a "methodology model" IS: a named sequence of stages with artifacts and gates | — |
> | **Selection** | How models are selected per condition: task_type, project phase, domain, scale | research / feature-dev / spike / hotfix / full-project models |
> | **Composition** | How models combine: sequential, nested, conditional branching | "follow sequence A for stages 1-3, switch to sequence B for stages 4-5"; a "full project" model containing research + feature-dev + deployment sub-models |
> | **Adaptation** | How models are adapted per-instance: order, ranges, readiness thresholds, required artifacts | "whatever adapted order and ranges and whatnot" |

## The Research-First Method (from the logged interpretation of the standards mandate)

The directive fixes an ORDER of work, not just a goal: (1) deep research on software-development methodologies and artifact standards (SDLC, Agile, TOGAF, C4, ADR named explicitly); (2) deep research on the ecosystem's existing patterns (openfleet, AICP, OpenArms, control-plane); (3) research on emerging LLM-agent methodology patterns (superpowers, spec-driven development, and the "norms mentality" — Skills, Design.md, AGENTS.md, LLM Wiki); (4) THEN brainstorm with the operator; (5) THEN design the wiki structures that support it. "Don't jump to design without research." The scope statement is explicit: "This is NOT just about the wiki... The methodology becomes a transferable standard shared between projects."

## Key Insights

1. **These two notes are the ROOT specification, not commentary.** Later artifacts in the arc — [[methodology-framework|Methodology Framework]], the [[src-2026-04-09-directive-raw-idea-flow-sfif-wiki-llm-ecosystem|raw-idea-flow synthesis]], the honest assessment, and the framework-vs-instance lessons — all measure delivered work against these two mandates. Citing the assessment or the lesson without the originating directive loses the verbatim ground truth.

2. **"Container, not pipeline" is the load-bearing metaphor.** The directive's own words — the framework must "contain multiple model for multiple condition" — are what make the later collapse-failure legible: any artifact that presents ONE sequence (even a 5-stage one with task-type subsets) as THE methodology violates the mandate by construction. The [[methodology-is-a-framework-not-a-fixed-pipeline|framework-not-fixed-pipeline lesson]] is this directive's correction arc, one day later.

3. **Research-first was a PROCESS constraint the same initiative later violated.** The 2026-04-11 "hardcoded the solution" feedback and the honest assessment both diagnose the builder skipping the operator's prescribed order (research → brainstorm → design) and rushing volume instead. The pair is worth reading as bookends: the mandate on 04-09, the violation-and-diagnosis on 04-11/04-12.

4. **Domain-as-selector was already in the air the same day.** The sibling raw note `raw/notes/2026-04-09-user-directive-domain-as-methodology-selector.md` ("domain is one of the thing we use for flexibility and different methodology and chain patterns") is the third fragment of the same 2026-04-09 flexibility thinking — selection conditions plural, not one. It is cited in synthesized form by [[src-2026-04-13-domain-chains-bias-directive|the domain-chains bias synthesis]].

5. **Transferability was scoped from day one.** The standards directive explicitly reaches beyond this wiki ("ALL work gets done across the ecosystem"), which is why the framework page carries the ecosystem-adoption sections and why the honest assessment's discoverability critique mattered — an invisible system cannot be a shared standard.

## Verification Against Live State (2026-12-20)

- [[methodology-framework|Methodology Framework]] carries all four faces as load-bearing structure (Model anatomy, Selection conditions incl. `domain`, Composition rules, Adaptation/overrides) and states "It is not itself a methodology — it is the system that CONTAINS methodologies" — the container mandate shipped as canonical vocabulary.
- [[model-methodology|Model — Methodology]] (spine) opens "The Methodology model defines a flexible FRAMEWORK... it is a system that CONTAINS multiple named methodology models" — the mandate survived the later collapse-and-correction cycle and is still carried in the spine.
- The research-first order produced a real research corpus in `wiki/sources/wiki-methodology/` (SDLC frameworks, BMAD, spec-kit, openspec, SPDD, six-file context) — steps (1)–(3) of the method verifiably ran, even though later execution (04-11) regressed.
- No wiki page previously cited these two raw notes as sources (verified 2026-12-20 via corpus grep); the interpretations existed only inside the raw captures until this synthesis.

## Open Questions

> [!question] Which later artifact count as the faithful completion of the research-first order — and was the "brainstorm THEN design" step (4)–(5) ever formally executed, or did the initiative jump to scaffolding? The honest assessment records skipped brainstorms on E004-E006; whether E001-E003's brainstorm satisfied step (4) is not recorded anywhere as of 2026-12-20. (Requires: operator recollection or the 2026-04-09/10 session logs, if they survive outside the wiki.)

## Relationships

- FEEDS INTO: [[methodology-framework|Methodology Framework]] — the canonical page these two directives specified
- FEEDS INTO: [[src-2026-04-13-sdlc-methodology-layer-correction-directives|SDLC Layer Correction Directives (2026-04-13)]] — the container mandate is what the SDLC/methodology layer separation later protected
- BUILDS ON: [[src-2026-04-09-user-directive-openarms-methodology-yaml|OpenArms Methodology YAML Reference (2026-04-09)]] — the same-day directive that installed the reference model these mandates then constrained
- BUILDS ON: [[src-2026-04-13-domain-chains-bias-directive|Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]] — cites the same-day domain-as-selector raw note; sibling fragment of the same flexibility thinking
- RELATES TO: [[src-2026-04-11-methodology-standards-initiative-feedback|Operator Feedback 2026-04-11 — Hardcoded + Gap]] — the violation-and-diagnosis bookend to these mandates
- RELATES TO: [[methodology-is-a-framework-not-a-fixed-pipeline|Lesson — Methodology Is a Framework, Not a Fixed Pipeline]] — the promoted lesson these directives grounded

---

*Synthesized 2026-12-20 from two raw notes (33 + 37 lines, both read in full). Verbatim operator quotes preserved as captured. Source-synthesis only — no maturity promotion; lesson/pattern promotion decisions belong to human review.*

## Backlinks

[[methodology-framework|Methodology Framework]]
[[SDLC Layer Correction Directives (2026-04-13)]]
[[OpenArms Methodology YAML Reference (2026-04-09)]]
[[Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]]
[[Operator Feedback 2026-04-11 — Hardcoded + Gap]]
[[Lesson — Methodology Is a Framework, Not a Fixed Pipeline]]
