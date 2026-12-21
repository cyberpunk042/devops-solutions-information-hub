---
title: "Synthesis — Operator Directives (2026-04-13/14): Genericize the Model Pages, and the Three Evolved Knowledge Pages Distilled from Convergent Evidence"
aliases:
  - "Genericize Model Pages + Evolved Knowledge Pages Directive"
  - "Synthesis — Operator Directives (2026-04-13/14): Genericize Model Pages + Evolved Knowledge Pages"
type: source-synthesis
domain: knowledge-systems
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
last_reviewed: 2026-12-21
sources:
  - id: directive-2026-04-13-genericize-model-pages
    type: directive
    file: raw/notes/2026-04-13-genericize-model-pages.md
    title: "Directive — Genericize 3 model pages (2026-04-13)"
    description: "Verbatim operator directive — 'the whole point of this Wiki LLM is to be flexible and appropriate and show the proper options' — ordering fixes to 3 model pages that presented project-specific instances as universal frameworks (model-ecosystem.md described one 5-project ecosystem as the whole page; model-notebooklm.md presented one Google tool as if it were a model; model-local-ai.md was entirely AICP-specific). Required shape per page: GENERIC FRAMEWORK section first, then the specific ecosystem instance demoted to ONE example."
    ingested: 2026-04-13
  - id: directive-2026-04-14-evolved-knowledge-pages
    type: directive
    file: raw/notes/2026-04-14-directive-evolved-knowledge-pages.md
    title: "Directive — Create 3 evolved knowledge pages from convergent evidence (2026-04-14)"
    description: "Verbatim operator directive — 'Create 3 evolved knowledge pages (lessons/patterns) from convergent evidence in the recent source ingestion. These sources have converged on strong signals — your job is to DISTILL them into proper evolved pages.' Fixes the maturity thresholds (lesson: >=3 independent evidence items from different sources; pattern: >=2 concrete instances; principle: >=3 lessons that derive from it), the frontmatter requirement, and the [[slug|title]] wikilink convention. Names the three pages: lesson 'If You Can Verify, You Converge' (evidence: AutoBE, HRM/TRM, pipeline post, OpenArms 4), pattern 'Three-Layer Agent Context Architecture' (instances: Claude Code ecosystem, BMAD-METHOD, this wiki), lesson 'Specs-as-Code-Source Inverts the Traditional Hierarchy' (evidence: spec-kit, OpenSpec, BMAD-METHOD, own methodology)."
    ingested: 2026-04-14
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - genericize
  - model-pages
  - framework-vs-instance
  - evolved-knowledge
  - distillation
  - maturity-thresholds
  - lessons
  - patterns
  - convergence
  - second-brain
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[src-2026-04-13-directive-master-review-knowledge-sweep|Synthesis — Operator Directive (2026-04-13): Master Review and Knowledge Sweep]]"
      - "[[src-2026-04-12-13-wiki-quality-sweep-and-reorg-directives|Synthesis — Wiki Quality Sweep and Reorganization Directives (2026-04-12/13)]]"
  - verb: FEEDS INTO
    targets:
      - "[[if-you-can-verify-you-converge|If You Can Verify, You Converge]]"
      - "[[specs-as-code-source-inverts-hierarchy|Specs-as-Code-Source Inverts the Traditional Hierarchy]]"
      - "[[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]]"
  - verb: RELATES TO
    targets:
      - "[[knowledge-evolution-pipeline|Knowledge Evolution Pipeline]]"
      - "[[model-wiki-design|Model — Wiki Design]]"
---

# Synthesis — Genericize the Model Pages + the Three Evolved Knowledge Pages (2026-04-13/14)

## Summary

Two consecutive operator directives from the 2026-04-13/14 quality arc, both governing HOW wiki knowledge is shaped rather than what it says, and both now fully realized in the vault.

**Directive 1 — Genericize 3 model pages (2026-04-13).** The operator's verbatim rationale: *"the whole point of this Wiki LLM is to be flexible and appropriate and show the proper options."* Three model pages violated that by presenting one project-specific instance as if it were the universal framework: `model-ecosystem.md` described a single 5-project ecosystem for its entire length, `model-notebooklm.md` presented one Google tool as though it were a model, and `model-local-ai.md` was entirely AICP-specific. The prescribed fix is a shape rule, not just a cleanup: every affected page must lead with a **GENERIC FRAMEWORK** section, then carry the specific ecosystem instance demoted to **ONE example** among the possible ones. The rule generalizes: model pages in this wiki describe option-spaces and selection criteria; a named project appears only as an instantiation. This is the same framework-vs-instance de-biasing that ran through the L2 sweep's first test ("models as systems, not reading lists") and shows up in the [[src-2026-04-12-13-wiki-quality-sweep-and-reorg-directives|2026-04-12/13 sweep cluster]] as "4 domain chains genericized (options by SDLC level, project profiles for specific instances)" in [[model-wiki-design|Model — Wiki Design]]'s v2.0 architecture note.

