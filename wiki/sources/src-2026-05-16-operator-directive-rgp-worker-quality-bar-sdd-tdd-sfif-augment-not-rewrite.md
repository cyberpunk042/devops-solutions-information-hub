---
title: "2026-05-16 — Operator directive: RGP worker quality bar (SDD+TDD, SFIF, augment-not-rewrite)"
aliases:
  - "RGP worker quality requirements directive"
type: source-synthesis
domain: methodology
status: synthesized
layer: 1
confidence: authoritative
maturity: seed
created: 2026-05-16
updated: 2026-05-16
sources:
  - id: operator-directive-2026-05-16-rgp-worker-quality-bar
    type: directive
    file: raw/notes/2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite.md
    description: "Operator directive specifying RGP AI assistant quality requirements: respect second-brain knowledge, combine SDD+TDD, follow SFIF stages, augment-not-rewrite pattern, super-strong before launch."
    ingested: 2026-05-16
tags:
  [operator-directive, root-ghostproxy, ai-assistant-profile, sdd, tdd, sfif, augment-not-rewrite, super-strong-before-launch, high-standards-artifacts, second-brain-respect]
related:
  - [[wiki/spine/models/quality/model-sfif-architecture.md]]
  - [[wiki/spine/models/foundation/model-methodology.md]]
  - [[wiki/spine/models/foundation/model-llm-wiki.md]]
  - [[wiki/log/2026-05-04-session-log-spec-driven-convergence-arc-fowler-spdd-jsmastery-six-file-context-7-instance-lesson.md]]
---

# Synthesis — RGP worker quality bar: SDD+TDD, SFIF, augment-not-rewrite

## Summary

The RGP (root-ghostproxy) AI assistant must meet strict quality requirements: respect second-brain knowledge, combine Spec Driven Development with Test Driven Development, follow SFIF stages strictly, use augment-not-rewrite pattern, and be super-strong before launch. The directive corrects a pattern of wholesale rewriting versus targeted surgical edits.

## The Seven Parsed Constraints

1. **Respect second-brain knowledge** — super-models, models, standards, Wiki LLM. Profile must REFERENCE + INVOKE the methodology engine + schema + artifact-types + per-type standards + per-model standards.

2. **SDD + TDD combined** — Spec Driven Development AND Test Driven Development. Per-task discipline: spec exists (or author if missing) → test authored before code → code makes test pass → verification gate runs.

3. **Super strong before launch** — quality > velocity. Profile must NOT be installed until proven solid. Pre-launch readiness gates required.

4. **Take time, read more, process knowledge** — operator granting time budget. Methodical synthesis preferred over rushed shipping.

5. **Augment, don't rewrite** — incremental improvements / upgrades / evolutions. Surgical Edit calls preserving structure; not Write-from-scratch wholesale replacement.

6. **High-standards artifacts** — every output must meet per-type page standards + per-model standards + methodology quality gates.

7. **Order + SFIF** — Scaffold → Foundation → Infrastructure → Features. Stage discipline (ALLOWED/FORBIDDEN per stage). No skipping stages.

## My Error Pattern (must correct)

I jumped from "understand the framing" to "rewrite 480 lines of YAML" in one move. The right pattern per operator's directive is:

1. Read the second-brain's relevant knowledge (super-model, methodology, SFIF, Wiki LLM, SDD lesson, TDD pattern, standards)
2. Identify what's MISSING from the current v4 YAML versus what's required
3. Make TARGETED SURGICAL EDITS via Edit tool (not Write tool)
4. Each edit is one augmentation, addressing one missing constraint, citing the second-brain source

**Going forward: augment v4 incrementally; never `Write` over the whole file again unless explicitly asked.**

## Reading Queue (per directive)

| File | Why |
|------|-----|
| `wiki/spine/models/quality/model-sfif-architecture.md` | SFIF stages + recursive application |
| `wiki/spine/models/foundation/model-methodology.md` | 9 models × 5 stages, stage discipline, ALLOWED/FORBIDDEN, gates |
| `wiki/spine/models/foundation/model-llm-wiki.md` | Wiki structure, operations, quality gates the profile must respect |
| `wiki/spine/standards/model-standards/model-methodology-standards.md` | What good methodology execution looks like |
| `wiki/spine/standards/model-standards/model-llm-wiki-standards.md` | What good Wiki LLM execution looks like |
| `wiki/log/2026-05-04-session-log-spec-driven-convergence-arc-fowler-spdd-jsmastery-six-file-context-7-instance-lesson.md` | SDD as defined/converged (Fowler SPDD + jsmastery + 6-file context + 7-instance lesson) |
| `wiki/spine/standards/per-type/` | Page-type quality gates for outputs |

## Key Insights

- **Augment-not-rewrite is mandatory** — the v4 YAML authored 2026-05-16 ~15:50 ET was a rewrite, which operator corrected. Future edits must be incremental surgical edits via Edit tool.

- **SDD + TDD combined is non-negotiable** — Spec Driven Development AND Test Driven Development must both be present.

- **Super strong before launch** — quality > velocity. Pre-launch readiness gates are required.

- **SFIF stage discipline** — Scaffold → Foundation → Infrastructure → Features. No skipping stages.

- **Methodical synthesis over rushed shipping** — operator granted time budget for reading and processing knowledge.

## Status (as of 2026-05-16)

- Directive logged
- Reading queue being processed
- Next augmentation will be incremental Edit-tool surgery on v4 YAML

## Relationships

- PRODUCED_BY: 2026-05-16-operator-directive-rgp-worker-quality-bar-sdd-tdd-sfif-augment-not-rewrite.md
- RELATES_TO: [[wiki/spine/models/foundation/model-methodology.md]]
- RELATES_TO: [[wiki/spine/standards/model-standards/model-methodology-standards.md]]
- RELATES_TO: [[wiki/spine/models/foundation/model-llm-wiki.md]]
- RELATES_TO: [[wiki/log/2026-05-04-session-log-spec-driven-convergence-arc-fowler-spdd-jsmastery-six-file-context-7-instance-lesson.md]]
