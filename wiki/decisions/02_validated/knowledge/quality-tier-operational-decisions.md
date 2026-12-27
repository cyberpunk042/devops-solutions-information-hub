---
title: Decision — Quality Tier Operational Decisions
aliases:
  - "Decision — Quality Tier Operational Decisions"
  - "Decision: Quality Tier Operational Decisions"
type: decision
domain: cross-domain
layer: 6
status: synthesized
confidence: medium
maturity: growing
derived_from:
  - "Skyscraper, Pyramid, Mountain"
  - "Methodology Framework"
reversibility: easy
created: 2026-04-10
updated: 2026-12-27
last_reviewed: 2026-12-27
sources:
  - id: log-quality-tier-indicators-probe-2026-12-27
    type: note
    file: wiki/log/2026-12-27-quality-tier-indicators-live-carrier-probe.md
    title: Ground-truth probe — Quality Tier indicator carriers re-measured on live tooling
    ingested: 2026-12-27
authorship_note: "2026-12-27 hub-evolve layered staleness banner; April-2026 text retained verbatim (adding≠discarding)"
tags: [quality-tiers, skyscraper, pyramid, mountain, leading-indicators, equilibrium, organizational, design-decisions]
---

# Decision — Quality Tier Operational Decisions

> [!warning] 2026-12-27 staleness banner (hub-evolve, layered — April text below retained verbatim)
> This decision was written 2026-04-10/13; its three resolved questions are
> interpretive and stand, but its central operational claim — "observable TODAY
> using the wiki's own tooling" — was re-measured against 2026-12-27 ground
> truth (evidence: [[log-quality-tier-indicators-probe-2026-12-27|Ground-truth
> probe]]). **(1)** Lint trend: `tools/lint.py` computes a current snapshot
> only and persists **no per-run history**, so the prescribed "trend analysis"
> has no historical store in the tool — the measurable substitute is the
> git-recorded post-chain output (149 commits since 2026-12-20 carry
> post-chain PASS lines) plus the ops upkeep/dashboard logs. **(2)** Orphan
> growth: live — `pipeline gaps` (547 orphaned targets, 478 disconnected) and
> lint orphan_pages (6). **(3)** Stale accumulation: live — `evolve --stale`
> (60 stale evolved pages) and `evolve --review` (5 promotion-ready seeds).
> **(4)** Stage-gate skips: git-log audit live; no gate-skip pattern in the
> 2026-12-20+ sample. **Carrier change:** the April text's "watcher daemon"
> does not exist on ai-workstation (two-daemon WSL↔Windows architecture is
> historical under the single-OS workflow since 2026-06-10); the maintenance
> loop now runs on scheduled agents — the hub-evolve cron lane, ops-dashboard
> automation, sovereign-dashboards.service, daily health/upkeep logs. The
> stable-equilibrium claim survives (continuous investment is empirical: 202
> commits since 2026-12-01), but the failure mode changed from "daemon dies"
> to "cron stalls" — surfaced as an operator question, not reversed here.
> Lint-history storage (build a lint log vs read trend from git/ops logs) is
> left to operator review; this lane does not add tooling.

## Summary

Three open questions from Skyscraper, Pyramid, Mountain resolved by cross-referencing the Methodology Framework, Immune System Rules, and operational experience from the ecosystem. The questions are about detecting Pyramid→Mountain regression, whether Pyramid is a stable equilibrium, and applying the analogy to organizational architecture.

> [!success] Resolved decisions
>
> | Question | Decision | Confidence |
> |----------|----------|------------|
> | Leading indicators of Pyramid→Mountain regression | 4 measurable signals from the wiki's own tooling | High — observable today |
> | Is Pyramid a stable equilibrium? | Yes, IF maintenance investment is continuous. Neglect = decay. | High — matches maintenance economics |
> | Organizational architecture application | Yes — same 3 tiers apply to teams and processes | Medium — theoretical, needs instances |

## Decision

