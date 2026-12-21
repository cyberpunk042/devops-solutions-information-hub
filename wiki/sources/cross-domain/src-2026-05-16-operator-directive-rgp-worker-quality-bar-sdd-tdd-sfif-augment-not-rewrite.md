---
title: "Synthesis — Operator Directive (2026-05-16): RGP Worker Quality Bar — Respect the Second-Brain, SDD+TDD, SFIF, Augment-Not-Rewrite, Super-Strong Before Launch"
aliases:
  - "Synthesis — RGP Worker Quality Bar Directive"
  - "Operator Directive — RGP Worker SDD+TDD / SFIF / Augment-Not-Rewrite (2026-05-16)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: operator-directive-2026-05-16-rgp-worker-quality-bar
    type: directive
    file: raw/notes/2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite.md
    title: "Operator directive — 2026-05-16 — RGP worker quality bar: second-brain respect, SDD+TDD, SFIF, augment-not-rewrite, super-strong-before-launch"
    description: "Sacrosanct verbatim operator directive from the 2026-05-16 root-ghostproxy (RGP) arc setting the quality bar for the RGP AI-assistant profile: it must respect second-brain knowledge (super-models, standards, Wiki LLM), combine Spec Driven Development with Test Driven Development, be super strong before launch (quality over velocity, time budget granted), produce high-standards artifacts, follow order/SFIF, and — correcting the agent's same-day v4 YAML rewrite — augment via incremental surgical edits rather than wholesale Write-from-scratch replacement. The raw note also records the agent's self-diagnosed error pattern (jumped from understanding to rewriting 480 lines in one move) and a reading queue of second-brain sources binding the profile at gate-time."
    ingested: 2026-05-16
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - ai-assistant-profile
  - sdd
  - tdd
  - sfif
  - augment-not-rewrite
  - super-strong-before-launch
  - second-brain-respect
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[model-sfif-architecture|Model — SFIF and Architecture]]"
      - "[[model-methodology|Model — Methodology]]"
      - "[[model-llm-wiki|Model — LLM Wiki]]"
      - "[[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|Lesson — Spec-Driven Agentic Build Is the 2026 Convergent Pattern]]"
  - verb: CONSUMES
    targets:
      - "[[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]]"
      - "[[model-llm-wiki-standards|LLM Wiki Standards — What Good Looks Like]]"
---

# Synthesis — Operator Directive (2026-05-16): RGP Worker Quality Bar

## Summary

This raw note captures a sacrosanct verbatim operator directive from the 2026-05-16 root-ghostproxy (RGP) rollout arc, setting the quality bar for the RGP AI-assistant profile before it may launch:

> "This AI assistant will have to respect the knowledge of the second-brain and respecte the super-models and models and standards and Wiki LLM and do proper Spec Driven Development combined with Test Driven Development. It will need to be super strong before we launch it. take your time I know this is complex, you can read more file. process more the knowledge and a clear intelligence so that the work is reliable. do not rewrite everything everytime make augmentations, improvements, upgrades, evolutions. it has to produce high standards artifact and do the workflow/things in order and properly, SFIF and all."

The raw note decomposes this into **seven parsed constraints** that together form the spec any YAML augmentation of the profile must satisfy:

1. **Respect second-brain knowledge** — the profile must REFERENCE *and* INVOKE the methodology engine, schema, artifact-types, per-type standards, and per-model standards. Not citation — active binding at gate-time.
2. **SDD + TDD combined** — per task: spec exists (or is authored if missing) → test authored before code → code makes the test pass → verification gate runs → `status: review`.
3. **Super strong before launch** — quality over velocity; the profile must NOT be installed until proven solid, with pre-launch readiness gates required.
4. **Take time, read more, process knowledge** — an explicit operator-granted time budget; methodical synthesis preferred over rushed shipping.
5. **Augment, don't rewrite** — incremental improvements/upgrades/evolutions via surgical Edit calls preserving structure; never Write-from-scratch wholesale replacement. The directive was partly a correction: the agent's v4 YAML authored the same day (~15:50 ET) had been a rewrite, and the operator is forbidding that pattern going forward.
6. **High-standards artifacts** — every output (task fix, missing-task authoring, profile update) must meet per-type page standards + per-model standards + methodology quality gates.
7. **Order + SFIF** — Scaffold → Foundation → Infrastructure → Features stage discipline (ALLOWED/FORBIDDEN per stage), no skipping.

