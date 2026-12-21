---
title: "Synthesis — Operator Directive (2026-05-16): Why Is the AI Assistant Not Working on the 200+ Epics/Tasks?"
aliases:
  - "Synthesis — Why Is RGP Not Working on the 200+ Epics Directive"
  - "Operator Directive — RGP Not Working on 200+ Epics (2026-05-16)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: "2026-12-21"
updated: "2026-12-21"
sources:
  - id: operator-directive-2026-05-16-rgp-200-epics-not-being-worked
    type: directive
    file: raw/notes/2026-05-16-operator-directive-why-rgp-not-working-on-200-plus-epics-tasks.md
    title: "Operator directive — 2026-05-16 — why is the RGP AI assistant not working on the 200+ epics/tasks needed to fix root-ghostproxy"
    description: "Sacrosanct verbatim operator directive demanding an answer to why the root-ghostproxy AI assistant is not working the 200+ epics/tasks needed to fix root-ghostproxy, plus the trailing remark that root-ghostproxy-rollout is 'doing nothing' with 'over a year of work' ahead. The raw note records the operator-asserted facts (200+ epics exist and are needed; the assistant is not working on them; RGP is doing nothing; the workload feels like over a year), the investigation questions to determine (where the epics live, whether the profile is installed/enabled/cron-firing post-gateway-fix, what the runs actually do, and the gap between 'RGP fires' and 'RGP acts'), and status: logged, investigation in progress same turn."
    ingested: "2026-05-16"
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - rgp
  - ai-assistant-not-working
  - 200-plus-epics
  - investigation-open-question
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues|Synthesis — Operator Directive (2026-05-16): RGP Profile Is Symptom, Not Deliverable — Fix the Actual root-ghostproxy Project Based on the 100+ Reported Issues]]"
      - "[[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — Operator Directive (2026-05-16): RGP Worker Quality Bar — Respect the Second-Brain, SDD+TDD, SFIF, Augment-Not-Rewrite, Super-Strong Before Launch]]"
      - "[[src-2026-05-16-rgp-governance-directives-focus-profile-and-cadence-doctrine|Synthesis — RGP Governance Directives: Focus Profile and Cadence Doctrine]]"
  - verb: FEEDS INTO
    targets:
      - "[[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade Candidate — RGP Rollout Resequence After Operator Correction (RGP Really Bad)]]"
---

# Synthesis — Operator Directive (2026-05-16): Why Is the AI Assistant Not Working on the 200+ Epics/Tasks?

## Summary

This synthesis covers the raw note logging the first message of the 2026-05-16 root-ghostproxy (RGP) correction arc: the operator's demand, in sacrosanct verbatim caps, for a concrete answer to a concrete failure — "TELL WTF IS NOT CLEAR AND WHY IS THE AI ASSISTANT NOT WORKING ON THE 200+ EPICS and tasks that are needed to fix root-ghostproxy ?" — together with the trailing remark on the prior `/load-context` directive that "root-ghostproxy-rollout.. its doing nothing and there is like for over a year of work lol." The note is the **opening symptom report** of the arc: it asserts four facts (200+ epics/tasks exist and are needed; the RGP AI assistant is not working on them; RGP is "doing nothing"; the workload is "over a year of work"), then converts the demand into an investigation checklist rather than guessing. The same day, the operator's own clarifying follow-up ("the ONLY REASON THERE IS A ROOT-GHOSTPROXY PROFILE IN THE SECOND-BRAIN IS BECAUSE ITS BROKEN") re-frames the answer and is synthesized on the sibling page — this page is faithful to the raw note as logged, preserving the open investigation.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |---|---|
> | Source | `raw/notes/2026-05-16-operator-directive-why-rgp-not-working-on-200-plus-epics-tasks.md` (42 lines) |
> | Type | Operator directive (verbatim, sacrosanct) + agent investigation checklist |
> | Date | 2026-05-16 |
> | Arc | root-ghostproxy second-brain sister-project rollout — correction arc opener |

## Key Insights

