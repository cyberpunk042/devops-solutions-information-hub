---
title: "T072 profile template delivery — evidence log"
type: note
note_type: completion
domain: cross-domain
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
sources:
  - id: t072-task-page
    type: wiki
    file: wiki/backlog/tasks/T072-author-profile-template.md
    title: "T072 task page (draft, artifacts + deviations)"
  - id: schema-v1
    type: wiki
    file: wiki/config/assistant-profile-schema.yaml
    description: "T071 schema the template mirrors"
tags: [e024, t072, profile-template, evidence, evolution-agent]
---

# Evidence log — T072 profile template delivery (evolution-agent, unattended, 2026-12-29)

## Summary

Completion evidence for T072 (E024-M002): the Assistant-Profile template was
authored at `wiki/config/templates/assistant-profile.yaml.template`, validated
under system python3 (parses + passes the T071 schema's required gates unfilled),
and the dated path deviation (`.yaml.template` vs the module's `assistant-profile.md`)
is surfaced on the task page for operator decision.

## What was delivered

`wiki/config/templates/assistant-profile.yaml.template` — copy-and-fill scaffold for
deployable Per-Project Assistant Profiles (T072 / E024-M002, lane 3 backlog
advancement). Task page: `wiki/backlog/tasks/T072-author-profile-template.md`
(status draft — promotion is operator-territory).

## Ground truth read before authoring

- `wiki/config/assistant-profile-schema.yaml` (v1, reconciled 2026-12-23) — the
  template mirrors its top-level contract + 6 sections + forbidden-field doctrine.
- `.assistant/` — 4 live deployable Profiles (continuous-research v3,
  pipeline-synthesis v3, circular-knowledge v3, root-ghostproxy-rollout v4);
  structural ground truth for section layout and header-comment doctrine.
- `tools/assistant.py` — TEMPLATES_DIR (`.assistant/_templates/`) holds ONLY
  systemd unit templates; there is NO profile-scaffold command, so a static
  template file is the right delivery shape.
- `tools/pipeline.py scaffold_page` — template map is page-type keyed
  (`wiki/config/templates/<type>.md`); a `.yaml.template` file is NOT picked up by
  scaffold (intentional — Profiles are not wiki pages).

## Path deviation (dated, surfaced — not silent)

Module E024-M002 Done-When names `wiki/config/templates/assistant-profile.md`.
An Assistant Profile is YAML consumed by tooling; a Markdown template would not
round-trip through `yaml.safe_load`. Delivered as `.yaml.template` instead. The
question is surfaced on the task page for operator decision; nothing historical
was deleted (adding ≠ discarding).

## Validation evidence (system python3; no .venv on this host — evolution-agent rule 3)

1. `yaml.safe_load` on the template: **parses cleanly** — top keys
   `[action_surface, focus, identity, job, knowledge_scope, model_routing, owner,
   profile_name, profile_version, project, prompt_templates, runnable_24_7,
   success_criteria, tagline]`.
2. Required-gate check (schema's top-level required + 6 sections, unfilled):
   **PASS** — `[]` missing. All placeholder values are quoted valid-YAML strings,
   so the template is gate-able immediately after copy, before any filling.
3. Per-section required sub-fields present as scaffolded keys:
   - identity.purpose; knowledge_scope.brain_files + forbidden_scope;
     action_surface.allowed_actions + forbidden_actions + escalation_triggers;
     model_routing.preferences + cost_ceilings; prompt_templates.system;
     success_criteria.observable_outcomes.

## doctrine carried into the template (verbatim where sacrosanct)

- 2026-05-09 turn-4 operator correction: "A PROFILE IS WAY MORE THAN JUST SETTING
  FOR ONE TOOL" — encoded as the no-`runtime_targets:` header + forbidden-field
  reminder.
- "PROFILES... PROFILES... NOT PROFILE.. I CAN RUN MULTIPLE OPENCLAW ASSISTANT AT
  THE SAME TIME FOR ONE PROJECT" — encoded as the plural-per-job copy instruction.
- Placement convention from the schema reconciliation: deployable Profile lives at
  `.assistant/<name>.yaml`; `wiki/domains/cross-domain/profile-<slug>.md` is the
  documentation layer and must not contradict the YAML.