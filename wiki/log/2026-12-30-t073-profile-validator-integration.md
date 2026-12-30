---
title: "T073 Verification Run Log — Assistant Profile validator wired into pipeline post"
aliases:
  - "T073 profile validator integration verification"
type: note
note_type: completion
domain: cross-domain
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 3 backlog advancement, T073 / E024-M002). Tool edits additive-only; no live Profile or schema content mutated."
sources:
  - id: t073-task
    type: wiki
    file: wiki/backlog/tasks/T073-extend-pipeline-post-to-validate-profile-schema.md
    description: "The task page this log verifies (validator integration into pipeline post)."
  - id: t075-revalidation-2026-12-29
    type: wiki
    file: wiki/log/2026-12-29-t075-profile-revalidation.md
    description: "Prior manual gate run whose verdicts the automated validator independently reproduces."
  - id: gate-run-2026-12-30
    type: observation
    file: ".assistant/*.yaml + wiki/config/assistant-profile-schema.yaml + tools/validate.py + tools/pipeline.py"
    description: "Live run 2026-12-30: standalone probe + full post chain; system python3 (host has no .venv)."
tags: [evidence-log, ground-truth, e024, t073, assistant-profile, schema-v1, validator, pipeline-post, evolution-agent, "2026-12-30"]
---

# T073 Verification Run Log — Profile validator in the post chain

## Summary

On 2026-12-30 the evolution-agent (unattended, lane 3 backlog advancement)
implemented T073: deployable Assistant Profile validation wired into
`python3 -m tools.pipeline post`. Two additive tool edits:
`tools/validate.py` gained `validate_assistant_profile()` /
`validate_assistant_profiles()` (five data-driven gates read from
`wiki/config/assistant-profile-schema.yaml`: schema-parse, required
top-level fields, six required sections, section-required subfields,
forbidden vendor-lock fields); `tools/pipeline.py` `run_validate` now folds
`.assistant/*.yaml` Profile results (skipping `*.cron.yaml` derivative
schedule artifacts) into the same tally the post chain reports.

## Verification evidence (2026-12-30, ai-workstation, system python3)

| Check | Result |
|-------|--------|
| Standalone probe: 4 deployable Profiles checked | continuous-research v3 **0 warnings**, pipeline-synthesis v3 **0**, root-ghostproxy-rollout v4 **0**, circular-knowledge v3 **4** |
| CK v3 four warnings | `action_surface.escalation_triggers`, `model_routing.preferences`, `model_routing.cost_ceilings`, `success_criteria.observable_outcomes` — **identical to the 2026-12-23/29 manual gate verdicts** (independent reproduction) |
| `*.cron.yaml` derivative artifacts | correctly excluded (4 Profiles checked, not 8 YAMLs) |
| Full `python3 -m tools.pipeline post` | **PASS, 0 validation errors**, 1490 pages, 4973 relationships; profile warnings surface in the validate step |
| Schema `status: draft` drift policy | gate misses are warnings, never post-chain errors — promotion + CK remediation stay operator-territory per the schema's versioning policy |

## Deviations / judgment calls (faithful, documented)

1. **Warnings-not-errors while schema is draft** — the schema's own
   versioning policy makes promotion operator-territory; making CK v3 drift
   blocking today would fail every post run on known, already-surfaced drift.
   Flip-to-blocking is an operator decision recorded in the task's Done-When.
2. **`*.cron.yaml` exclusion by naming convention** — the schema's placement
   block defines the deployable Profile as `.assistant/<profile-name>.yaml`
   and tool configs as separate derivative artifacts; cron YAMLs are gateway
   schedule derivatives, not Profiles.
3. **Forbidden-field scan covers `runtime_targets` by name plus any other
   `forbidden:` block key** (e.g. vendor-coupled top-level keys), skipping
   the non-key `tool_specific_section_names` meta-entry.

## What was NOT touched

No live Profile mutated (CK v3 remediation is a human-reviewed v3→v4
migration per the schema's versioning policy); no schema content changed; no
wiki content deleted. Both tool edits are purely additive and independently
revertable.