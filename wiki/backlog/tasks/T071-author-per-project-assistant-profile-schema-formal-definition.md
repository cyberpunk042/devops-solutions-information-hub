---
title: "T071 — Author Per-Project Assistant Profile schema formal definition (YAML schema for the 6 sections)"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: implement
readiness: 100
progress: 90
stages_completed: [document, design, scaffold, implement]
artifacts:
  - wiki/config/assistant-profile-schema.yaml
estimate: M
epic: "E024"
module: "E024-M002"
depends_on: []
confidence: high
created: 2026-05-09
updated: "2026-12-23"
sources:
  - id: parent-module
    type: wiki
    file: wiki/backlog/modules/e024-m002-per-project-assistant-profile-pattern-and-schema.md
    description: "Parent module E024-M002 — this task delivers the schema definition that the module's other tasks build on"
  - id: pattern-page
    type: wiki
    file: wiki/patterns/01_drafts/per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes.md
    description: "Pattern page with the 6-section structure this task formalizes"
tags: [task, "T071", schema-design, yaml, per-project-assistant, "2026-05-09", "draft"]
---

# T071 — Author Per-Project Assistant Profile schema formal definition

## Summary

Formalize the 6-section Per-Project Assistant Profile schema (Identity · Knowledge Scope · Action Surface · Model Routing · Prompt Templates · Success Criteria) as a YAML schema definition at `wiki/config/assistant-profile-schema.yaml`. The schema must enumerate required fields, allowed types, validation rules, and versioning policy. Other tasks (T072 template, T073 validator) consume this schema.

> [!note] **2026-12-23 layered update (evolution-agent, unattended)** — Schema authored at `wiki/config/assistant-profile-schema.yaml` (schema_version 1, status: draft pending operator review). **Acceptance-criterion correction (load-bearing):** the original checklist item "Schema supports runtime-agnostic `runtime_targets:` list" is **superseded — that field was removed as a vendor-lock corruption** by the sacrosanct 2026-05-09 turn-4 operator correction ("A PROFILE IS WAY MORE THAN JUST SETTING FOR ONE TOOL"; see [[src-2026-05-09-operator-correction-turn-4-do-not-conflate-corrupt-redefine-profile]]) and is now explicitly listed under the schema's `forbidden:` block. The corrected criterion — schema enforces tool-agnosticism structurally — is satisfied. Validation performed with system `python3` (host has no `.venv`; per evolution-agent rules environments are never bootstrapped): `yaml.safe_load` parses cleanly; all 6 sections carry required-field definitions; forbidden-field block, validation gates (mirroring the standards page), versioning policy, and placement conventions included. Instance-validation criterion deferred to T075 (canonical example) + T073 (validator integration) — those tasks own it.

> [!note] **2026-12-23 reconciliation pass (evolution-agent, unattended)** — Ground-truth validation of the v1-draft schema against the three LIVE Profiles (`.assistant/continuous-research.yaml` v3, `.assistant/pipeline-synthesis.yaml` v3, `.assistant/root-ghostproxy-rollout.yaml` v4) found 4 systematic drifts (schema over-constrained identity/knowledge_scope/success_criteria; schema under-modeled requirements_mapping/workflow/subagents/workspace_mode + worker-governance family). All fixed additively in `wiki/config/assistant-profile-schema.yaml` (demotions to optional + new optional blocks + placement correction: deployable Profiles live in `.assistant/` for ALL projects incl. this one; wiki pages are the documentation layer). Post-reconciliation: all 3 live Profiles PASS the schema's required-field gates under system python3. No live Profile was mutated; schema stays `status: draft` (operator review owns promotion).

## Done When

- [x] `wiki/config/assistant-profile-schema.yaml` exists with formal field definitions for all 6 sections (2026-12-23)
- [x] Schema explicitly lists required fields, optional fields, and type constraints (closed type vocabulary in header comment) (2026-12-23)
- [x] Schema includes `profile_version` field for migration policy (top_level.required + `versioning:` block) (2026-12-23)
- [x] ~~Schema supports runtime-agnostic `runtime_targets:` list~~ **SUPERSEDED 2026-12-23**: `runtime_targets:` is a forbidden vendor-lock field per the 2026-05-09 turn-4 operator correction; the schema's `forbidden:` block + `tool-agnosticism-pass` gate enforce the corrected requirement instead
- [x] Schema parses without error under system `python3 -c "import yaml; yaml.safe_load(...)"` (host has no `.venv`; never bootstrap environments) (2026-12-23)
- [x] One example Profile validates against this schema — 2026-12-23: all 3 live `.assistant/` Profiles (CR v3, PS v3, RGP v4) PASS the reconciled schema's required-field gates (system python3 + yaml.safe_load; evidence in header banner + this task's reconciliation note). T073 (validator integration into `pipeline post`) and T075 (canonical `.assistant/profile.yaml` instance authoring) still own their respective criteria.

## Relationships

- PART OF: [[e024-m002-per-project-assistant-profile-pattern-and-schema|E024-M002 — Profile Pattern + Schema]]
- IMPLEMENTS: [[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]]
- ENABLES: T072 (template), T073 (validator), T075 (canonical profile)

## Backlinks

[[E024-M002 — Profile Pattern + Schema]]
[[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]]
[[T072 (template)]]
[[T073 (validator)]]
[[T075 (canonical profile)]]