> [!warning] Four leading indicators that a Pyramid is sliding toward Mountain
>
> | Signal | How to Detect | Tool |
> |--------|--------------|------|
> | Increasing lint issues over time | Lint count trending up across `pipeline post` runs | `tools/lint.py` trend analysis |
> | Growing orphan pages | Pages created without relationships | `pipeline gaps` orphan count |
> | Stale pages accumulating | `updated` dates falling behind, no evolution activity | `pipeline evolve --review` |
> | Stage gates being skipped | Commits without stage names, tasks at 100% without all stages | Git log audit |
>
> These are observable TODAY using the wiki's own tooling. The lint-to-zero effort the 2026-04-12 session was itself a Mountain→Pyramid recovery operation — lint 103→1 is the metric.

**Pyramid IS a stable equilibrium — with continuous investment.** A Pyramid that receives regular maintenance (weekly `pipeline chain review`, periodic `evolve --score`, lint monitoring) remains Pyramid indefinitely. Decay happens when maintenance stops — not from some inherent instability. This matches the LLM Wiki Pattern's maintenance economics: "LLMs don't get bored." With automated maintenance (post-chain, watcher daemon, evolution pipeline), the cost of sustaining Pyramid is near-zero. Without automation, it requires human discipline — which historically fails.

**The analogy applies to organizations.** A Mountain organization has ad-hoc processes, undocumented decisions, tribal knowledge. A Pyramid organization has documented processes with known compromises. A Skyscraper organization has clean processes designed from principles. The same SFIF progression applies: scaffold the org structure, build the foundation (hiring, roles), add infrastructure (processes, tooling), then deliver features (products). The analogy extends naturally — but needs concrete organizational instances to validate beyond theory.

## Alternatives

### Alternative: Continuous quality scoring instead of discrete tiers

> [!warning] Rejected — tiers force a decision, scores enable avoidance
> A continuous quality score (0-100) lets teams say "we're at 67" without deciding what tier they're targeting. Three discrete tiers force a conscious choice: "we're building a Pyramid here, not a Skyscraper, and here's why." The value of the analogy is in the CHOICE, not the measurement.

## Rationale

The decisions make the quality tier analogy operational rather than theoretical. Leading indicators use existing tooling. Pyramid stability depends on automated maintenance (which this wiki has). Organizational application is a valid extension but needs validation.

## Reversibility

All easy. These are interpretive frameworks, not infrastructure commitments.

## Dependencies

- [[skyscraper-pyramid-mountain|Skyscraper, Pyramid, Mountain]] — resolves all 3 open questions
- [[methodology-framework|Methodology Framework]] — quality dimension is a framework parameter

> [!info] SDLC Profile Context
> This decision was calibrated for a solo operator monitoring quality with wiki tooling. At different profile levels:
> - **Simplified chain:** Regression signals may be limited to a single lint pass — fewer leading indicators available, so manual review matters more.
> - **Full chain:** At fleet level, quality tiers need automated assessment — an agent dashboard tracking lint trends, orphan counts, and staleness per project replaces manual observation.
> See [[sdlc-customization-framework|SDLC Customization Framework]] for profile details.

### How This Connects — Navigate From Here

> [!abstract] From This Page → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What model does this refine?** | [[skyscraper-pyramid-mountain|Skyscraper, Pyramid, Mountain]] |
> | **Related framework decision** | [[methodology-framework-design-decisions|Decision — Methodology Framework Design Decisions]] |
> | **What enforces the maintenance loop?** | [[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]] |
> | **What principle governs this?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **Where does this fit?** | [[methodology-system-map|Methodology System Map]] |

## Relationships

- DERIVED FROM: [[skyscraper-pyramid-mountain|Skyscraper, Pyramid, Mountain]]
- RELATES TO: [[methodology-framework|Methodology Framework]]
- RELATES TO: [[immune-system-rules|Immune System Rules]]
- RELATES TO: [[methodology-framework-design-decisions|Decision — Methodology Framework Design Decisions]]
- INSTANTIATED BY: [[log-quality-tier-indicators-probe-2026-12-27|Ground-truth probe — Quality Tier indicator carriers (2026-12-27)]]

## Backlinks

[[skyscraper-pyramid-mountain|Skyscraper, Pyramid, Mountain]]
[[methodology-framework|Methodology Framework]]
[[immune-system-rules|Immune System Rules]]
[[methodology-framework-design-decisions|Decision — Methodology Framework Design Decisions]]
[[Ground-truth probe — Quality Tier indicator carriers (2026-12-27)]]