> [!warning] The raw note answers a demand for clarity with an investigation checklist, not a guess
> The operator asked "TELL WTF IS NOT CLEAR AND WHY IS THE AI ASSISTANT NOT WORKING." The note does not invent a cause. It records the operator-asserted facts, then lists exactly four things to determine: (1) where the 200+ epics/tasks actually live (`wiki/backlog/`? `wiki/domains/cross-domain/`? the RGP profile's own workspace?), (2) whether the RGP profile is installed, enabled, and cron-firing after the gateway fix, (3) if cron is firing, what RGP actually does — or fails to do — in those runs, and (4) the gap between "RGP fires" and "RGP picks up + acts on the 200+ epics." Status as logged: "Investigation in progress this same turn."

- **The four questions form an execution-pipeline diagnostic.** They decompose the failure along the whole chain: artifact location → scheduler enablement → run behavior → task pickup. Question 4 is the pivotal one: it presumes the earlier links might all be healthy and the failure is still in the *action* step — machinery that fires but does not work. That framing anticipated the same-day re-frame (profile is symptom, not deliverable) and the 2026-05-17 recalibration (output governance is about execution, not recommendation).

- **"Over a year of work" is the operator's scale estimate, not a measured count.** The note records it under "operator-asserted facts" as a feeling-scale ("the workload feels like 'over a year of work'") attached to the 200+ epics/tasks. The note is careful not to reconcile 200+ and 100+ — the same-day sibling directive names "100+ reported issues" as the fix backlog; this note names "200+ epics and tasks" as what is needed. Both numbers belong to the operator's own framing and are kept as stated.

- **This is the demand; the sibling note is the answer the operator then gave.** The verbatim "TELL WTF IS NOT CLEAR…" appears verbatim at the top of the same-day `rgp-profile-is-symptom` directive note, followed immediately by the clarifying re-frame. Read in sequence, the two notes are one exchange: the operator demands an explanation of the stall, and supplies the diagnosis himself — the scaffolding (profile, cron) was built around a broken project, and fixing the project is the deliverable.

## Deep Analysis

### Position in the 2026-05-16 correction arc

The day's arc, in order: (1) this demand — the assistant is doing nothing on 200+ epics; (2) the operator's self-supplied diagnosis — the profile is symptom-fix scaffolding; the real backlog is the 100+ reported issues, distinct from the 10 SFIF rollout modules; (3) the worker quality bar — how the fix work must be done (SDD+TDD, SFIF, augment-not-rewrite, super-strong-before-launch); (4) the cross-project-target correction — the cross-project write boundary is the new mode, do not minimize. The day after, the 2026-05-17 recalibration generalizes the whole arc: the output-governance boundary is execution, not recommendation. This note is the entry point: it is the only place in the arc that enumerates the diagnostic questions, which makes it the checklist a future reader should use when asking "how did we find out RGP wasn't working?"

> [!tip] Faithfulness note
> The raw note ends with "Logged. Investigation in progress this same turn." — it records an open investigation. This synthesis does not assert where the epics were found, whether the profile's cron was healthy, or what the runs were actually doing; those outcomes are not in this file and are not invented here.

## Relationships

- RELATES TO: [[src-2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues|Synthesis — RGP Profile Is Symptom Directive]] — the same-day sibling that carries this note's verbatim demand and immediately supplies the operator's diagnosis
- RELATES TO: [[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — RGP Worker Quality Bar Directive]] — the same-day directive setting how the fix work must be executed once the re-frame lands
- RELATES TO: [[src-2026-05-16-rgp-governance-directives-focus-profile-and-cadence-doctrine|Synthesis — RGP Governance Directives]] — the governance bundle (focus profile, cadence doctrine) that governs the RGP workstream after the correction
- FEEDS INTO: [[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade Candidate — RGP Rollout Resequence (RGP Really Bad)]] — the rollout re-sequencing this demand helped force

## Backlinks

[[src-2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues|Synthesis — RGP Profile Is Symptom Directive]]
[[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — RGP Worker Quality Bar Directive]]
[[Synthesis — RGP Governance Directives]]
[[Cascade Candidate — RGP Rollout Resequence (RGP Really Bad)]]
