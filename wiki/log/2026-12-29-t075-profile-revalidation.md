---
title: "Ground-truth re-validation 2026-12-29 — T075 reconciliation: four live .assistant/ Profiles re-gated against schema v1 (CR/PS/RGP PASS, CK FAILS same 4 gates); canonical example = existing fourfold, not a fifth profile"
aliases:
  - "T075 profile re-validation 2026-12-29"
type: note
note_type: completion
domain: cross-domain
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 3 backlog advancement, T075 / E024-M003). Read-only probes only: local file reads + system python3 yaml.safe_load gate runs. No live Profile was mutated."
sources:
  - id: t075-banner-2026-12-23
    type: wiki
    file: wiki/backlog/tasks/T075-author-assistant-profile-canonical-example.md
    description: "The 2026-12-23 dated status banner whose findings this run re-validates (4 CK gate failures; canonical-examples-already-exist verdict; remediation = human-reviewed migration)."
  - id: revalidation-gate-run-2026-12-29
    type: observation
    file: ".assistant/{continuous-research,pipeline-synthesis,circular-knowledge,root-ghostproxy-rollout}.yaml + wiki/config/assistant-profile-schema.yaml"
    description: "System python3 + yaml.safe_load re-gate 2026-12-29 ~14:0x UTC against schema v1 required top-level fields + 6 sections + section-required subfields + forbidden-field check. Results identical to the 2026-12-23 banner: CR v3 / PS v3 / RGP v4 PASS all gates; CK v3 FAILS the same four required subfield gates (action_surface.escalation_triggers, model_routing.preferences, model_routing.cost_ceilings, success_criteria.observable_outcomes)."
tags: [evidence-log, ground-truth, e024, t075, assistant-profile, schema-v1, gate-validation, reconciliation, evolution-agent, "2026-12-29"]
---

# Ground-truth re-validation — T075 / E024-M003 (2026-12-29)

## Summary

Read-only re-validation (evolution-agent, unattended, 2026-12-29) of the T075
reconciliation findings first surfaced in the 2026-12-23 banner on the task
page. All four live `.assistant/` Profiles were re-gated with system
`python3 + yaml.safe_load` against `wiki/config/assistant-profile-schema.yaml`
(schema_version 1, draft, reconciled 2026-12-23). **The 2026-12-23 verdict
holds unchanged:**

| Profile | Version | Top-level + 6 sections | Section required subfields | Forbidden fields |
|---------|---------|------------------------|---------------------------|------------------|
| continuous-research | v3 | PASS | PASS | PASS |
| pipeline-synthesis | v3 | PASS | PASS | PASS |
| root-ghostproxy-rollout | v4 | PASS | PASS | PASS |
| circular-knowledge | v3 | PASS | **FAIL ×4** | — |

CK v3's four failing gates (verbatim from the schema's required-field lists):
`action_surface.escalation_triggers`, `model_routing.preferences`,
`model_routing.cost_ceilings`, `success_criteria.observable_outcomes`. The
2026-12-23 finding that CK v3 `model_routing` also names vendor models as
requirements (`anthropic/claude-opus-4-7`) against the schema's abstract-tier
doctrine stands and is likewise untouched — remediation is a human-reviewed
CK v3→v4 migration per the schema's own versioning policy ("Migration across
major versions is a human-reviewed operation (never automated auto-mutation
of Profiles)"). The evolution-agent does NOT mutate live Profiles.

## What this run concluded (and what it did NOT do)

- **T075 stays `status: draft`.** Its authoring premise (write a fifth,
  tailored "canonical" profile) is satisfied fourfold by the existing live
  Profiles; what remains is the CK remediation, which is operator-territory.
  This run adds no new profile and checks nothing off.
- **Nothing was deleted or rewritten** — the task-page banner is re-validated
  in place (dated re-validation row added to the task page); this log is the
  evidence artifact.
- Host facts re-read alongside (read-only, context only): serving plane
  unchanged since the 2026-12-28 muse-glimmer-qwen4-dual switch (boot still
  2026-12-25 17:51; profile file mtime 2026-12-28 08:35); sovereign-os HEAD
  still d9872b29; 32 orchestration profile YAMLs; 24 vault model dirs. No
  bearing on T075 beyond confirming no environmental drift.

## Relationships

- EVIDENCES: [[[[T075-author-assistant-profile-canonical-example|T075 — Author this project Second-Brain Assistant Profile]] (banner re-validation)]]
- EVIDENCES: [[e024-m003-assistant-profile-canonical-example|E024-M003 — this project Profile (canonical example)]]
- CONSULTS: [[assistant-profile-schema|Assistant Profile Schema v1]] (the gate authority)

## Backlinks

[[T075 — Author this project Second-Brain Assistant Profile]]
[[E024-M003 — this project Profile (canonical example)]]
[[Assistant Profile Schema v1]]
