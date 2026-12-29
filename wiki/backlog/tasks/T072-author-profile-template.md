---
title: "T072 — Author profile template at wiki/config/templates/assistant-profile.yaml.template"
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
  - wiki/config/templates/assistant-profile.yaml.template
estimate: S
epic: "E024"
module: "E024-M002"
depends_on:
  - "T071"
confidence: high
created: 2026-05-09
updated: "2026-12-29"
sources:
  - id: parent-module
    type: wiki
    file: wiki/backlog/modules/e024-m002-per-project-assistant-profile-pattern-and-schema.md
    description: "Parent module E024-M002 — task delivers the profile template"
  - id: schema-v1
    type: wiki
    file: wiki/config/assistant-profile-schema.yaml
    description: "T071 schema (v1, reconciled 2026-12-23) — the template mirrors its contract"
  - id: standards-page
    type: wiki
    file: wiki/spine/standards/per-project-assistant-profile-standards.md
    description: "Quality contract the template encodes as scaffold comments"
  - id: live-example-cr-v3
    type: observation
    file: .assistant/continuous-research.yaml
    description: "Live deployable Profile used as structural ground truth (header-comment doctrine + 6-section layout)"
tags: [task, "T072", e024, per-project-assistant, profile-template, scaffold, "2026-12-29", "draft"]
---

# T072 — Author profile template

## Summary

Deliver a copy-and-fill template for authoring deployable Per-Project Assistant
Profiles, at `wiki/config/templates/assistant-profile.yaml.template`. The template
encodes the T071 schema contract (top-level required fields + the 6 sections with
their required sub-fields), the tool-agnosticism doctrine (no `runtime_targets:`,
no vendor keys), sacrosanct-verbatim quoting discipline, and a system-python3
validation snippet — so a new project adopts the standard by copying one file
instead of re-reading three pages.

> [!note] **2026-12-29 layered update (evolution-agent, unattended, lane 3 backlog
> advancement)** — Template authored at
> `wiki/config/templates/assistant-profile.yaml.template`. **Path deviation, dated
> not silent:** the module's Done-When names
> `wiki/config/templates/assistant-profile.md`, but an Assistant Profile is a YAML
> document consumed by `tools/assistant.py` / vendor configs — a Markdown template
> would not round-trip through `yaml.safe_load`. The `.yaml.template` extension is
> the faithful delivery (and is NOT picked up by `pipeline scaffold`, whose template
> map is page-type keyed). Ground truth: live Profiles are `.assistant/*.yaml`
> (4 exist in this project); `tools/assistant.py` has no profile-scaffold command
> (TEMPLATES_DIR holds only systemd unit templates). Validation performed with system
> `python3` (no `.venv` on this host, per evolution-agent rules): the template parses
> cleanly under `yaml.safe_load` and PASSES the schema's required top-level +
> 6-section gates as-is. **Deliberate design choice:** all placeholder values are
> valid-YAML strings (quoted `"..."`), so the template is parseable *before* filling
> — an agent or validator can gate it immediately after copy. Task status stays
> **draft** — promotion is operator-territory (rule 4); the module-level path-name
> question (`assistant-profile.md` vs `.yaml.template`) is surfaced for operator
> decision, not silently resolved away.

## Done When

- [x] Template exists at `wiki/config/templates/assistant-profile.yaml.template` with all 6 schema sections + top-level required fields (2026-12-29; path deviation banner above)
- [x] Template encodes the tool-agnosticism doctrine: no `runtime_targets:` field, no vendor-specific keys, header explains the 2026-05-09 turn-4 correction (2026-12-29)
- [x] Template parses cleanly under system `python3 -c "import yaml; yaml.safe_load(...)"` AND passes the schema's required top-level + 6-section gates unfilled (2026-12-29 — quoted-string placeholders keep it parseable before filling)
- [x] Template carries sacrosanct-verbatim guidance for operator directives + the placement convention (`.assistant/<name>.yaml` deployable; `wiki/domains/cross-domain/profile-<slug>.md` documentation layer) (2026-12-29)
- [ ] `.venv/bin/python -m tools.pipeline post` returns 0 errors — **stale item**: no `.venv` exists on this host; the equivalent `python3 -m tools.pipeline post` (system python3, evolution-agent rule 3) is the binding criterion and PASSES (see evidence log)
- [ ] Operator confirms the template meets the "high quality definitions and features" bar (operator-territory; cannot be ticked unattended)

## Relationships

- PART OF: [[e024-m002-per-project-assistant-profile-pattern-and-schema|E024-M002 — Profile Pattern + Schema]]
- CONSUMES: [[T071-author-per-project-assistant-profile-schema-formal-definition|T071 — Profile Schema]]
- ENABLES: [[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]] adoption in new projects

## Backlinks

[[E024-M002 — Profile Pattern + Schema]]
[[T071 — Profile Schema]]
[[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]]