**Directive 2 — Create 3 evolved knowledge pages from convergent evidence (2026-04-14).** Verbatim: *"These sources have converged on strong signals — your job is to DISTILL them into proper evolved pages."* The directive is load-bearing twice over: it names the three pages to create, AND it codifies the maturity thresholds that define when raw source syntheses may be distilled into evolved-layer knowledge — **lesson: >=3 independent evidence items from different sources; pattern: >=2 concrete instances; principle (future): >=3 lessons that derive from it** — plus the YAML-frontmatter and `[[slug|title]]` wikilink conventions. The three products now exist:

> [!success] Directive 2's three pages — all delivered
> - **Lesson [[if-you-can-verify-you-converge|If You Can Verify, You Converge]]** — evidence: AutoBE (compiler-verified backend generation), HRM/TRM (recursive verification), the pipeline `post` chain, OpenArms hooks; a 5th instance (grep-every-site verification) was added 2026-04-15.
> - **Pattern [[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]]** — instances: the Claude Code ecosystem (AGENTS.md + CLAUDE.md + skills), BMAD-METHOD (project-context.md + personas + workflow skills), and this research wiki itself (post 2026-04-14 refactor).
> - **Lesson [[specs-as-code-source-inverts-hierarchy|Specs-as-Code-Source Inverts the Traditional Hierarchy]]** — evidence: spec-kit, OpenSpec, BMAD-METHOD, and this wiki's own methodology.

## Reference Card

> [!info] Source identity
>
> | Field | Value |
> |---|---|
> | **Raw files** | `raw/notes/2026-04-13-genericize-model-pages.md` (17 lines) + `raw/notes/2026-04-14-directive-evolved-knowledge-pages.md` (28 lines) — both read in full |
> | **Type** | Operator directive pair (verbatim, sacrosanct) |
> | **Arc** | 2026-04-13/14 quality-correction arc, after the master review / knowledge sweep |
> | **Directive 1 rule** | Generic framework first; project instance demoted to one example |
> | **Directive 2 thresholds** | lesson >=3 independent sources · pattern >=2 concrete instances · principle >=3 lessons |
> | **Outcome** | All 3 evolved pages exist under `wiki/lessons/01_drafts/` and `wiki/patterns/01_drafts/` (created 2026-04-14) |

## Key Insights

> [!tip] Distillation is threshold-gated, not vibes-gated
> The 2026-04-14 directive is the origin of this wiki's evolved-page maturity policy: a source synthesis becomes a lesson only on >=3 independent evidence items FROM DIFFERENT SOURCES, a pattern only on >=2 concrete (not hypothetical) instances, and a principle only on >=3 derived lessons. This is the same policy later encoded in `wiki/config/artifact-types.yaml` (`min_evidence_items: 3` for lessons, `min_instances: 2` for patterns, `min_derived_from: 3` for principles) — the directive is the operator-law origin those thresholds were distilled from.

> [!tip] "Genericize" is a page-shape rule, not a one-off cleanup
> The directive's verbatim rationale — flexibility, appropriateness, "show the proper options" — makes framework-vs-instance separation a standing property of model pages: the framework leads; named projects (AICP, the 5-project ecosystem, NotebookLM) appear as examples. Pages that violate it are de-shaped, not deleted. This parallels the [[para-methodology|PARA Methodology]] distinction between the method and any one person's implementation of it.

> [!warning] These directives must not be re-synthesized as new work
> Both directives were executed the same/next day: the three evolved pages exist with the exact paths, titles, and evidence lists the directive named. Any future sweep should treat this page as the provenance record linking the raw directive notes to their products — not queue the directive's pages for creation again.

## Relationships

- DERIVED FROM [[src-2026-04-13-directive-master-review-knowledge-sweep|Synthesis — Master Review and Knowledge Sweep (2026-04-13)]] and the [[src-2026-04-12-13-wiki-quality-sweep-and-reorg-directives|2026-04-12/13 quality-sweep cluster]] — same corrective arc.
- FEEDS INTO [[if-you-can-verify-you-converge|If You Can Verify, You Converge]], [[specs-as-code-source-inverts-hierarchy|Specs-as-Code-Source Inverts the Hierarchy]], and [[three-layer-agent-context-architecture|Three-Layer Agent Context Architecture]] — the directive is their commissioning document.
- RELATES TO [[knowledge-evolution-pipeline|Knowledge Evolution Pipeline]] — the maturity-threshold policy this directive codifies governs seed→evolved promotion; and to [[model-wiki-design|Model — Wiki Design]], where the genericize rule appears as the v2.0 "domain chains genericized" architecture note.