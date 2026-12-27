---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Methodology Framework Design Decisions vs live wiki/config carrier: lookup engine + 3 quality tiers + promotion semantics ARE encoded in methodology.yaml; semver carrier absent; ecosystem scale drifted 4→7 sister projects (2 deprecated)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-methodology-yaml-2026-12-27
    type: observation
    file: "wiki/config/methodology.yaml (model_selection:, composition_rules:, quality_tiers: blocks)"
    description: "Live read 2026-12-27: model_selection: encodes the lookup-table decision exactly — by_task_type maps 10 task types (epic/module/task/bug/research/docs/refactor/hotfix/integration/evolve) to models, plus ordered overrides (first match wins). quality_tiers: defines exactly 3 (skyscraper/pyramid/mountain), with defaults: quality_tier skyscraper. composition_rules: declares nested/conditional-initial/conditional-runtime/sequential/parallel patterns. conditional_runtime.valid_promotions preserves completed stages and appends the new model's remaining stages. No 'version:' key exists anywhere in the file — only the header comment '# Version: 1.0 (2026-04-11)'; git history shows last content change 2026-04-15 (d9fe31e), file frozen since."
  - id: probe-quality-override-2026-12-27
    type: observation
    file: "wiki/config/methodology.yaml + wiki/config/artifact-types.yaml (grep quality_override)"
    description: "Grep for 'quality_override' across live config returns ZERO hits. The decision's frontmatter escape hatch (quality_override: {design: skyscraper}) has no schema carrier — it is a declared convention, matching the hub's recurring 'declarations aspirational until infrastructure verifies' pattern."
  - id: probe-sister-projects-2026-12-27
    type: observation
    file: "wiki/config/sister-projects.yaml"
    description: "Registry lists 7 sister projects: openarms (DEPRECATED 2026-12-23), openfleet (DEPRECATED 2026-12-26), aicp (DEPRECATED 2026-12-26), devops-control-plane, openclaw, root-modules, selfdef. This directly contradicts the decision page's April-era scale assumption of 'a 4-project ecosystem with 1 operator' and its stated upgrade trigger 'automate when the ecosystem exceeds 4 projects' — the ecosystem passed that threshold in April (7 registered) while 3 entries are now deprecated, so live membership is 4 active + 3 historical. The trigger condition as written has fired, but the automated-compatibility tooling was never built."
  - id: probe-sfif-sync-2026-12-27
    type: observation
    file: "wiki/config/methodology.yaml (composition_rules.parallel) + repo grep for SFIF track-sync"
    description: "The parallel composition rule explicitly names 'execution track + PM track + knowledge track running in parallel' with 'no artifact or stage dependencies cross tracks' — corroborating the decision's soft-sync position. No hard-sync gate or SFIF boundary-check carrier exists in config or tools; soft sync remains convention-level."
tags: [evidence-log, ground-truth, methodology-framework, design-decisions, methodology-yaml, config-carrier, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Methodology Framework Design Decisions vs live config carrier (2026-12-27)

## Summary

Read-only probe supporting the 2026-12-27 layered refresh of
[[methodology-framework-design-decisions|Decision — Methodology Framework
Design Decisions]] (frozen `updated: 2026-04-13`, empty `sources:`), flagged
by `pipeline evolve --stale` this run (sources 'Methodology Framework',
'Stage-Gate Methodology', 'Task Type Artifact Matrix' all updated
2026-12-22). Verdict: this is the strongest carrier alignment of the April
decision pages probed to date — most decisions ARE encoded in the live
config layer; two claims (semver carrier, ecosystem scale) have drifted.

## Findings

1. **Selection-engine lookup table: encoded and live.** The decision's "lookup
   table with fallback, simple first" is realized verbatim:
   `model_selection.by_task_type` maps 10 task types to models with ordered
   overrides (first match wins) and the config header itself states "Selection:
   task_type is the PRIMARY selector". No scoring engine exists — consistent
   with the decision's YAGNI trigger (never fired to a required upgrade).

2. **Three quality tiers: encoded and live.** `quality_tiers:` defines exactly
   skyscraper/pyramid/mountain; `defaults: quality_tier: skyscraper`. The
   "no intermediate levels" decision has a clean carrier. BUT the
   `quality_override: {design: skyscraper}` frontmatter escape hatch has NO
   schema carrier (zero grep hits) — convention only.

3. **Mid-execution model change: encoded and live.**
   `composition_rules.conditional_runtime.valid_promotions` encodes the
   promotion graph; `promotion_rules` preserve completed stages and append the
   new model's remaining stages — the decision's "promote, don't restart" is
   in config, with the honest annotation "actual promotion is agent logic".

4. **Declarative composition: encoded.** `composition_rules:` declares
   nested / conditional-initial / conditional-runtime / sequential / parallel,
   with `implementation_location` annotations separating config-declared
   conditions from code-evaluated evaluation — exactly the decision's
   declarative/imperative split.

5. **Track synchronization: corroborated, convention-level.** The parallel
   rule names execution/PM/knowledge tracks with no cross-track dependencies,
   matching the soft-sync stance. No SFIF-boundary sync gate exists in config
   or tools; it remains a review convention (as the decision itself framed it).

6. **Versioning: NO carrier — drifted.** The decision prescribes "semver on
   methodology.yaml". Live file has no `version:` key — only a stale header
   comment `# Version: 1.0 (2026-04-11)`; last content change 2026-04-15
   (d9fe31e). The file has been frozen ~8.5 months; the semver discipline was
   declared in April but never implemented in the carrier.

7. **Ecosystem scale: drifted 4 → 7 (then 3 deprecated).** The page and its
   SDLC-profile context box assume "a 4-project ecosystem with 1 operator" and
   set the automation trigger at ">4 projects". `sister-projects.yaml` lists 7
   projects — the trigger threshold was crossed in April — of which 3 are now
   deprecated with layered banners (openarms 2026-12-23, openfleet and aicp
   2026-12-26), leaving 4 active members. Ironically live membership equals
   the original number, but the "exceeds 4" trigger as literally written fired
   and the automated compatibility checking it would have demanded was never
   built.

## Disposition

No decision is reversed or rewritten (lane does not reverse). The page gets a
dated staleness banner recording: decisions 1-4 + 6 carrier-verified live;
decision 5 (semver) declared-but-unimplemented; the scale premise updated to
the 2026-12-27 registry state with the deprecated-membership annotation.
This probe is the evidence artifact.