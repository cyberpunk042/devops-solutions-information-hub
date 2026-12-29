---
title: "Hardcoded Instances Fail — Carrier-Status Probe 2026-12-29"
type: note
domain: cross-domain
status: active
confidence: high
created: 2026-12-29
updated: 2026-12-29
sources: []
tags: [probe, evolution-agent, carrier-status, hardcoded-instances, framework, evidence, read-only]
---

# Hardcoded Instances Fail — Carrier-Status Probe 2026-12-29

## Summary

Read-only carrier-status probe (evolution-agent, lane 1) backing the 2026-12-29
refresh banner on [[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded
Instances Fail — Build Frameworks Not Solutions]]: **thesis HOLDS** — the fix the
lesson prescribes (framework defines HOW TO DEFINE; instances fill it in) is now the
live, verified structure of this hub's own methodology engine, and the deprecated
April evidence project (OpenArms) is recorded as frozen historical state. No
maturity promotion.

Evidence log for the layered refresh banner on
[[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail —
Build Frameworks Not Solutions]] (lane 1, stale per `pipeline evolve --stale`;
updated 2026-04-12, DERIVED-FROM source "Methodology Framework" refreshed
2026-12-22 by a sibling lane).

Read-only probes against this hub's `wiki/config/` tree and `/home/jfortin/sovereign-os`
at HEAD `d9872b29`, 2026-12-29 ~08:2x UTC.

## Findings

1. **The framework/instance split the lesson demands is live in the config engine.**
   `wiki/config/methodology.yaml` opens with its own charter comment: *"NOT
   hardcoded to any technology stack. Domain-specific details (path patterns, gate
   commands, forbidden zones) live in config/domain-profiles/\*.yaml."* The stage
   vocabulary (document/design/scaffold/implement/test) is defined generically with
   `allowed_outputs`/`forbidden_outputs`/`readiness_range` — HOW TO DEFINE, not WHAT
   IS DEFINED — exactly the lesson's Insight table.

2. **`stage_artifacts` in `wiki/config/artifact-types.yaml` carries the exact
   distinction the lesson draws.** Seven categories are marked `domain_resolved: true`
   (type-definition, test-stub, implementation, integration-wiring, test-implementation,
   code-fix, …) with the comment *"These define artifact CATEGORIES used in model chain
   definitions. Domain profiles resolve them to concrete paths and gate commands."*
   The category layer says WHAT KIND; the domain-profile layer says WHERE/HOW for one
   project. That is the framework/instance boundary encoded as data, not prose.

3. **The Phase-2 recovery shape survived: universal layer + domain layer.**
   Four domain profiles exist (`infrastructure.yaml`, `python-wiki.yaml`,
   `typescript.yaml`, `knowledge.yaml`), each layering `stage_overrides` (gate
   commands, path patterns, forbidden zones) over the universal stages — the
   methodology.yaml comment confirms: *"Projects import this and layer
   domain-specific overrides via domain profiles."* Three SDLC profiles
   (`simplified`/`default`/`full`) and four methodology profiles
   (`stage-gated`/`spec-driven`/`agile-ai`/`test-driven`) additionally vary the
   stage sequence itself by profile rather than hardcoding one pipeline.

4. **Sovereign-os is the live external carrier of the same doctrine.** At HEAD
   `d9872b29`, `docs/sdd/000-charter.md` lines 102–114 encode the SFIF lifecycle
   (operator verbatim *"we remember the SFIF, Skaffold, Fundation, Infrastructure,
   Features"*) as a **stage table with per-stage deliverables and PR ranges** —
   a project-level INSTANCE of the generic `project-lifecycle` model that
   methodology.yaml now defines (stages `[scaffold, foundation, infrastructure,
   features]`, `composition: nested`, per-stage `composition_model` chains).
   The charter BUILDS ON line traces to this hub's own 2026-04-09 raw directive —
   framework defined here, instance realized there, no rewriting required.

5. **Historical caveat — the April evidence project is frozen, the lesson is not.**
   The Phase-1 failure evidence (OpenArms's 846-line methodology-document-chain.md
   used as blueprint) names OpenArms, **deprecated 2026-12-21** per sacrosanct
   operator directive (verbatim in
   `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`:
   *"it still talk about openarms but that is deprecated, an old idea no longer
   needed"*; `~/openarms` confirmed ABSENT 2026-12-23, see
   [[2026-12-29-follow-method-of-work-carrier-probe|sibling probe]]). The April
   quotes and the OpenArms blueprint reference are retained as historical citation;
   the anti-pattern doctrine is undeprecated and, per findings 1–4, now carried by
   the hub's own config engine and sovereign-os.

6. **Residual drift recorded, not fixed (not this lane's to mutate configs).**
   `wiki/config/domain-profiles/typescript.yaml` still lists
   `examples: [openarms, openfleet]` in its header comment. `wiki/config/README.md`
   already carries the 2026-12-24 ecosystem note that these entries are "retained
   for provenance, not live state", and `sister-projects.yaml` carries the
   deprecation banner — so the drift is documented at the registry layer. Annotating
   the typescript.yaml header comment is left to operator review (config edits
   follow the hub's banner conventions; nothing is deleted either way).

## Verdict

Thesis HOLDS. Carrier rotation: April evidence (OpenArms Phase-1 failure, the
restart itself) is frozen history; the live carriers are this hub's methodology
engine (generic stages + `domain_resolved` artifact categories + profile layers)
and sovereign-os's charter-encoded SFIF instance. No numeric drift in the lesson.
No maturity promotion (lessons promotion stays with human review).

## Relationships

- EVIDENCES: [[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail — Build Frameworks Not Solutions]]
- CROSS-REF: [[2026-12-29-methodology-framework-carrier-probe|Methodology Framework Carrier Probe (2026-12-29)]]
- CROSS-REF: [[2026-12-29-follow-method-of-work-carrier-probe|Follow the Method of Work Carrier Probe (2026-12-29)]]

## Backlinks

[[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail — Build Frameworks Not Solutions]]
[[Methodology Framework Carrier Probe (2026-12-29)]]
[[Follow the Method of Work Carrier Probe (2026-12-29)]]
