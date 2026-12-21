---
title: "Synthesis — Operator Directive Cluster (2026-04-11 → 2026-04-13): The Four-Epic Methodology Standards Mandate, the Handoff-Perspective Documentation Standard, and the Decision-Queue Working Rule"
aliases:
  - "Synthesis — Methodology Standards / Documentation Standards / Decision Queue Directive Cluster"
  - "Operator Directive Cluster (2026-04-11 → 2026-04-13): Four Epics, Handoff Standard, Decision Queue"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: directive-2026-04-11-methodology-standards
    type: directive
    file: raw/notes/2026-04-11-methodology-standards-directive.md
    title: "Directive: Methodology Standards & Agent Compliance Framework (2026-04-11, 72 lines)"
    description: "The founding directive of the Methodology Standards Initiative: establish standards + exemplar documents for every artifact type, diagnose why agents ignore methodology (confusion, broadness, ordering, format), separate operations plans from design plans, and approve the four-epic structure (A: Artifact Type System, B: Portable Methodology Engine, C: Agent Compliance Framework, D: Standards-by-Example) with 'Absolutely all 4 of them and with the most effort and complexity point.' Includes four verbatim brainstorm clarifications and six logged corrections to the agent's flattened understanding."
    ingested: 2026-04-11
  - id: directive-2026-04-12-documentation-standards
    type: directive
    file: raw/notes/2026-04-12-documentation-standards-directive.md
    title: "Documentation Standards & PM Artifacts Directive (2026-04-12, 33 lines)"
    description: "The documentation-quality standard for all PM artifacts: strong scaffolds not empty templates, no rushing/cheating/shortcuts, write for ANY reader (PM, PO, client, fresh-context agent) not just the author, every artifact is at least a full handoff document, thorough metadata/header blocks/structure, impediment-ready handoff attachments, and 'Preach by example.'"
    ingested: 2026-04-12
  - id: directive-2026-04-13-decision-queue-approach
    type: directive
    file: raw/notes/2026-04-13-decision-queue-approach.md
    title: "Operator Directive: Decision Queue Approach (2026-04-13, 13 lines)"
    description: "The interaction working rule: do not dump a 73-question queue on the operator — reason through the questions first, present recommendations, and work iteratively (present reasoning → confirmation or correction → resolve → move on). Also settles the SDLC config shape: the SDLC has a YAML config (parent of methodology.yaml) plus a markdown page."
    ingested: 2026-04-13
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - methodology-standards
  - artifact-type-system
  - agent-compliance
  - standards-by-example
  - documentation-standards
  - handoff-perspective
  - pm-artifacts
  - decision-queue
  - iterative-reasoning
  - source-synthesis
relationships:
  - verb: BUILDS ON
    targets:
      - "[[src-2026-04-09-methodology-framework-and-standards-research-directives|Synthesis — Operator Directives (2026-04-09): Flexible Methodology Framework + Research-First Method]]"
  - verb: ENABLES
    targets:
      - "[[Artifact Type System]]"
      - "[[Portable Methodology Engine]]"
      - "[[Agent Compliance Framework]]"
      - "[[Standards-by-Example]]"
  - verb: FEEDS INTO
    targets:
      - "[[methodology-standards-initiative-gaps|Methodology Standards Initiative — Gap Analysis]]"
      - "[[src-2026-04-11-methodology-standards-initiative-feedback|Synthesis — Methodology Standards Initiative Feedback (2026-04-11)]]"
      - "[[when-to-use-milestone-vs-epic-vs-module-vs-task|Decision — When to Use Milestone vs Epic vs Module vs Task]]"
  - verb: RELATES TO
    targets:
      - "[[Session Handoff Standards]]"
      - "[[hardcoded-instances-fail-build-frameworks-not-solutions|Lesson — Hardcoded Instances Fail: Build Frameworks Not Solutions]]"
      - "[[src-2026-04-12-13-wiki-quality-sweep-and-reorg-directives|Synthesis — Operator Directive Cluster (2026-04-12/13): Wiki Quality Sweep and Reorganization]]"
---

# Synthesis — Operator Directive Cluster (2026-04-11 → 2026-04-13): The Four-Epic Methodology Standards Mandate, the Handoff-Perspective Documentation Standard, and the Decision-Queue Working Rule

