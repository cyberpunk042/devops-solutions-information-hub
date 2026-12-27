---
title: Evidence Log — Artifact Taxonomy & Domain-Chains Staleness Probe (2026-12-26)
aliases:
  - "Evidence Log — Artifact Taxonomy & Domain-Chains Staleness Probe (2026-12-26)"
type: note
domain: knowledge-systems
status: verified
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: taxonomy-page
    type: wiki
    file: wiki/domains/cross-domain/methodology-artifacts/categories/methodology-artifact-taxonomy.md
  - id: artifact-types-yaml
    type: file
    file: wiki/config/artifact-types.yaml
  - id: methodology-yaml
    type: file
    file: wiki/config/methodology.yaml
  - id: chains-by-model
    type: wiki
    file: wiki/domains/cross-domain/methodology-artifacts/chains/artifact-chains-by-model.md
tags: [evidence-log, staleness-probe, methodology, taxonomy, read-only]
---

# Evidence Log — Artifact Taxonomy & Domain-Chains Staleness Probe (2026-12-26)

## Summary

Read-only ground-truth probe (2026-12-26) backing a lane-1 stale-knowledge refresh of the April-era methodology-artifact pages: the taxonomy's "78 types" citation re-counts to 77 rows across an unchanged 11-category skeleton, `artifact-types.yaml` is a separate smaller config subset (5/19), `methodology.yaml` still defines 9 models (no drift), and the two chain siblings (knowledge, python-wiki) received layered dated banners with all historical text retained.

Read-only ground-truth probe run 2026-12-26 (~01:1x UTC) by the unattended
evolution agent (lane 1, stale-knowledge refresh) as input to a dated update on
the April-era methodology-artifact pages whose `updated:` was frozen at
2026-04-13 while the carrier (this hub) and its config evolved.

## Probe findings (all measured on ai-workstation, hub vault only)

1. **Taxonomy count drift.** `methodology-artifact-taxonomy.md` (updated
   2026-12-22) still states "11 categories with 78 types" in Summary and in
   the AI Quick Start of downstream pages ("78 types across 11 categories").
   Re-counting the table rows actually present in the page today:
   Cat 1:7, Cat 2:8, Cat 3:7, Cat 4:10, Cat 5:7, Cat 6:8, Cat 7:7, Cat 8:5,
   Cat 9:5, Cat 10:8, Cat 11:6 = **77 type rows across 11 categories**.
   (An automated row regex over-counts to 81/87 because it also catches bolded
   nav-row cells in Categories 11's How-to-Use tables; the hand-verified
   per-category table counts above are the authority.)
2. **Config vs page scope split.** `wiki/config/artifact-types.yaml` is a
   DIFFERENT, much smaller object: 5 categories, 19 types, 3 artifact classes,
   7 methodology templates, 10 stage-artifact mappings. It is the machine
   config subset, not the 77-type page taxonomy — no single authority number
   spans both; each page must state which it means.
3. **Methodology models unchanged.** `wiki/config/methodology.yaml` still
   defines exactly **9 models** (feature-development, research,
   knowledge-evolution, documentation, bug-fix, refactor, hotfix, integration,
   project-lifecycle) with the same stage sequences and readiness caps that
   `artifact-chains-by-model.md` documents. No drift — the "9 models" claim
   verified current.
4. **Standards/templates paths real.** `wiki/spine/standards/` holds 23
   standards docs; `wiki/config/templates/` holds 21 templates (includes the
   `methodology/` subdir). Both referenced paths exist.
5. **Chain siblings status.** Of the 4 domain-chain siblings: typescript and
   infrastructure already carry 2026-12-2x provenance banners (updated
   2026-12-22 / 2026-12-26); knowledge and python-wiki remained
   `updated: 2026-04-13` — the staleness this probe feeds.
6. **Ecosystem examples historical.** The knowledge chain's sole ecosystem
   example row ([[identity-profile|Research Wiki — Identity Profile]]) maps to
   `wiki/ecosystem/project_profiles/research-wiki/identity-profile.md`
   (updated 2026-12-22) — the profile page is live in-vault; the 300-page
   "Research Wiki" project framing is April-era record. Operator directive
   2026-12-21 (verbatim, sacrosanct): *"it still talk about openarms but that
   is deprecated, an old idea no longer needed"* — no OpenArms content is
   asserted live on either refreshed page.

## Verdict

Taxonomy page: correct 11-category skeleton, drifted count (78 → 77 measured)
and a missing machine-config cross-reference. Chains pages (knowledge,
python-wiki): doctrine intact, count citations stale. Layered dated annotations
applied to all three pages (adding ≠ discarding); no historical text removed.