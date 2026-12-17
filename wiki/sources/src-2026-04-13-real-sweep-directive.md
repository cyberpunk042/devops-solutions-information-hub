---
title: "Operator Directive — Real Sweep: No Hallucination"
type: source-synthesis
domain: log
status: synthesized
confidence: authoritative
created: 2026-04-13
updated: 2026-12-13
sources:
  - id: src-2026-04-13-real-sweep-directive
    type: note
    url: "raw/notes/2026-04-13-real-sweep-directive.md"
    title: "Operator Directive: Real Sweep — No Hallucination"
    ingested: 2026-04-13
tags:
  - operator-directive
  - verbatim
  - quality-assurance
  - epistemic-hygiene
---

# Synthesis: Operator Directive — Real Sweep: No Hallucination

## Summary

The "Real Sweep" directive demands that newly added wiki structure be followed by a content-level verification pass. The first iteration added structural elements (nav weave, SDLC callouts, de-bias sections, Self-Checks), but those additions require fact-checking. This sweep must identify and flag any content presented as fact that is actually inference, unsupported alternatives, incorrect SDLC chain guidance, or fabricated frameworks — distinguishing what is derived from operator directives or real sources versus what the AI hallucinated.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source    | 2026-04-13-real-sweep-directive |
> | Type      | note |
> | Ingested  | 2026-04-13 |
> | Key claim | Content verification must follow structural additions; flag inferences as such |

## Verbatim Directive

> "okay now lets do a real sweep, a real review.. no random or hallucinated decision or unvalidated reasoning or choices and content."

## What This Means

1. **Structure ≠ Content validation.** Adding nav trees, SDLC stages, or de-bias sections is scaffolding. The actual claims within those structures must be independently verified.

2. **Four verification categories:**
   - **Read and verify** what was written against actual sources
   - **Flag as inference** anything stated as fact that is actually derived from the AI's reasoning
   - **Flag unsupported alternatives** — tools or options listed without verification they exist or are correct
   - **Flag incorrect SDLC chain guidance** — stage mappings, readiness ranges, gate commands that are wrong
   - **Flag frameworks** — anything presented as a "framework" that was invented vs. derived

3. **No volume without quality.** This sweep is about accuracy, not adding more content. A smaller, verified set beats a larger, unverified pile.

## Key Insights

1. **Verification is a two-pass process.** First pass adds structure (nav, stages, sections); second pass (the real sweep) verifies content claims against sources and flags inferences/unsupported alternatives.

2. **The sweep must be structured.** The directive outlines five explicit verification tasks: read and verify, separate inference from fact, audit alternatives/tools, audit SDLC guidance, audit framework claims.

3. **Quality > quantity.** A smaller, verified set beats a larger, unverified pile — the sweep is about accuracy, not expanding the content volume.

4. **Inference must be labeled.** Anything that is the AI's reasoning rather than source-verified fact must be explicitly marked as such to avoid confusion.

## What Needs to Happen

1. **Read every addition** and cross-check claims against their cited sources or original operator directives.
2. **Separate inference from fact.** If the AI reasoned something without source evidence, mark it explicitly as inference.
3. **Audit alternatives/tools.** Every alternative listed must be real and correctly described.
4. **Audit SDLC guidance.** Phase transitions, gate commands, readiness ranges must match the actual SDLC chain configs.
5. **Audit framework claims.** Any named "framework" must trace back to an external source or operator directive.

## Why This Was Logged

Per `feedback_verbatim_always.md`: operator directives are logged verbatim in `raw/notes/` BEFORE acting. This directive was issued mid-iteration when the operator noticed that structural additions had not been followed by content verification — a quality gap.

## Relationships

- [[src-2026-04-13-l2-sweep-directive|Synthesis: Operator Directive — L2 Sweep]] — a follow-up sweep focused on a specific layer of the wiki
- [[src-2026-04-13-master-review-directive|Synthesis: Operator Directive — Master Review]] — a broader review directive that includes the real sweep
- [[src-2026-04-15-directive-no-caps-no-compact-read-full|Synthesis: Operator Directive — No Caps, No Compact, Read Full]] — reading discipline that supports the sweep
- [[src-2026-04-13-aliases-plus-filename-links|Synthesis: Alias + Filename Links]] — structural changes that need content verification

## Backlinks

[[src-2026-04-15-directive-timeline-computed-gateway|Synthesis: Operator Directive — Computed Timeline as a Gateway Command]] references this sweep as background context for the timeline's scope verification task.