> [!tip] **The most transferable clause is #5 — and the raw note itself models it.**
> "Do not rewrite everything every time; make augmentations, improvements, upgrades, evolutions" is a standing edit-discipline rule for agent-authored artifacts of any kind. What makes the note more than a rule statement is that it pairs the rule with a self-diagnosed error pattern ("I jumped from 'understand the framing' to 'rewrite 480 lines of YAML' in one move") and a corrected procedure: read the relevant second-brain knowledge → identify what is MISSING from the current artifact → make targeted surgical edits via the Edit tool, one augmentation per missing constraint, each citing the second-brain source it invokes. The correction arc (rewrite → register the mistake → enumerate the correct pattern → build a reading queue before the next edit) is itself an instance of the wiki's fix-at-source discipline.

## Key Insights

> [!success] **The quality bar converts second-brain knowledge from reference material into a launch gate.**
> Constraints 1 + 6 mean the RGP profile is not allowed to merely *mention* the methodology; it must bind to it at gate-time — the [[model-methodology|Model — Methodology]] stage gates, the [[model-llm-wiki|LLM Wiki]] quality gates, the per-type standards in `wiki/spine/standards/per-type/`, and the [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|spec-driven convergence lesson]] all become enforcement inputs for the profile, not reading-list prose. This is the "infrastructure over instructions" move applied to an assistant profile: the profile's gates read the second-brain's standards directly.

> [!info] **SDD+TDD-combined is the per-task discipline, and the note states its exact sequence.**
> Spec exists (or author it if missing) → test before code → code makes test pass → verification gate → `status: review`. This is the operational shape the [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|convergent-pattern lesson]] describes at project scale, compressed to a single task's lifecycle for the RGP worker.

> [!warning] **Launch is gated on strength, not schedule.**
> Constraint 3 ("super strong before we launch... take your time I know this is complex") is an explicit anti-velocity ruling from the operator: the time budget is granted *because* the bar is high, not despite it. Combined with the [[model-sfif-architecture|SFIF]] constraint (7), the profile work must proceed Scaffold → Foundation → Infrastructure → Features with no stage-skipping — the same discipline the second-brain imposes on its own builds, now imposed on the worker that serves RGP.

> [!info] **The reading queue is the augmentation prerequisite.**
> The raw note ends with a 7-file reading queue (SFIF architecture, methodology model, LLM-wiki model, methodology standards, LLM-wiki standards, the 2026-05-04 spec-driven-convergence session log, per-type standards samples) — the knowledge that must be processed BEFORE the next edit, each edit then citing the source it invokes. The queue operationalizes constraint 1: you cannot bind a profile to standards you have not yet read.

## Deep Analysis

### Position in the 2026-05-16 RGP arc

The directive lands mid-arc, alongside same-day operator corrections about the RGP profile being a symptom-fix and the worker quality bar (see the sibling syntheses in `wiki/sources/cross-domain/` for the 2026-05-16 RGP arc). Its distinguishing contribution is that it is forward-looking *process* law for the assistant profile rather than a scope or diagnosis correction: it defines how the profile work itself must be done (SDD+TDD, SFIF, augment-not-rewrite, gated launch).

### Limits of this synthesis

- The raw note is a directive log plus the capturing agent's own decomposition; it records intent and procedure, not outcomes. Whether the v4 YAML augmentations subsequently followed the surgical-edit pattern is outside this source's evidence — this page makes no claim about later state.
- The referenced profile YAML lives outside this vault (root-ghostproxy project territory); per the hub's scope rules this synthesis stays at the directive/knowledge layer and does not inspect or modify sister-project files.
- Status stays `synthesized` / `maturity: seed`; any promotion to pattern/lesson is human-review territory.

## Relationships

- RELATES TO: [[model-sfif-architecture|Model — SFIF and Architecture]] — constraint 7 names SFIF as the mandated stage order for the profile work
- RELATES TO: [[model-methodology|Model — Methodology]] — constraint 1 binds the profile to the methodology engine and stage gates
- RELATES TO: [[model-llm-wiki|Model — LLM Wiki]] — constraint 1 names the Wiki LLM as knowledge the RGP worker must respect
- CONSUMES: [[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]] — constraint 6 (high-standards artifacts) cites these gates
- CONSUMES: [[model-llm-wiki-standards|LLM Wiki Standards — What Good Looks Like]] — constraint 6's per-type/per-model standards surface
- RELATES TO: [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|Lesson — Spec-Driven Agentic Build Is the 2026 Convergent Pattern]] — constraint 2's SDD+TDD sequence is this lesson's discipline at task scale

## Backlinks

[[model-sfif-architecture|Model — SFIF and Architecture]]
[[model-methodology|Model — Methodology]]
[[model-llm-wiki|Model — LLM Wiki]]
[[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]]
[[model-llm-wiki-standards|LLM Wiki Standards — What Good Looks Like]]
[[Lesson — Spec-Driven Agentic Build Is the 2026 Convergent Pattern]]
