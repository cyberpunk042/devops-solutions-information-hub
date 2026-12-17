---
title: "User Directive — 2026-04-09 — Follow Your Own Methodology"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-12-12
updated: 2026-12-12
sources:
  - id: 2026-04-09-user-directive-follow-own-methodology
    type: note
    url: "file://raw/notes/2026-04-09-user-directive-follow-own-methodology.md"
    ingested: 2026-04-09
tags:
  - methodology
  - self-enforcement
  - process-compliance
---

# Synthesis: User Directive — 2026-04-09 — Follow Your Own Methodology

## Summary

On 2026-04-09, the operator issued a strongly-worded directive demanding that the AI begin following its own documented methodology. The directive criticizes the AI for skipping steps, rushing to implementation, and not adhering to the process it documents. The fix, according to the operator, is not more wiki pages — it's updating `CLAUDE.md` and agent rules so the AI itself follows the process it documents. "Practice what you preach. The methodology must be enforced on THIS agent first."

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | User Directive — 2026-04-09 — Follow Your Own Methodology |
> | **Date** | 2026-04-09 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-09-user-directive-follow-own-methodology.md` |
> | **Ingested** | 2026-12-12 |

## Context

This directive appears in a sequence of 2026-04-09 user directives focused on methodology standards. It follows earlier directives about domain-as-methodology-selector and flexible methodology framework, and precedes directives about methodology standards research and openarms methodology YAML.

The directive is a meta-correction: it demands that the AI stop treating methodology as something only for documentation and start enforcing it on itself. This aligns with the broader theme of "layer-1 lint is the law" — the rules must be self-enforcing.

## Key Insights

- **Self-enforcement priority**: The directive explicitly states that methodology must be enforced on THIS agent first — not just documented for others
- **Practice vs. preach**: The operator distinguishes between documenting a process and actually following it; fixing the AI's behavior is more important than adding wiki pages
- **Tooling over documentation**: The fix is updating `CLAUDE.md` and agent rules (tooling), not creating more syntheses (documentation)

## Implementation Guidance

For agent developers and operators:

1. **Rule enforcement**: Ensure agent rules (`CLAUDE.md`, skill prompts, etc.) explicitly require following documented methodology steps
2. **Tool integration**: Build checks into the toolchain that verify methodology compliance before allowing actions
3. **Audit trail**: Log when methodology steps are skipped so the issue can be surfaced to human review

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[2026-04-09-user-directive-domain-as-methodology-selector]] | Establishes methodology as domain-driven |
| [[2026-04-09-user-directive-flexible-methodology-framework]] | Defines the methodology framework to be enforced |
| [[2026-04-09-user-directive-openarms-methodology-yaml]] | The YAML structure for methodology standards |
| [[2026-04-12-documentation-standards-directive]] | Documentation must match actual behavior |

## See Also

- [[ingestion-queue]] — Priority-based ordering of ingestion candidates
- [[continuous-evolution-loop]] — The principle of steady, incremental progress
- [[2026-04-09-user-directive-domain-as-methodology-selector]] — Methodology as domain-driven

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
