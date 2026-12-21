---
title: "Synthesis — Operator Directive (2026-04-09): Domain as Methodology Selector — Domain Is a Selection Condition, Not a Label"
aliases:
  - "Synthesis — Operator Directive (2026-04-09): Domain as Methodology Selector"
  - "Domain as Methodology Selector Directive (2026-04-09)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: directive-2026-04-09-domain-as-methodology-selector
    type: directive
    file: raw/notes/2026-04-09-user-directive-domain-as-methodology-selector.md
    title: "User directive — 2026-04-09 — Domain as Methodology Selector ('domain is one of the thing we use for flexibility and different methodology and chain patterns')"
    description: "Verbatim operator directive plus logged interpretation: the wiki's `domain` field is not categorization — it is a selection condition for methodology model choice. Different domains carry different methodology chains, stage sequences, and artifact requirements. Domain is one selection dimension alongside task_type, scale, and project phase, connecting the directive to the Methodology Framework's 'model selection per condition' concept."
    ingested: 2026-04-09
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - domain
  - methodology
  - meta-methodology
  - selection-conditions
  - methodology-framework
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - "[[methodology-framework|Methodology Framework]]"
      - "[[src-2026-04-13-domain-chains-bias-directive|Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]]"
  - verb: BUILDS ON
    targets:
      - "[[src-2026-04-09-methodology-framework-and-standards-research-directives|Synthesis — Flexible Methodology Framework Mandate and Research-First Method (2026-04-09)]]"
  - verb: RELATES TO
    targets:
      - "[[methodology-is-a-framework-not-a-fixed-pipeline|Lesson — Methodology Is a Framework, Not a Fixed Pipeline]]"
---

# Synthesis — Operator Directive (2026-04-09): Domain as Methodology Selector

## Summary

A short sacrosanct verbatim operator directive from 2026-04-09 — the third fragment of that day's flexibility thinking — that promotes the vault's `domain` field from a filing label to a **selection condition**: "i guess domain is one of the thing we use for flexibility and different methodology and chain patterns." The logged interpretation is precise: the `domain` field "isn't just for categorization — it's a condition for methodology model selection. Different domains can have different methodology chains, stage sequences, and artifact requirements." This connects the raw directive directly to the Methodology Framework's model-selection-per-condition concept: domain is ONE selection dimension alongside task_type, scale, and project phase. The directive is the seed of the domain dimension the [[methodology-framework|Methodology Framework]] later formalizes (five selection dimensions: task type, project phase, domain, scale, current state — where "the domain dimension selects which family of models is available"), and the four days later [[src-2026-04-13-domain-chains-bias-directive|domain-chains bias directive]] completes the arc by reorganizing the chains themselves around WORK domains rather than languages.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/notes/2026-04-09-user-directive-domain-as-methodology-selector.md` (9 lines, read in full) |
> | Type | Operator directive (verbatim, sacrosanct) + logged interpretation |
> | Date | 2026-04-09 |
> | Key claim | Domain is a methodology-selection condition — different domains carry different chains, stages, and artifact requirements |

## Verbatim Operator Directive (Sacrosanct)

> "continue. i guess domain is one of the thing we use for flexibility and different methodology and chain patterns."

## The Logged Interpretation (from the raw note)

The raw note's interpretation, captured the same day, states the design consequence: this "connects to the Methodology Framework's 'model selection per condition' concept. Domain is one of the selection dimensions alongside task_type, scale, and project phase." Two things follow from the operator's own words:

1. **"One of the thing[s]" — selection conditions are plural.** The directive explicitly does NOT make domain the sole selector; it is one input among several. The framework page later operationalizes exactly this: selection "can be multi-dimensional" (a research spike in the foundation phase of a knowledge-systems project evaluates task_type AND phase AND domain AND scale AND state simultaneously).
2. **"Different methodology and chain patterns" — domain selects the CHAIN, not just a folder.** The directive anticipates the domain-chain pages (TypeScript-Node, Python/Wiki, Infrastructure-IaC, Knowledge-Evolution families) in which each work domain gets its own stage sequence and artifact contract.

## Key Insights

1. **This is a metadata-design directive, not a content directive.** One sentence redefines what a frontmatter field MEANS: `domain` becomes load-bearing configuration (a selector input) rather than taxonomy. The interpretation's framing — "a condition for methodology model selection" — is the general pattern: in this vault, metadata fields are selection surfaces for the methodology engine, not labels for browsing.

> [!tip] The Durable Rule
> When a vault field is used to SELECT behavior (which chain, which stages, which artifacts), changing its semantics is a framework change, not a taxonomy edit — it must propagate to the selection engine, the chain pages, and the artifact standards, not just to the pages being filed.

2. **The three-day arc to the framework's domain dimension is traceable verbatim.** 2026-04-09 (this note): domain is a selection condition. 2026-04-13 ([[src-2026-04-13-domain-chains-bias-directive|domain-chains bias directive]]): organize chains by WORK domain, never by language, because language-keyed chains bake in bias and conflate project with domain. 2026-04-09/10 (framework page): domain ships as selection dimension #3 of 5, with the family-selection semantics ("the domain dimension selects which family of models is available"). The [[src-2026-04-09-methodology-framework-and-standards-research-directives|methodology-framework synthesis]] already names this note as "the third fragment of the same 2026-04-09 flexibility thinking" — this page gives the fragment its own faithful synthesis so the verbatim origin stops being reachable only by grep.

3. **"Domain as selector" and "domain as organization principle" are two distinct roles the directive pair splits.** The 2026-04-13 directive (per its synthesis) established domain as an *organization* principle for artifacts; this note established domain as a *selection* condition. The framework synthesis preserves that split explicitly ("selection conditions plural, not one") — reading either directive alone loses half of the design.

> [!warning] Scope honesty
> This raw note is 9 lines: one verbatim sentence plus one interpretation paragraph. The synthesis adds value only through faithful positioning in the directive arc (the framework's five-dimension selection, the domain-chains correction) — it deliberately does not inflate the directive into claims the operator never made. The framework page's domain semantics (code vs knowledge vs infrastructure model families) post-date this note and belong to the framework's own sources.

## Relationships

- [[methodology-framework|Methodology Framework]] [[FEEDS INTO]]: domain is selection dimension #3 of 5 on the framework page ("Different domains have different natural models... The domain dimension selects which family of models is available") — the shipped formalization of this directive.
- [[src-2026-04-13-domain-chains-bias-directive|Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]] [[FEEDS INTO]]: the sibling directive that turned domain-from-selector into domain-as-chain-organization, corrected for language bias.
- [[src-2026-04-09-methodology-framework-and-standards-research-directives|Synthesis — Flexible Methodology Framework Mandate + Research-First Method (2026-04-09)]] [[BUILDS ON]]: the same-day founding pair; that page cites this note as the third flexibility fragment.
- [[methodology-is-a-framework-not-a-fixed-pipeline|Lesson — Methodology Is a Framework, Not a Fixed Pipeline]] [[RELATES TO]]: multiple selection conditions (domain among them) are the mechanism by which the framework stays "not a fixed pipeline."

*Synthesized 2026-12-21 from `raw/notes/2026-04-09-user-directive-domain-as-methodology-selector.md` (9 lines), read in full. Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*

## Backlinks

[[methodology-framework|Methodology Framework]]
[[src-2026-04-13-domain-chains-bias-directive|Synthesis — Domain Chains Are Biased and Conflated (2026-04-13)]]
[[src-2026-04-09-methodology-framework-and-standards-research-directives|Synthesis — Flexible Methodology Framework Mandate and Research-First Method (2026-04-09)]]