---
title: "Synthesis — Operator Directive (2026-05-16): RGP Profile Is Symptom, Not Deliverable — Fix the Actual root-ghostproxy Project Based on the 100+ Reported Issues"
aliases:
  - "Synthesis — RGP Profile Is Symptom Directive"
  - "Operator Directive — RGP Profile Is Symptom, Fix the Actual Project (2026-05-16)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: operator-directive-2026-05-16-rgp-profile-is-symptom
    type: directive
    file: raw/notes/2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues.md
    title: "Operator directive — 2026-05-16 — RGP profile is symptom; fix the actual root-ghostproxy project based on 100+ reported issues/bugs/glitches"
    description: "Sacrosanct verbatim operator directive re-framing the root-ghostproxy-rollout profile: the RGP profile in ~/.openclaw/agents/root-ghostproxy-rollout/ is NOT the deliverable — it is symptom-fix scaffolding that exists only because the actual root-ghostproxy project is broken and cannot work on its own. The deliverable is fixing root-ghostproxy itself, based on the 100+ reported issues / systemic bugs / glitches. The raw note records the re-framing implications (profile observation behavior is not progress; the cross-project 'RGP cannot edit root-ghostproxy repo' boundary is the PROBLEM, not the rule; the 100+ issues are the real backlog, distinct from the 10 SFIF rollout modules), the candidate locations of the 100+ issues (GitHub issues, /root/BUGS.md candidates, the 2026-05-08 pain-points-inventory note, the sister-project investigation kickoff log, RGP observation logs), and the open questions (source-tree access, observation vs execution mode)."
    ingested: 2026-05-16
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - rgp-profile-is-symptom
  - symptom-fix-scaffolding
  - 100-plus-issues
  - systemic-bugs
  - cross-project-boundary
  - backlog-reframe
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — Operator Directive (2026-05-16): RGP Worker Quality Bar — Respect the Second-Brain, SDD+TDD, SFIF, Augment-Not-Rewrite, Super-Strong Before Launch]]"
      - "[[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|Synthesis — Operator Correction (2026-05-16): Cross-Project Target Is New Mode — Do Not Minimize]]"
      - "[[src-2026-05-17-operator-recalibration-output-governance-boundary-is-execution-not-recommendation|Synthesis — Operator Recalibration (2026-05-17): Output Governance Boundary Is Execution, Not Recommendation]]"
      - "[[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Pain-Points Inventory Master Aggregate (2026-05-08)]]"
  - verb: FEEDS INTO
    targets:
      - "[[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade Candidate — RGP Rollout Resequence After Operator Correction (RGP Really Bad)]]"
      - "[[cascade-candidate-root-ghostproxy-scope-clarification-selfdef-boundary-2026-05-16|Cascade Candidate — root-ghostproxy ↔ selfdef Scope Clarification]]"
---

# Synthesis — Operator Directive (2026-05-16): RGP Profile Is Symptom, Not Deliverable

## Summary

This synthesis covers the sacrosanct verbatim operator directive of 2026-05-16 that re-frames the entire root-ghostproxy (RGP) work stream. The operator's two messages, in order: (1) "TELL WTF IS NOT CLEAR AND WHY IS THE AI ASSISTANT NOT WORKING ON THE 200+ EPICS and tasks that are needed to fix root-ghostproxy ?" and (2) the clarifying re-frame — "THE ONLY REASON THERE IS A ROOT-GHOSTPROXY PROFILE IN THE SECOND-BRAIN IS BECAUSE ITS BROKEN AND IT COULD NOT WORK.. WE NEED TO FIX THE WHOLE PROJECT.. BASED ON EVERY OF THE 100+ REPORTED ISSUES AND SYSTEMIC BUGS AND GLITCH AND ETC...". The directive establishes that the RGP profile in `~/.openclaw/agents/root-ghostproxy-rollout/` is **not the deliverable** — it is symptom-fix scaffolding whose only justification is that the actual root-ghostproxy project is broken. The deliverable is **fixing root-ghostproxy itself**, driven by the 100+ reported issues as the real backlog.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |---|---|
> | Source | `raw/notes/2026-05-16-operator-directive-rgp-profile-is-symptom-fix-the-actual-project-100-plus-issues.md` |
> | Type | Operator directive (verbatim, sacrosanct) + agent interpretation |
> | Date | 2026-05-16 |
> | Arc | root-ghostproxy second-brain sister-project rollout |

## Key Insights

> [!warning] The profile is a symptom, not the cure
> The directive inverts the arc's premise. Everything built so far — the profile registration, the observation cron, the multi-vision cascade-candidate surfacing in `wiki/` — was scaffolding around a broken target. The operator's point: scaffolding that observes a broken project and reports on it is NOT progress on the project. Progress is fixing the 100+ reported issues / systemic bugs / glitches in root-ghostproxy itself.

