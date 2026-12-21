---
title: "Synthesis — OpenArms Corrections (2026-04-16): Health Lint Must Respect Page Type, and the Hook Count Is 4 Not 5"
aliases:
  - "Synthesis — openarms-correction-health-lint-page-type"
  - "Synthesis — openarms-correction-hook-count"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: 2026-04-16-openarms-correction-health-lint-page-type
    type: note
    file: raw/notes/2026-04-16-openarms-correction-health-lint-page-type.md
    title: "Correction — Health lint should respect page type; task pages are intentionally thin"
    description: "Contributed correction from the OpenArms project: lint_wiki's thin_pages check applied min_summary_words=30 / min_deep_analysis_words=100 uniformly across all page types, producing 93 false 'thin page' flags — most were task files (20-50 lines by Task Page Standards). Also: 240 'orphan' flags include run reports, log entries, and task files — temporal artifacts that legitimately stand alone. Recommends per-type thresholds or skipping thin checks for task/note types, and distinguishing knowledge pages (should be linked) from operational pages (may stand alone)."
    ingested: 2026-04-16
  - id: 2026-04-16-openarms-correction-hook-count
    type: note
    file: raw/notes/2026-04-16-openarms-correction-hook-count.md
    title: "Correction — OpenArms hook count is 4 not 5 (enforcement-hook-patterns.md reference card)"
    description: "Contributed accuracy correction from the project that implements the pattern: the Enforcement Hook Patterns reference card lists 4 hook patterns, and OpenArms has 4 hook FILES (pre-bash, pre-write, post-write, post-compact) implementing 5 PATTERNS — Pattern 5 (Race Prevention Guard) is a refinement of Pattern 2 (Write Guard), both living in the same 106-line pre-write.sh, not a separate hook. The card should note Pattern 5 is typically an extension of Pattern 2."
    ingested: 2026-04-16
tags:
  - openarms
  - contributed-correction
  - lint
  - health-check
  - page-type
  - thin-pages
  - orphan-pages
  - enforcement-hooks
  - write-guard
  - race-prevention
  - schema-follows-usage
relationships:
  - verb: RELATES TO
    targets:
      - "[[enforcement-hook-patterns|Enforcement Hook Patterns]]"
      - "[[src-2026-04-13-directive-master-review-knowledge-sweep|Synthesis — Master Review and Knowledge Sweep Directive (2026-04-13)]]"
---

# Synthesis — OpenArms Corrections (2026-04-16): Lint Page-Type Awareness and the 4-vs-5 Hook Count

## Summary

Two accuracy corrections contributed from the OpenArms sister project on 2026-04-16 — each from "the project that implements the pattern" — targeting wiki infrastructure and pattern documentation respectively. The first corrects the wiki's own health lint: `lint_wiki`'s thin-pages check applied its word thresholds (min_summary_words=30, min_deep_analysis_words=100) uniformly across every page type, producing 93 false thin-page flags when most were task files that are intentionally 20-50 lines; its orphan-pages check likewise flagged 240 "orphans" that were run reports, log entries, and task files — temporal artifacts that legitimately stand alone without incoming relationships. The second corrects the Enforcement Hook Patterns reference card's instance count: OpenArms has **4 hook files implementing 5 patterns**, because Pattern 5 (Race Prevention Guard) is not a separate hook but a refinement of Pattern 2 (Write Guard) — both live in the same 106-line `pre-write.sh`. Both corrections argue the same structural point: a single uniform standard misclassifies things whose nature differs by type.

> [!info] Source reference card
>
> | Attribute | Value |
> |-----------|-------|
> | Contributor | `openarms-operator-claude` (sister-project contribution, pending-review) |
> | Date | 2026-04-16, two separate correction notes |
> | Correction 1 source | `/home/jfortin/openarms` — health-check integration |
> | Correction 2 source | `openarms/scripts/methodology/hooks/pre-write.sh` (the 106-line hook file) |
> | Disposition | Correction 1 is **implemented**: `tools/lint.py` now exempts `thin_exempt_types = {"task", "note", "module"}` from thin-page checks, with the comment citing this exact OpenArms correction |
> | Disposition | Correction 2 is a documentation refinement to the [[enforcement-hook-patterns|Enforcement Hook Patterns]] card — file-count vs pattern-count distinction |

