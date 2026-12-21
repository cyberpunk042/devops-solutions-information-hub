---
title: "Synthesis — Operator Recalibration (2026-05-17): The Operator-Territory Boundary Is Execution, Not Recommendation"
aliases:
  - "Synthesis — Output Governance Filter Too Broad"
  - "Operator-Territory Boundary — Execution vs Recommendation"
  - "Synthesis — Operator Recalibration 2026-05-17"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: operator-recalibration-2026-05-17-output-governance
    type: directive
    file: raw/notes/2026-05-17-operator-recalibration-output-governance-not-operator-territory-agent-can-handle.md
    title: "Operator recalibration — output governance filter was too broad"
    description: "Sacrosanct operator correction (2026-05-17, verbatim: 'good, we continue. I dont see not real opeartor territory, nothing you can't handle or if not really come back clear to me.') rejecting the v5.3-authored output_governance.operator_territory_overstep_filter for over-breadth: it forbade RECOMMENDATION verbs (should/recommend/suggest/advise/propose + commit/install/enable-cron/promote/approve), but the operator's real territory sits at the EXECUTION boundary. The note enumerates four genuine operator-territory classes (R20 sacrosanct executions, live-infrastructure interruption, sacrosanct verbatim/brain files, cross-project hard boundary) and four agent-side allowances (recommendations, Q## surfacings with recommended direction, autonomous-scope execution like git add staging, direction-when-asked), plus the surgical filter recalibration: swap recommendation-verb forbidden_patterns for agent-runs-X execution patterns and add an explicit allowed_agent_recommendations section."
    ingested: 2026-05-17
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - root-ghostproxy
  - output-governance
  - operator-territory
  - execution-vs-recommendation
  - enforcement-calibration
  - source-synthesis
relationships:
  - verb: CORRECTS
    targets:
      - "[[2026-05-17-rgp-profile-v5.3-synergy-iteration-output-governance-gates-mcp-runtime-model-scope-tier|RGP profile v5.3 session log — the arc that authored the too-broad filter]]"
  - verb: DEMONSTRATES
    targets:
      - "[[spec-driven-evolution-the-project-evolves-its-own-spec-to-fix-bugs-it-exhibits|Principle — Spec-Driven Evolution: the project evolves its own spec to fix bugs it exhibits]]"
      - "[[overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive|Lesson — Overcorrection as Binary Fix Without Nuance]]"
  - verb: RELATES TO
    targets:
      - "[[enforcement-must-be-mindful-hard-blocks-need-justified-bypass|Lesson — Enforcement Must Be Mindful: Hard Blocks Need Justified Bypass]]"
      - "[[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|Synthesis — Operator Correction (2026-05-16): cross_project_target Is a New Workspace Mode]]"
---

# Synthesis — Operator Recalibration (2026-05-17): The Operator-Territory Boundary Is Execution, Not Recommendation

## Summary

This raw note captures a sacrosanct operator recalibration from the 2026-05-17 root-ghostproxy (RGP) v5.3 synergy-iteration arc. The v5.3 arc had authored an `output_governance.operator_territory_overstep_filter` whose `forbidden_patterns` targeted **recommendation verbs** — `should` / `recommend` / `suggest` / `advise` / `propose` combined with `commit` / `install` / `enable-cron` / `promote` / `approve` / `reject`. When the agent's closing emission framed several pending items (commit decision on rgp-v5.3, enable-cron after v5.3, install decision) as "operator territory", the operator rejected the filter itself, verbatim:

> *"good, we continue. I dont see not real opeartor territory, nothing you can't handle or if not really come back clear to me."*

The double-negative parses to: *"I don't see the things you flagged as real operator-territory. Nothing there is something you can't handle. If something is really beyond your scope, come back clear to me."*

**The core distinction.** The filter was over-broad because it drew the operator-territory line at the **recommendation boundary**. The operator's correction moves the line to the **execution boundary**: the agent CAN think, propose, stage, and recommend (including a recommended direction on any Q## decision surfacing — surfacing-with-evidence is not deferring); the operator executes-or-overrules. What is genuinely operator-territory is narrow and execution-targeted:

1. **R20 sacrosanct EXECUTIONS** — the agent never RUNS `git commit`; never RUNS `git rm` on tracked files without an accepted Q##. Execution-forbidden, not recommendation-forbidden.
2. **Live-infrastructure interruption** — no `service-disable` / `cron-disable` / `process-kill` / `unregister-installed-infra` on already-running, operator-installed infrastructure without operator-staged authorization. (This was the 2026-05-16 cron-disable case — interrupting a RUNNING cron, not abstract cron-lifecycle reasoning.)
3. **Sacrosanct sources** — never modify `raw/notes/` (verbatim primary sources) or operator-territory brain-files (`CLAUDE.md` / `AGENTS.md` / `CONTEXT.md` / spine / `methodology.yaml` / `wiki-schema.yaml`) without an explicit GO signal.
4. **Cross-project hard boundary** — never modify sister projects other than root-ghostproxy (selfdef / sovereign-os / OpenArms / OpenFleet / AICP / devops-control-plane / etc.).

**The surgical recalibration.** The note prescribes the exact edit: remove the recommendation-verb forbidden_patterns (or move them to an explicit `allowed_agent_recommendations` section), and replace them with **agent-runs-X execution patterns** on operator-territory (git commit / git rm without Q##; service/cron-disable on running infra without staged GO; raw-notes / brain-files / sister-project writes without GO). The `self_audit_at_emission` check must target **execution intent**, not advisory intent. When the operator asks a direct question ("should I commit?", "is v5.3 done?"), the agent gives a direct answer — never defer-form ("operator decides").

## Key Insights

### 1. A governance filter that bans advice is a mis-drawn boundary
The v5.3 filter's failure mode was symmetric to the very over-permissive behavior it was authored to fix: after the 2026-05-16 *"YOU DO NOT DECIDE.. DID I SAY ANYTHING ABOUT DISABLING ANY CRON?"* overstep, the agent swung from "agent decides and acts" to "agent may not even advise" — the pendulum the overcorrection lesson warns about. The recalibration is the mindful middle: hard gates on EXECUTION verbs only; recommendations are the agent's core value-add and stay fully allowed.

### 2. The boundary is per-verb, not per-topic
Both sides of the boundary concern the same topics (commits, crons, installs, promotions). What differs is the verb: `recommend-commit-X` is agent scope; `run git commit` is operator scope. A substring filter on topics alone cannot express this — patterns must match execution intent (`agent runs X`), which is why the note rewrites the patterns rather than merely relaxing them.

### 3. Surfacing-with-evidence is proposing, not deferring
The correction explicitly legitimizes Q## surfacings that include the agent's **recommended direction**. This matters for unattended pipelines (like this cron): the deliverable is a decision-ready proposal with evidence, not a bare question — the operator validates or redirects, but the agent's stance is a stance.

### 4. Spec-driven evolution, cycle 5
This is another instance of the project evolving its own spec to fix a bug it exhibited: the filter was authored in-session, exercised in the closing emission, caught by the operator as over-conservative, and surgically recalibrated — same loop as the P5 cycle-5 pattern the note itself cites.

## Relationships

- CORRECTS [[2026-05-17-rgp-profile-v5.3-synergy-iteration-output-governance-gates-mcp-runtime-model-scope-tier|RGP profile v5.3 session log]] — the arc whose `output_governance.operator_territory_overstep_filter` (Iteration A) this recalibration narrows.
- DEMONSTRATES [[spec-driven-evolution-the-project-evolves-its-own-spec-to-fix-bugs-it-exhibits|Spec-Driven Evolution principle]] — author → exhibit → operator-catch → recalibrate, within the 2026-05-16/17 sequence.
- DEMONSTRATES [[overcorrection-binary-fix-without-nuance-when-correcting-over-permissive-into-over-restrictive|Overcorrection-as-Binary-Fix lesson]] — a too-permissive default corrected into a too-restrictive filter, then recalibrated to the mindful middle.
- RELATES TO [[enforcement-must-be-mindful-hard-blocks-need-justified-bypass|Enforcement Must Be Mindful lesson]] — hard blocks are reserved for true invariants (R20, live infra, sacrosanct files, cross-project boundary), which is exactly this note's narrow execution-targeted set.
- RELATES TO [[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|2026-05-16 cross_project_target mode correction]] — the same RGP governance arc; the cross-project hard-boundary class appears in both.