- **The cross-project boundary is the problem, not the rule.** The standing boundary "RGP cannot edit root-ghostproxy repo content" was treated as safety. The operator re-frames it as the very reason nothing concrete ships. This directly motivated the same-day sibling corrections on cross-project target mode and the next-day (2026-05-17) recalibration that output governance is about execution, not recommendation.

- **The 100+ reported issues are the real backlog — and they are NOT the SFIF modules.** The note explicitly separates the two: the 10 SFIF modules in `wiki/backlog/` describe the rollout *of* root-ghostproxy as a second-brain sister; they do not describe the *fix-the-100+-bugs* work. Conflating them would repeat the symptom-fix error at the planning layer. The "over a year of work" framing implies a large concrete bug-list.

- **Issue-location was the open investigation.** The raw note enumerates candidates for where the 100+ issues live: GitHub issues on the upstream repo (`cyberpunk042/root-ghostproxy`), `/root/BUGS.md` or `/root/ISSUES/`, the operator directive notes in `raw/notes/` (particularly the 2026-05-08 pain-points-inventory master aggregate), the 2026-05-08 sister-project investigation kickoff spec, and the RGP profile workspace's own observation logs. It also flags two unknowns: whether the project source tree is accessible from the second-brain host, and what observation-vs-execution mode the RGP profile should be in once the re-frame lands.

- **This directive is the pivot of the 2026-05-16 RGP arc.** Same-day siblings: the worker quality bar (SDD+TDD, SFIF, augment-not-rewrite, super-strong-before-launch) and the cross-project-target-mode correction ("new mode — do not minimize"). The day after, the 2026-05-17 recalibration generalizes the lesson: the output-governance boundary is execution, not recommendation. Read together, the three notes are one correction arc: stop observing and recommending; execute the fix work.

## Deep Analysis

### Symptom-fix scaffolding as a recurring failure class

The pattern the operator names here — building elaborate scaffolding (profiles, observers, reporters) around a broken target instead of fixing the target — is the same class as the 2026-04-11 "hardcoded instances" failure (built config artifacts instead of the framework asked for) and the coverage-blindness lesson (built a validation system that measured only what it already produced). In each case the produced artifacts *looked* like progress and passed their own checks while missing the actual deliverable. The distinguishing feature of this instance is that the operator had to name it explicitly, because the scaffolding had already accumulated a full installation (cron jobs, gates, bootstrap) before the re-frame.

### Consequences for the RGP backlog

If the directive is honored, three things change concretely: (1) the backlog's unit of work becomes the reported issue list, not the M001–M010 SFIF modules; (2) the RGP profile's mode changes from observation (surface cascade candidates) to execution (work the issue list, within whatever write boundary the operator then grants); (3) success metrics become bug-burndown on the 100+ list, not artifact production in `wiki/`. The raw note's "what I need to determine next" section (issue location, source-tree access, mode) is the entry checklist for that transition.

> [!tip] Faithfulness note
> The raw note ends "Logged. Investigation continuing." — it records an open investigation, not a closed outcome. This synthesis preserves the open questions as stated rather than asserting where the 100+ issues were ultimately found or whether the source tree was ever made accessible.

## Relationships

- RELATES TO: [[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — RGP Worker Quality Bar Directive]] — the same-day sibling setting HOW the fix work must be done (SDD+TDD, SFIF, augment-not-rewrite) once the re-frame lands
- RELATES TO: [[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|Synthesis — Cross-Project Target Correction]] — same-day correction that the cross-project target is a new mode, not something to minimize
- RELATES TO: [[src-2026-05-17-operator-recalibration-output-governance-boundary-is-execution-not-recommendation|Synthesis — Operator Recalibration (2026-05-17)]] — the next-day generalization: observation/reporting output was the symptom; execution is the boundary
- RELATES TO: [[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Pain-Points Inventory Master Aggregate]] — candidate primary source for the 100+ reported issues named inside this directive
- FEEDS INTO: [[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade Candidate — RGP Rollout Resequence (RGP Really Bad)]] — the rollout re-sequencing this directive forced
- FEEDS INTO: [[cascade-candidate-root-ghostproxy-scope-clarification-selfdef-boundary-2026-05-16|Cascade Candidate — root-ghostproxy ↔ selfdef Scope Clarification]] — scope boundary work downstream of the re-frame

## Backlinks

[[src-2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite|Synthesis — RGP Worker Quality Bar Directive]]
[[Synthesis — Cross-Project Target Correction]]
[[Synthesis — Operator Recalibration (2026-05-17)]]
[[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Pain-Points Inventory Master Aggregate]]
[[Cascade Candidate — RGP Rollout Resequence (RGP Really Bad)]]
[[Cascade Candidate — root-ghostproxy ↔ selfdef Scope Clarification]]
