---
title: "T075 — Author this project Second-Brain Assistant Profile per M002 schema (canonical tailored example)"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: document
readiness: 30
progress: 0
stages_completed: []
artifacts: []
estimate: L
epic: "E024"
module: "E024-M003"
depends_on:
  - T071                                  # need the schema before authoring the instance
confidence: high
created: 2026-05-09
updated: "2026-12-29"
sources:
  - id: t075-revalidation-2026-12-29
    type: wiki
    file: wiki/log/2026-12-29-t075-profile-revalidation.md
    title: "Ground-truth re-validation 2026-12-29 — 2026-12-23 banner verdict holds unchanged (CR/PS/RGP PASS; CK v3 same 4 gate failures)"
    description: "Read-only re-gate of all four live .assistant/ Profiles against schema v1 (system python3 + yaml.safe_load, 2026-12-29): verdict identical to the 2026-12-23 banner; no live Profile mutated; T075 stays draft."
  - id: parent-module
    type: wiki
    file: wiki/backlog/modules/e024-m003-assistant-profile-canonical-example.md
    description: "Parent module E024-M003 — this project canonical example"
  - id: operator-directive-2026-05-09
    type: directive
    file: raw/notes/2026-05-09-operator-directive-per-project-assistant-configs-spawn-openclaw-openarms-hermess-and-anthropic-programmatic-budget-policy-research.md
    description: "Operator: 'in the knowledge/information-hub we will have one taillored to the needs'"
tags: [task, "T075", opt-second-brain, per-project-assistant-profile, canonical-example, "2026-05-09", "draft"]
---

# T075 — Author this project Second-Brain Assistant Profile

> [!warning] Dated status banner — 2026-12-23 (evolution-agent, unattended backlog
> advancement). **T075's authoring premise has materially changed; the task is NOT
> complete and must not be checked off.** Ground-truth findings from validating this
> project's live Profiles against the T071 schema (`wiki/config/assistant-profile-schema.yaml`,
> `status: draft`, reconciled 2026-12-23):
>
> 1. **The canonical examples already exist.** This project carries FOUR live deployable
>    Profiles in `.assistant/` — `continuous-research.yaml` (v3), `pipeline-synthesis.yaml`
>    (v3), `circular-knowledge.yaml` (v3), `root-ghostproxy-rollout.yaml` (v4) — each with
>    wiki documentation pages in `wiki/domains/cross-domain/profile-*.md`. Authoring a
>    FIFTH profile would duplicate coverage; the T075 "one tailored example" intent is
>    already satisfied fourfold. What remains of T075 is reconciliation, not authoring.
> 2. **Gate validation (system python3 + yaml.safe_load, 2026-12-23):** continuous-research
>    v3, pipeline-synthesis v3, and root-ghostproxy-rollout v4 PASS all required top-level
>    + section gates and the forbidden-field check. **circular-knowledge v3 FAILS four
>    required-field gates:** (a) `action_surface.escalation_triggers` missing; (b)
>    `model_routing.preferences` missing; (c) `model_routing.cost_ceilings` missing; (d)
>    `success_criteria.observable_outcomes` missing (criteria are flat per-category lists).
> 3. **CK v3 `model_routing` additionally violates the schema's tool-agnosticism doctrine
>    verbatim** — it names vendor models as requirements (`primary:
>    anthropic/claude-opus-4-7`, `fallbacks: [anthropic/...]`), where the schema requires
>    "Abstract tier descriptions only. No vendor/model names as requirements" (and its
>    forbidden-fields list rejects vendor-coupled routing). The other three profiles use
>    the abstract `preferences.high/medium/low_complexity` + `cost_ceilings` shape.
> 4. **Remediation is a human-reviewed migration, not an agent edit.** Per the schema's
>    own versioning policy: "Migration across major versions is a human-reviewed operation
>    (never automated auto-mutation of Profiles)." A CK v3→v4 conforming rewrite (add
>    escalation_triggers, convert model_routing to the abstract tier shape, regroup
>    success_criteria under observable_outcomes) is surfaced here for operator decision —
>    the evolution-agent will NOT mutate the live profile autonomously.
> 5. **Stale Done-When items:** `.venv/bin/python -m tools.pipeline post` references a venv
>    that does not exist on this host (system `python3` is the rule); "Operator confirms
>    profile reflects this project's actual needs" cannot be ticked in an unattended run.
>
> Task `status` stays `draft` (promotion is operator-territory). This banner is additive —
> no historical content was removed.

> [!note] **Re-validation — 2026-12-29 (evolution-agent, unattended)** — All four findings
> above were re-validated read-only against the live `.assistant/` Profiles and schema v1
> (system python3 + yaml.safe_load): CR v3 / PS v3 / RGP v4 still PASS all gates; CK v3
> still FAILS the same four required subfield gates (action_surface.escalation_triggers,
> model_routing.preferences, model_routing.cost_ceilings,
> success_criteria.observable_outcomes). The verdict is unchanged and T075 stays `draft` —
> the remaining work (CK v3→v4 conforming migration) is operator-territory per the
> schema's versioning policy. Evidence log:
> `wiki/log/2026-12-29-t075-profile-revalidation.md`. No live Profile was mutated.

## Summary

Author the tailored profile for this project (the research wiki) (this project) at `.assistant/profile.yaml` (or path-TBD-by-T071) per the schema established in T071. The profile reflects this project's actual needs: knowledge curation, methodology stewardship, source ingestion, lesson distillation, gateway-driven orientation, P4 verification discipline, sacrosanct-verbatim quoting. Serves as the canonical reference for sister-project profiles (M006).

## Done When

- [ ] `.assistant/profile.yaml` exists at this project repo root (path per T071 outcome)
- [ ] Profile contains all 6 schema-required sections (Identity · Knowledge Scope · Action Surface · Model Routing · Prompt Templates · Success Criteria)
- [ ] Identity section: name=`assistant-profile`, project=`devops-solutions-information-hub`, owner=`operator`
- [ ] Knowledge Scope includes: `wiki/spine/`, `wiki/lessons/03_validated/`, `wiki/config/`, `raw/notes/`, MCP server `research-wiki`
- [ ] Action Surface allows: `wiki_search`, `wiki_read_page`, `wiki_log`, `wiki_gateway_orient`, `pipeline_post`; forbids `WebFetch` on corpus URLs, destructive git ops
- [ ] Prompt Templates honor sacrosanct verbatim quoting + behave-FROM-not-OVER doctrine
- [ ] Success Criteria includes: verbatim log entries per directive, monthly lesson promotions, 0 pipeline-post errors per session, target $30-50/month credit consumption
- [ ] `.venv/bin/python -m tools.pipeline post` returns 0 errors for the profile
- [ ] Operator confirms profile reflects this project's actual needs

## Relationships

- PART OF: [[e024-m003-assistant-profile-canonical-example|E024-M003 — this project Profile]]
- DEPENDS ON: [[T071-author-per-project-assistant-profile-schema-formal-definition|T071 — Profile Schema]]
- DEMONSTRATES: [[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]] by exemplary instance

## Backlinks

[[E024-M003 — this project Profile]]
[[T071 — Profile Schema]]
[[per-project-assistant-profile-pattern-tailored-config-to-spawn-ecosystem-runtimes|Pattern — Per-Project Assistant Profile]]
