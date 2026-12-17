---
title: "Operator Directive — OpenArms Was Dumb Development; Sister Lessons Must Be Verified Independently"
type: source-synthesis
domain: epistemic-hygiene
status: synthesized
confidence: high
maturity: seed
created: 2026-12-14
updated: 2026-12-14
sources:
  - id: 2026-04-15-directive-openarms-was-dumb-verify-independently
    type: note
    url: "file://raw/notes/2026-04-15-directive-openarms-was-dumb-verify-independently.md"
    ingested: 2026-04-15
tags:
  - operator-directive
  - epistemic-hygiene
  - sister-projects
  - verification
  - openarms
---

# Synthesis: Operator Directive — OpenArms Was Dumb Development; Sister Lessons Must Be Verified Independently

## Summary

On 2026-04-15, during implementation of the consumption-diff tracker on the sister-project tool, the operator clarified the epistemic status of sister-project content. The directive establishes a foundational rule: **referencing a sister lesson does not make it true** — the wiki's evidence standards apply independently to any claim, regardless of who sourced it.

The directive specifically flags OpenArms as "dumb development" — a project that may have deduced things without diagnostic, without proof, and without full visibility into its own agent's input. Its lessons may themselves be assumption-derived, not evidence-verified.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | OpenArms Was Dumb Development; Sister Lessons Must Be Verified Independently |
> | **Date** | 2026-04-15 |
> | **Type** | Operator directive note |
> | **File** | `raw/notes/2026-04-15-directive-openarms-was-dumb-verify-independently.md` |
> | **Ingested** | 2026-12-14 |

## Context

This directive arises during the development of the consumption-diff tracker, a tool to detect what sister-project paths are REFERENCED in the wiki. The operator emphasizes that tracking references ("touched") is distinct from validation. Referenced sister files are in the research loop — but that doesn't mean their claims are validated; only that they're in view.

The directive reflects broader concerns about epistemic hygiene in a multi-project ecosystem where content is shared across sister projects. It prevents the "double-lowering" failure mode of taking sister claims at face value AND mirroring them into the wiki's tree — which would synthesize on a foundation that hasn't been inspected.

## Key Insights

### 1. Consumption ≠ Validation

Referencing a sister lesson does not make it true. The wiki's evidence standards apply independently to any claim, regardless of the source's provenance.

### 2. Verification Before Synthesizing

If the wiki absorbs a sister insight, it must verify it against other evidence (external research, internal observations, cross-source convergence) before treating it as canon.

### 3. Sister Lessons Are Weak Signals

Sister lessons point at things worth investigating. They are not themselves investigations and should not be elevated to ground truth without independent validation.

### 4. Double-Lowering Is the Failure Mode

Taking sister claims at face value AND mirroring them into the wiki's tree is worse than either problem alone. The wiki would be synthesizing on a foundation it hasn't inspected.

### 5. Tool Semantics Must Reflect Epistemic Status

The consumption-diff tracker's semantics must distinguish between "touched" (referenced) and "validated" (verified). The tool should NEVER claim "consumed = validated."

## Tool Design Implications

The directive directly shapes the consumption-diff tracker design:

| Mode | Behavior | Epistemic Status |
|------|----------|------------------|
| `--new` (default) | "What sister material have we not even looked at yet?" | Genuine delta for exploration |
| `--all` | "Show everything, consumed or not" | All references, regardless of validation |
| **Never add** | A mode claiming "consumed = validated" | Would embed the failure mode |

## Standing Rules Going Forward

1. **Assume sister claims are unverified** until the wiki independently validates them. OpenArms specifically is flagged as "dumb development" — its output is signal, not truth.

2. **Verification requires multi-source convergence.** One sister saying something is not evidence. Convergence across 2+ independent sources (sisters, external research, internal observations) is the minimum bar for incorporating into validated content.

3. **Diagnose before distilling.** When synthesizing from sister material, trace each claim to its supporting evidence. If a claim has no diagnostic basis in the sister, it doesn't get promoted.

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[never-synthesize-from-descriptions-alone]] | Layer-0 vs layer-1 distinction: raw signals vs validated distillations |
| [[feedback_depth_verification]] | Multi-pass ingestion requiring depth verification |
| [[higher-ground]] | The principle of not lowering oneself to sister projects' standards |
| [[ingestion-queue]] | Priority-based ordering of candidates for verification |
| [[ecosystem-connections]] | How external references are linked and cross-referenced |

## See Also

- [[ingestion-queue]] — Priority-based ordering of ingestion candidates
- [[ecosystem-connections]] — How external references are linked and cross-referenced
- [[never-synthesize-from-descriptions-alone]] — Layer-0 vs layer-1: raw signals vs validated distillations

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

<!-- Timeline synthesis pending -->
