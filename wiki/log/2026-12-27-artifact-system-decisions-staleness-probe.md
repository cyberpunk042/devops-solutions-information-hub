---
title: "Evidence Log — Artifact-System Decisions Staleness Probe (2026-12-27)"
aliases:
  - "Artifact-System Decisions Staleness Probe"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
sources:
  - id: pipeline-evolve-stale
    type: tool
    file: tools/pipeline.py
    title: "pipeline evolve --stale (top of list: Artifact System Design Decisions, updated 2026-04-13)"
  - id: gateway-compliance
    type: tool
    file: tools/gateway.py
    title: "python3 -m tools.gateway compliance — structural tiers + operational checks"
  - id: ops-log
    type: wiki
    file: wiki/log/ops
    title: "This hub's ops log surface (DIGEST, upkeep, backlog, health, ALERT lifecycle)"
tags: [evidence, probe, methodology, decisions, staleness, evolution-agent]
---

# Evidence Log — Artifact-System Decisions Staleness Probe (2026-12-27)

## Summary

Read-only probe backing the 2026-12-27 layered staleness banner on
`wiki/decisions/02_validated/methodology/artifact-system-design-decisions.md`.
Flagged by `python3 -m tools.pipeline evolve --stale` (top of the 61-page stale
list; sources Methodology Artifact Taxonomy updated 2026-12-26 and three
standards-and-guides pages updated 2026-12-22/24).

## Probes and findings (all read-only, 2026-12-27)

1. **Decision 1 (ONE requirements template, scale-aware guidance):**
   `wiki/config/templates/methodology/requirements-spec.md` EXISTS and is the
   single template. It is epic/module-shaped (FR/NFR/AC/Out-of-Scope/Module
   Breakdown sections with guidance comments) but does NOT yet carry the
   scale-aware branch comments the decision describes ("For epics: include
   business context. For tasks: focus on FR/AC only."). Decision holds; the
   guidance layer is thin.

2. **Decision 2 (Interface Spec in Tech Spec by default):**
   `wiki/config/templates/methodology/tech-spec.md` EXISTS; line 22 defines a
   tech spec as "LOOKUP material — API tables, interface definitions, …" —
   interface content lives IN the tech spec. Decision carrier verified live.

3. **Decision 3 (Bridge pattern RECOMMENDED/REQUIRED on mismatch):**
   No bridge template in `wiki/config/templates/` (grep: zero hits). The
   doctrine is carried in prose:
   `wiki/domains/cross-domain/methodology-artifacts/categories/construction-and-testing-artifacts.md`
   lines 61/235-246 (bridge/adapter universal pattern, RESOLVED question
   linking back to this decision) and
   `wiki/spine/models/foundation/model-methodology.md` (v6 hardened with
   bridge pattern + compliance). Decision holds as doctrine; no tooling carrier.

4. **Decision 4 (Scaffold self-check before /stage-complete):**
   No `/stage-complete` gate command exists in `tools/` (grep: zero hits for
   stage-complete/stage_complete). No scaffolder-enforced self-check. The
   decision's own upgrade trigger ("When harness exists, make it blocking")
   is therefore not fired — status remains advisory, and in practice the
   advisory self-check has no enforcement surface yet.

5. **Decision 5 (Compliance automated):**
   `python3 -m tools.gateway compliance` is LIVE and implemented
   (`tools/gateway.py` `query_compliance` + `query_compliance_operational`,
   2026-12-27 run): structural Tier 3/4 (Tier 4 missing only `.mcp.json`),
   plus operational checks that verify artifacts are USED (hooks wiring,
   CLAUDE.md operational structure, fresh manifest evidence). This is a
   STRONGER carrier than the decision's "basic compliance check" — the trigger
   "when fleet operations need detailed compliance metrics" is arguably met.
   Note: it is adoption-tier compliance, not per-epic stage-sequence compliance.

6. **Decision 6 (Completion logs required at epic/module scale):**
   Carrier is the hub's own ops log: `wiki/log/ops/` holds DIGEST.md, daily
   upkeep logs, backlog reports, health reports, and the ALERT lifecycle
   (`wiki/log/ops/reports/ALERT-cleared-*.md`) maintained by the 24/7 agents —
   the same carrier documented in the 2026-12-24 membership note on
   `deployment-closure-monitoring-artifacts.md`. Decision holds operationally.

7. **Historical caveat:** this decision page (and its alternatives) cite
   OpenArms/OpenFleet as ecosystem references. OpenArms is DEPRECATED per
   operator directive 2026-12-21 (verbatim, sacrosanct): *"it still talk about
   openarms but that is deprecated, an old idea no longer needed"*
   (`raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`).
   Neither project exists on this host. Historical text retained verbatim
   (adding ≠ discarding).

## Disposition

All six decisions HOLD; no reversal warranted. Two drift notes surfaced for
operator attention (lane does not build tooling): (a) the scale-aware guidance
comments in the requirements-spec template are thinner than the decision
describes; (b) Decision 5's "detailed compliance metrics" trigger may now be
fired by `gateway compliance`'s operational checks — a human should decide
whether that re-points the decision text.