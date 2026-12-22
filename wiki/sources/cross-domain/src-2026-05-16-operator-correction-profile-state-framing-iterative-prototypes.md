---
title: "Synthesis — Operator Correction (2026-05-16): Profile State Framing — CR 'Wasn't That Bad', RGP 'Really Bad', All Four Profiles Are Early Prototypes"
aliases:
  - "Synthesis — Profile State Framing Correction (2026-05-16)"
  - "Operator Correction — All Assistant Profiles Are Early Prototypes"
type: source-synthesis
layer: 1
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: operator-correction-2026-05-16-profile-framing
    type: directive
    file: raw/notes/2026-05-16-operator-correction-profile-state-framing-cr-wasnt-that-bad-rgp-really-bad-all-early-prototypes.md
    title: "Operator correction — profile state framing (2026-05-16), verbatim sacrosanct"
    description: "Operator correction issued in response to the SESSION STATE report from the AI-assistant-profile fix arc: continuous-research (CR) 'wasn't that bad either I think', root-ghostproxy-rollout (RGP) 'really bad', and 'in general they are all very early prototype we will keep evolving and adding configuration and content'. Reframes the strong handoff's binary broken/fixed/trash framing (CR-B1..B7, PS-B1..B7, RGP-B1..B4 bug labels) into an iterative-prototype framing, with explicit boundaries on what the correction does NOT authorize (no retroactive handoff rewrite, no erasing forensic bug labels, no over-generalization)."
    ingested: 2026-05-16
tags:
  - operator-correction
  - profile-framing
  - ai-assistant-profiles
  - early-prototype
  - ongoing-evolution
  - cr-not-bad
  - rgp-really-bad
  - circular-knowledge
  - continuous-research
  - pipeline-synthesis
  - root-ghostproxy-rollout
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade Candidate — RGP Rollout Re-sequence After Operator Correction]]"
      - "[[src-2026-05-16-rgp-governance-directives-focus-profile-and-cadence-doctrine|Synthesis — RGP Governance Directives: Focus, Profile, and Cadence Doctrine]]"
      - "[[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|Synthesis — Operator Correction (2026-05-16): cross_project_target Is a New Workspace Mode]]"
---

# Synthesis — Operator Correction (2026-05-16): Profile State Framing — All Four Profiles Are Early Prototypes

> [!info] Reference Card
>
> | Field | Value |
> |---|---|
> | **Correction** | Profile state framing (CR/PS/RGP/CK) |
> | **Date** | 2026-05-16 (sacrosanct verbatim) |
> | **Issued in response to** | `/load-context` SESSION STATE report drawn from `wiki/log/2026-05-16-strong-handoff-ck-v3-live-cr-ps-still-broken.md` |
> | **Reframes** | CR "STILL has the trash bugs" → "wasn't that bad either I think"; RGP "minor bugs" → "really bad" |
> | **Broader claim** | "in general they are all very early prototype we will keep evolving and adding configuration and content" |
> | **Not a** | New directive to act — reframing of state, not an action order |

## Summary

This raw note captures a sacrosanct operator correction from the 2026-05-16 AI-assistant-profile fix arc. The assistant's SESSION STATE report — drawn directly from the strong handoff document — framed the four profiles in binary terms: circular-knowledge (CK) v3 as the live working exemplar; continuous-research (CR) and pipeline-synthesis (PS) as "STILL has the trash bugs" with 7 documented bugs each (CR-B1..B7, PS-B1..B7); and root-ghostproxy-rollout (RGP) as uninstalled with only "minor bugs" plus the R20 retrofit. The operator corrected two cells of that table verbatim: CR *"wasn't that bad either I think"* — its issues are work-in-progress behavior, not a critical-bugs backlog — and RGP *"really bad"* — actually the worst of the four, needing more rework than the handoff's framing suggested. Over both sits the general claim: all four profiles are **very early prototypes** that *"we will keep evolving and adding configuration and content"* — profile work is iterative refinement, not pass/fail. The note is careful about the correction's boundaries: it does NOT authorize rewriting the strong handoff retroactively (it is a primary record of that session's framing), does NOT remove the CR-B*/PS-B*/RGP-B* forensic bug labels in their session contexts, and does NOT generalize beyond profile-framing. Its practical consequence: the handoff's next-session work queue (Q91 review → v3 pattern to CR → v3 pattern to PS → RGP reinstall) stays structurally valid as an ORDER, but urgency softens for CR and intensifies for RGP.

