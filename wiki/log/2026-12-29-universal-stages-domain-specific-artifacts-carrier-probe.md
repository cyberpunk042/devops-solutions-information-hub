---
title: "Universal Stages, Domain-Specific Artifacts — Carrier-Status Probe 2026-12-29"
type: note
note_type: session
domain: log
status: synthesized
confidence: high
created: 2026-12-29
updated: 2026-12-29
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh). Read-only probes only: local file reads, YAML parses under system python3. No mutation outside this log + the lesson-page banner."
sources:
  - id: probe-two-layer-config-live-2026-12-29
    type: observation
    file: "read-only: wiki/config/methodology.yaml, wiki/config/artifact-types.yaml, wiki/config/domain-profiles/*.yaml, wiki/config/templates/"
    description: "Census 2026-12-29: the lesson's prescribed two-layer split IS the live hub config structure. methodology.yaml v1.0 (2026-04-11) header verbatim: 'NOT hardcoded to any technology stack. Domain-specific details (path patterns, gate commands, forbidden zones) live in config/domain-profiles/*.yaml'; universal stages = document/design/scaffold/implement/test exactly as the lesson names them. artifact-types.yaml: 5 artifact categories; 6 stage_artifacts (type-definition, test-stub, implementation, integration-wiring, test-implementation, code-fix) carry domain_resolved: true — the generic-category-vs-domain-resolution split the 2026-04 hardcoding failure demanded. domain-profiles/ = 4 files (typescript, python-wiki, infrastructure, knowledge) — one per April domain; gate commands differ per profile (pipeline post / terraform validate+plan / pnpm toolchain) while stage NAMES + PURPOSES are shared. templates/ = 18 shared page-type templates (document/design layer is one set, as prescribed) + methodology/ subdir."
  - id: probe-chains-taxonomy-moved-2026-12-29
    type: observation
    file: "read-only: wiki/domains/cross-domain/methodology-artifacts/ + wiki/log/2026-12-26-artifact-taxonomy-and-chains-staleness-probe.md"
    description: "Stale-flag cause verified: DERIVED-FROM sources moved after the lesson's 2026-04-12 freeze — Methodology Artifact Taxonomy refreshed 2026-12-26 (staleness probe that day), Artifact Chain Python-Wiki / Infrastructure / Knowledge all refreshed 2026-12-26, Artifact Chain TypeScript-Node refreshed 2026-12-22. The four domain chain pages still exist and still carry the per-domain artifact tables the lesson cites."
  - id: probe-openarms-deprecation-frozen-2026-12-29
    type: observation
    file: "read-only: wiki/config/domain-profiles/typescript.yaml, wiki/ecosystem/project_profiles/openarms/identity-profile.md"
    description: "The lesson's OpenArms transfer evidence is historical and frozen: OpenArms deprecated 2026-12-21 per sacrosanct operator directive (verbatim quoted on the ecosystem profile). domain-profiles/typescript.yaml still names examples: [openarms, openfleet] and header comment 'For projects like OpenArms, OpenFleet' — header-example drift previously surfaced to operator review in the 2026-12-29 hardcoded-instances probe; not lane-fixed here. The transfer evidence (universal layer ported, domain layer replaced) remains valid as historical record."
tags: [evidence-log, ground-truth, hub-evolve, methodology, universal-stages, domain-specific, artifacts, domain-profiles, artifact-types, carrier-rotation, read-only, "2026-12-29", evolution-agent]
---

# Universal Stages, Domain-Specific Artifacts — Carrier-Status Probe (2026-12-29)

## Summary

Read-only carrier re-verification (2026-12-29, ai-workstation) for the lane-1
refresh of [[universal-stages-domain-specific-artifacts|Lesson — Universal
Stages, Domain-Specific Artifacts]] (page frozen `updated: 2026-04-12`, flagged
by `pipeline evolve --stale` because its DERIVED-FROM source Methodology Artifact
Taxonomy moved 2026-12-26). Verdict: **thesis HOLDS — and the two-layer split the
lesson discovered in April is now the enforced, census-verifiable structure of
this hub's own methodology engine.**

## Findings

1. **The universal layer is live and generic.** `wiki/config/methodology.yaml`
   (v1.0, 2026-04-11) defines exactly the five stages the lesson names —
   document → design → scaffold → implement → test — with a header that is the
   lesson's own rule as config policy: *"NOT hardcoded to any technology stack.
   Domain-specific details (path patterns, gate commands, forbidden zones) live
   in config/domain-profiles/\*.yaml."* Stage definitions carry
   allowed/forbidden output categories, not file types.

2. **The domain layer is live and resolved.** `wiki/config/domain-profiles/`
   holds exactly four profiles — typescript, python-wiki, infrastructure,
   knowledge — one per April domain. The gate-command divergence the lesson
   predicts is the actual content: `python3 -m tools.pipeline post` (wiki),
   `terraform validate`/`plan` (infrastructure), pnpm toolchain (TypeScript).
   Stage names and purposes are shared; artifacts are not.

3. **The hardcoding-failure fix from April is encoded as a flag.**
   `wiki/config/artifact-types.yaml` marks 6 stage_artifacts
   (`type-definition`, `test-stub`, `implementation`, `integration-wiring`,
   `test-implementation`, `code-fix`) `domain_resolved: true` — generic
   categories whose paths/gates each domain profile must resolve. The
   TypeScript-in-generic-config failure the lesson records was fixed by
   exactly this mechanism.

4. **Stale-flag cause is source-movement, not thesis decay.** All four domain
   chain pages and the taxonomy exist and were refreshed 2026-12-22/26
   (artifact-taxonomy staleness probe that day). Their refreshes did not alter
   the split the lesson asserts.

5. **Historical evidence frozen, not scrubbed.** The OpenArms → research-wiki
   transfer evidence stands as historical record; OpenArms was deprecated
   2026-12-21 per the sacrosanct operator directive. The residual
   `examples: [openarms, openfleet]` header drift in
   `domain-profiles/typescript.yaml` was already surfaced for operator review
   in the sibling
   [[2026-12-29-hardcoded-instances-carrier-probe|hardcoded-instances probe]]
   and is likewise not lane-fixed.

## Verdict

No correction needed to the lesson body. Refresh = dated banner + `updated:`
stamp + this evidence log, consistent with the 2026-12-29 sibling-lane
carrier-probe convention. No maturity promotion (operator-territory).