## Correction 1 — Health lint should respect page type

The lint's thin_pages check was written for knowledge pages but ran over the whole vault. Task pages are deliberately brief (20-50 lines per Task Page Standards), so 93 of the flagged "thin pages" were mostly task files with short-but-correct summaries. The orphan_pages check had the same category error: 240 flagged orphans included run reports, log entries, and task files.

The correction proposes two fixes, either sufficient:

1. **Per-type thresholds** — or simply skip thin-page checks for task/note types.
2. **Knowledge vs operational distinction** — knowledge pages are expected to be linked into the graph; operational/temporal pages (run reports, logs, task files) may stand alone and should not be counted as orphans.

> [!success] Verified downstream effect
> This correction landed in the tooling. `tools/lint.py` contains `thin_exempt_types = {"task", "note", "module"}` with the inline comment "OpenArms correction 2026-04-16: task pages are 20-50 lines by design" — a direct schema-follows-usage adoption of the contributed fix.

## Correction 2 — The hook count is 4, not 5

The Enforcement Hook Patterns page describes 5 patterns (Scope Guard, Write Guard, Artifact Tracker, Context Rebuilder, and Pattern 5: Race Prevention Guard) and instances from OpenArms. The card's instances section correctly describes 4 OpenArms hooks, which initially reads as an inconsistency with the 5 patterns. The correction resolves it: **Pattern 5 is typically implemented as an extension of Pattern 2, not as a separate hook.** OpenArms' `pre-write.sh` (106 lines) contains BOTH the stage-scope blocking (Write Guard) AND the race-prevention blocking in the same file. The accurate statement is:

- **4 hook FILES**: pre-bash, pre-write, post-write, post-compact
- **5 PATTERNS**: with Pattern 5 (Race Prevention) riding inside the Write Guard file

The recommended card change is to note that Pattern 5 is usually an extension of Pattern 2, so consumers do not conclude their 4-hook setup is missing an implementation.

## Key Insights

1. **Uniform thresholds are a category error across page types.** A lint that cannot distinguish a knowledge page from a task file generates noise that trains operators to ignore the lint — which defeats its purpose. Type-aware gates (this vault's `required_sections` per type, `thin_exempt_types` in lint) are the structural fix.
2. **Temporal artifacts are not graph citizens.** Run reports, log entries, and task files exist to be consumed once and archived; demanding incoming relationships from them miscounts "orphans." Knowledge pages, by contrast, earn their place by being linked.
3. **Files vs patterns is the enforcement-hooks unit-of-analysis correction.** Counting hooks by file (4) or by pattern (5) are both correct if the mapping is stated. Undocumented, the mismatch looks like missing implementation.
4. **Contributed corrections are a first-class pipeline input.** Both notes arrived via the sister-project contribution mechanism (`contribution_source`, `contribution_status: pending-review` frontmatter), and one demonstrably changed tooling behavior — the contribution channel works when the correction names the exact mechanism to change.

## Relationships

- RELATES TO: [[enforcement-hook-patterns|Enforcement Hook Patterns]] — the page Correction 2 refines: its OpenArms instances section should state that 4 hook files implement 5 patterns, with Pattern 5 (Race Prevention Guard) as an extension of Pattern 2 (Write Guard)
- RELATES TO: [[src-2026-04-13-directive-master-review-knowledge-sweep|Synthesis — Master Review and Knowledge Sweep Directive (2026-04-13)]] — the vault-quality sweep arc these corrections feed; lint page-type awareness is the same "structure must match the nature of the artifact" principle applied to tooling

## Backlinks

[[enforcement-hook-patterns|Enforcement Hook Patterns]]
[[Synthesis — Master Review and Knowledge Sweep Directive (2026-04-13)]]