## Summary

Three sacrosanct verbatim operator directives from the 2026-04-11 → 2026-04-13 methodology-standards arc, none of which had a matching `wiki/sources/src-*` page (their content lives inside the initiative's concept pages and epic pages, but the raw directives themselves were never registered as sources). Together they define the arc's three load-bearing moves. **(1) The mandate** (2026-04-11): establish standards plus an exemplar document for every artifact type, diagnose agent non-compliance as a format/ordering/breadth problem rather than a capability problem, separate operations plans (deterministic todo lists) from design plans (complex analysis), and approve the four-epic structure — Artifact Type System, Portable Methodology Engine, Agent Compliance Framework, Standards-by-Example — with the operator explicitly rejecting compression ("Absolutely all 4 of them and with the most effort and complexity point"). The note also carries four verbatim brainstorm clarifications and six logged corrections, the sharpest being that the artifact chain is a stage-ordered dependency graph that varies by domain, not a flat list. **(2) The documentation standard** (2026-04-12): every PM artifact must be written from a handoff/deviation perspective — thorough enough that a PM, PO, client, or fresh-context agent can continue from zero context — with strong scaffolds (not empty templates), thorough metadata, impediment-ready handoff attachments, and "Preach by example." **(3) The working rule** (2026-04-13): the decision-queue approach — the agent reasons through open questions itself and presents recommendations iteratively instead of dumping 73 questions on the operator; plus the settled SDLC config shape (YAML parent config + markdown page). The arc's downstream shape is verifiable in the vault: the four epics exist as backlog pages that cite this directive directly, the gap analysis and honest assessment operationalize it, and the same-day violation-and-diagnosis feedback notes ([[src-2026-04-11-methodology-standards-initiative-feedback|Synthesis — Methodology Standards Initiative Feedback]]) record the first sprint breaking the "no hardcoding" rule the mandate itself had already stated.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Sources | `raw/notes/2026-04-11-methodology-standards-directive.md` (72 lines) · `raw/notes/2026-04-12-documentation-standards-directive.md` (33 lines) · `raw/notes/2026-04-13-decision-queue-approach.md` (13 lines) — all read in full |
> | Type | Operator directives (verbatim, logged BEFORE acting) |
> | Dates | 2026-04-11 → 2026-04-13 |
> | Arc | Methodology Standards Initiative: mandate → documentation standard → working rule |
> | Key claim | Standards + exemplars + validated structure make methodology enforceable on agents; every document is a handoff document; the agent reasons first and brings recommendations, not question dumps |

## Verbatim Operator Directives (Sacrosanct)

### 1 · The four-epic mandate (2026-04-11)

> "we need to establish a strong method of work with the Wiki LLM structure and Methodology structure and execution and we need to establish standards for everything with example of document on top of the standards documents for each artifact type."

> "This way not agent must always meet a model and we can even automatic / validate that the structure and a minimum is meet at least."

> "I have the proper that agent are working with the methodlogy and they dont work well, the AI keep ignoring in certain cases even completely the directives given from the methodlogy but its mostly do to comfusion and broadness vs generic and order of thigs and start and ending and format used"

> "There are ways of work and even kindda magic tricks that strangely serve a purpose like properly deviding content or imbricating."

> "There is also a difference between operation / operations plan and design plan.. where the operations its basically jsut a todo list... that could at the very least be a dumber agent maybe, done on the fly in process or clearly state that this highly broken down tiny piece has to be executed exatly like this, like clear todo of sequential operations and validation."

> "A real plan in methodlogy is not brainless robotic operations.. its much more complex than this..."

> "(We need to re-use this but do the best solution, clearly this one was a first draft and its full of random or hardcoded specific stuff... we want better....)"

> "Its important how we configure the claude file to use the second brain when its present on the machine and how we shape it into adhering to methodologies of work instead of rush or waterfall or mockup mode.."

Brainstorm clarifications (verbatim): scope is "BOTH.. REMEMBER WE ARE THE SECOND BRAIN.. NOT ONLY WILL WE SHOW THE WAY, WE WIL SHOW HOW TO HARNESS IT AND HOW TO INFORCE IT AT THE MULTIPLE LEVEL AND VALIDATE AND CHOSE THE GRANULARITY, WE WILL DEFINE EVERYTHING...."; the artifact chain is "dynamic and that sometimes thsoe are generic and sometimes those are speficics... you ommited the order and dependencies... We are talking multiple EPICs here."; compliance "was a work in progress and there are failure and we are here to help and solve all the problems before fleet and openarms have to solved them individually."

Epic approval (verbatim): "Absolutely all 4 of them and with the most effort and complexity point. do we give them their appropriate room in our level of effort."

### 2 · The documentation standard (2026-04-12)

> "yeah but a strong skaffold, not just empty template... something ready to work with and evolve and get to higher readiness."

> "Take your time, there is no rush. we can do it one Epic at the time."

> "ONE important to remember the AI to take his time to do this right, to not rush, to not cheat, hack or take shortcut."

> "TWO that when we create document when we do PM work in general we dont just think from our context, from our perspective but always from a possible handoff or need to deviate possibility perspective, this is why the documentation and artifacts have to be thorough and following high standard and not being one sided and for the self document but for anyone, including the PM and the PO and possibly even the client."

> "This include the custom field / annotations and metadata and header blocks. and structure (indents, title marker, etc...)"

> "We make those document not in fear that we will lose context but in the feel that anyone could follow along and understand from their pespective."

> "DO those documents are at least at the level of a full handoff artifact."

> "and sometimes when a task block for impediment or not its possible to attach / ref an handoff document so that if its taking back later and the context as changed or is fresh its availale to more easily resume on top the of other already required with high standard documents."

> "Preach by example."

### 3 · The decision-queue working rule (2026-04-13)

> "There is no format for me to answer..... lets do it iteratively here and you can do your own reasoning on them first..."

> "I can already tell you that sdlc sure has a yaml,,, it the parent of the methodology config... it has a config file and a markdown page.. of course how do you want to define the sdlc otherwise ?"

## Key Insights

1. **The compliance diagnosis is structural, not behavioral.** The mandate's core observation is that agents ignore methodology "mostly do to comfusion and broadness vs generic and order of thigs and start and ending and format used" — i.e., non-compliance is mostly a property of how instructions are formatted, ordered, and scoped, which is why the fix is an Agent Compliance Framework epic (structural CLAUDE.md patterns, hooks, validation) rather than more rules.

2. **Operations plan ≠ design plan is a type-system distinction.** The directive separates a deterministic sequential checklist (possibly executed by "a dumber agent," with explicit validation steps) from a design plan ("much more complex than this"). This distinction became one of the highest-leverage type definitions in the [[e003-artifact-type-system-requirements|E003 Artifact Type System requirements]], where it is named "the critical missing types."

3. **The four-epic structure was approved uncompressed.** Epic A (Artifact Type System — definition, template, exemplar, validation rules per type, generic-vs-specific dimension), Epic B (Portable Methodology Engine — a generic methodology.yaml not hardcoded to any stack), Epic C (Agent Compliance Framework — "how to make agents actually follow this"), Epic D (Standards-by-Example — every standard ships a gold-standard exemplar that passes its own rules). The operator's approval clause forbade compression: "Absolutely all 4 of them and with the most effort and complexity point."

4. **The anti-hardcoding clause preceded the violation.** The mandate already warned that the OpenArms `methodology.yaml` was "a first draft... full of random or hardcoded specific stuff... we want better" — yet the same-day sprint re-emitted hardcoded instances, which the operator caught in the follow-up feedback notes. The lesson page [[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail — Build Frameworks Not Solutions]] cites this directive as its primary operator-directive source.

5. **The artifact chain is a graph, not a list.** The logged corrections record the flattening error: artifacts are stage-ordered, have dependencies, vary by domain/context, and have multiplicity per stage ("Like what if I am in domain X or Z or B an whatnot... you have to think of this."). This directly shaped the chains-by-model and chains-by-domain pages.

6. **Every PM artifact is a handoff document.** The documentation standard's test is cold-start comprehensibility: "not in fear that we will lose context but in the feel that anyone could follow along and understand from their pespective" — for the PM, the PO, possibly the client, and any fresh-context agent. Strong scaffolds ("ready to work with and evolve and get to higher readiness"), thorough metadata/header blocks, and consistent structure are required, not optional.

7. **Impediment-ready attachments are part of the standard.** Task blocks may attach a handoff document so that when work resumes later — with changed or fresh context — the resuming party can pick up "on top the of other already required with high standard documents." This is the resumption mechanism the [[Session Handoff Standards]] page later formalized.

8. **The decision-queue rule inverts the question flow.** With 73 open questions on the table, the operator refused to be the router: "lets do it iteratively here and you can do your own reasoning on them first." The working rule is agent-reasoning-first, recommendation-presented, operator-confirm-or-correct, one item at a time. This is the same principle the later [[src-2026-04-15-directive-answer-then-present-or-ask|answer-then-present-or-ask directive]] generalized.

9. **The SDLC config shape was settled by this directive.** "sdlc sure has a yaml,,, it the parent of the methodology config... it has a config file and a markdown page" — the SDLC sits above methodology.yaml as parent config, with both machine-readable YAML and human-readable markdown. This is why `wiki/config/sdlc-profiles/` and the methodology config are separate layers.

10. **Provenance note.** These three notes sat in `raw/notes/` without any `wiki/sources/src-*` page or `file:` reference in `wiki/sources/` until this synthesis (verified by vault-wide grep on 2026-12-20). The 2026-12-18 sweep commit (`2caee80`) deleted ~200 older source pages, including predecessors of these; the initiative's concept pages (gap analysis, infrastructure, honest assessment) and the E003–E006 epic pages cite the raw notes directly, but no source-synthesis page did. This cluster page registers the raw directives as first-class sources without duplicating the concept-page content.

## Relationships

- BUILDS ON: [[src-2026-04-09-methodology-framework-and-standards-research-directives|Synthesis — Operator Directives (2026-04-09): Flexible Methodology Framework + Research-First Method]] — the 04-09 founding mandates (framework-as-container, research-first) that the 04-11 mandate operationalizes into four epics
- FEEDS INTO: [[methodology-standards-initiative-gaps|Methodology Standards Initiative — Gap Analysis]] — the gap inventory is organized by these four epics and cites this note
- FEEDS INTO: [[src-2026-04-11-methodology-standards-initiative-feedback|Synthesis — Methodology Standards Initiative Feedback (2026-04-11)]] — the same-day violation notes measure the sprint against this mandate's anti-hardcoding clause
- RELATES TO: [[hardcoded-instances-fail-build-frameworks-not-solutions|Lesson — Hardcoded Instances Fail: Build Frameworks Not Solutions]] — the lesson whose primary operator-directive source is the 04-11 mandate
- RELATES TO: [[when-to-use-milestone-vs-epic-vs-module-vs-task|Decision — When to Use Milestone vs Epic vs Module vs Task]] — the hierarchy decision that grew out of the same directive arc (milestones-impediments note)
- RELATES TO: [[src-2026-04-12-13-wiki-quality-sweep-and-reorg-directives|Synthesis — Operator Directive Cluster (2026-04-12/13): Wiki Quality Sweep and Reorganization]] — the parallel same-week directive cluster (discoverability, structural cleanup, L1/L2 sweep) that ran alongside this methodology arc
- RELATES TO: [[src-2026-04-15-directive-answer-then-present-or-ask|Synthesis — Directive: Answer, Then Present or Ask (2026-04-15)]] — the decision-queue working rule generalized into the answer-then-present-or-ask charter

---

*Synthesized 2026-12-20 by the unattended research-agent run from three fully-read raw notes (72 + 33 + 13 lines). Verbatim operator quotes preserved exactly as captured in the raw notes, including original spelling. Source-synthesis only — no maturity promotion; lesson/pattern promotion decisions belong to human review.*

## Backlinks

[[Synthesis — Operator Directives (2026-04-09): Flexible Methodology Framework + Research-First Method]]
[[methodology-standards-initiative-gaps|Methodology Standards Initiative — Gap Analysis]]
[[Synthesis — Methodology Standards Initiative Feedback (2026-04-11)]]
[[Lesson — Hardcoded Instances Fail: Build Frameworks Not Solutions]]
[[when-to-use-milestone-vs-epic-vs-module-vs-task|Decision — When to Use Milestone vs Epic vs Module vs Task]]
[[Synthesis — Operator Directive Cluster (2026-04-12/13): Wiki Quality Sweep and Reorganization]]
[[Synthesis — Directive: Answer, Then Present or Ask (2026-04-15)]]