## Key Insights

> [!tip] The load-bearing distinction
> "Broken / fixed / trash" is the wrong axis for early-prototype artifacts. The right axis is evolve-in-place: the shape of every profile will keep changing as configuration and content accumulate. CK v3 is the current best exemplar — and still an early prototype, not a frozen template.

### 1. The handoff framing was correct-as-recorded and wrong-as-verdict

The correction does not dispute the handoff's facts — the bug labels, the install states, the retrofit — it disputes the *verdict layer* built on them. "STILL has the trash bugs" reads WIP behavior as failure; "minor bugs only" reads an actually-bad profile as nearly done. The note preserves this two-layer reading: forensic observations stay intact in their session contexts; the aggregate state framing is what gets recalibrated. This is why the note explicitly refuses to retroactively edit the handoff — the handoff records a moment's framing, and corrections are registered alongside, not into, primary records.

### 2. Two cells move in opposite directions — the correction is not a blanket softener

The instinct after "wasn't that bad" would be to soften everything. The operator instead splits the table: CR softens (WIP, not blockers), RGP hardens (needs more attention than its "wait for CR + PS" queue position suggests). A correction that only de-escalates would have destroyed information; this one redistributes urgency. The follow-on consequence is recorded honestly as unresolved: RGP may warrant pulling forward, or the iterative-prototype framing may make the whole sequence less time-pressured — the operator specified no next action.

### 3. The prototype framing has a standing cost it also names

"All early prototypes, keep evolving" carries a discipline obligation the note implies: because nothing is frozen, state reports must be re-derived each session rather than trusted from the last handoff's verdicts — which is exactly how the over-strong framing propagated in the first place. The correction is, structurally, a guard against verdict-ossification in a codebase whose artifacts are explicitly not done.

### 4. Downstream consumption is already on disk

The correction spawned a tracked cascade candidate — `cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16` — deciding whether RGP rework should jump the queue, citing this raw note as its directive source. The reframing did not stay in the transcript; it entered the decision queue with an explicit `decision_needed` slug.

## Relationships

- RELATES TO: [[cascade-candidate-root-ghostproxy-rollout-resequence-after-operator-correction-rgp-really-bad-2026-05-16|Cascade Candidate — RGP Rollout Re-sequence After Operator Correction]] (the decision this correction spawned)
- RELATES TO: [[src-2026-05-16-rgp-governance-directives-focus-profile-and-cadence-doctrine|Synthesis — RGP Governance Directives: Focus, Profile, and Cadence Doctrine]] (same-day RGP governance arc this reframing sits inside)
- RELATES TO: [[src-2026-05-16-operator-correction-cross-project-target-new-workspace-mode|Synthesis — Operator Correction (2026-05-16): cross_project_target Is a New Workspace Mode]] (sibling same-day correction from the same profile-fix arc; complements this one's do-not-minimize rule with this one's do-not-verdict rule)
- BUILDS ON: [[model-per-project-assistant-profile|Model — Per-Project Assistant Profile]] (the artifact family whose state framing is being corrected)

## Backlinks

[[Cascade Candidate — RGP Rollout Re-sequence After Operator Correction]]
[[Synthesis — RGP Governance Directives: Focus, Profile, and Cadence Doctrine]]
[[Synthesis — Operator Correction (2026-05-16): cross_project_target Is a New Workspace Mode]]
[[model-per-project-assistant-profile|Model — Per-Project Assistant Profile]]
