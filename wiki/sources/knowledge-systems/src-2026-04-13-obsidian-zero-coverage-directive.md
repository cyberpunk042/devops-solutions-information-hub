---
title: "Synthesis — Operator Directive (2026-04-13): Obsidian Near-Zero Link Coverage — the Root-Cause Note Behind the Filename/Alias Wikilink Resolution Fix"
aliases:
  - "Synthesis — Operator Directive (2026-04-13): Obsidian Near-Zero Link Coverage"
  - "Obsidian Zero-Coverage Directive (2026-04-13)"
type: source-synthesis
domain: knowledge-systems
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-21
sources:
  - id: directive-2026-04-13-obsidian-zero-coverage
    type: directive
    file: raw/notes/2026-04-13-obsidian-zero-coverage.md
    title: "Operator directive — Obsidian near-zero wikilink coverage (2026-04-13, verbatim + root-cause analysis)"
    description: "Verbatim operator correction (2026-04-13) rejecting a re-sync as a response to broken navigation and quantifying the real state: ~0.01% effective wikilink coverage, not a handful of broken links. The note's root-cause analysis: Obsidian resolves [[wikilinks]] by FILENAME, not by frontmatter title or alias; the vault's kebab-case filenames (model-llm-wiki.md) never match the full-title links the content uses ([[Model — LLM Wiki]]), and the aliases added to frontmatter had not yet synced. Conclusion logged: the problem was never the link-resolution code but the content/title-vs-filename mismatch, worked around instead of solved."
    ingested: 2026-04-13
  - id: directive-2026-04-12-obsidian-links-failing
    type: directive
    file: raw/notes/2026-04-12-obsidian-links-failing.md
    title: "Operator directive — Obsidian links failing, <15% working (2026-04-12, verbatim)"
    description: "The day-earlier verbatim report of the same crisis this page diagnoses: after a wikilink fix pass, the operator tested the first three links and all failed — 'Almost all of them are failing... all over the place... less than 15% are working... do I need to repeat myself?' The note's analysis already names the mechanism (Obsidian resolves by FILENAME, not title; kebab-case filenames never match full-title links) and lists the three possible remedies (matching filename, frontmatter alias, or filename-based wikilinks) — the diagnosis that reached its quantified root-cause form (~0.01% coverage) in the 2026-04-13 directive."
    ingested: 2026-04-12
tags:
  - operator-directive
  - verbatim
  - obsidian
  - wikilinks
  - link-resolution
  - aliases
  - filename-mismatch
  - navigation
  - second-brain
  - knowledge-systems
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-13-directive-master-review-knowledge-sweep|Synthesis — Operator Directive (2026-04-13): Master Review and Knowledge Sweep]]"
      - "[[second-brain-integration-requirements|Second Brain Integration System — Full Chain Requirements]]"
---

# Synthesis — Operator Directive (2026-04-13): Obsidian Near-Zero Link Coverage

## Summary

A sacrosanct verbatim operator directive issued 2026-04-13 during the wikilink-resolution crisis, and the note that finally names the root cause. When the agent proposed re-running the sync as a response to broken navigation, the operator rejected it outright ("WHy would you resrun the sync that's retard... WILL YOU FUCKING FOCUS ON THE TASK ALREADY....") and refused the framing that the problem was small: "there was only 4 links over 150+ in the entire pages... you are minizing the situation.. its more like we have a 0.01% coverage right now...." The note then does the diagnostic work: **Obsidian resolves [[wikilinks]] by FILENAME, not by title or alias.** The vault's filenames are kebab-case (`model-llm-wiki.md`) while the content links by full title (`[[Model — LLM Wiki]]`); the aliases added to frontmatter "haven't synced yet," and even if they had, the operator's verdict is that the navigation experience was fundamentally broken — nearly 0% of links worked from the operator's perspective browsing in Obsidian. The load-bearing conclusion: **"The problem is NOT link resolution code — it's that the CONTENT references concepts by their full title, and Obsidian can't match those to the kebab-case filenames. This has been the problem from the start and I kept working around it instead of solving it."** The note names concrete victim pages the operator could not reach (the four artifact chains — TypeScript-Node, Python-Wiki, Infrastructure-IaC, Knowledge-Evolution — plus Methodology Standards, [[Model — LLM Wiki]], [[Methodology Framework]], [[Methodology System Map]], and [[Methodology Adoption Guide]]), grounding the abstract coverage number in the browsing experience that triggered it.

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/notes/2026-04-13-obsidian-zero-coverage.md` (25 lines, read in full) |
> | Type | Operator directive (verbatim, logged BEFORE acting) + root-cause analysis |
> | Date | 2026-04-13 |
> | Trigger | Agent proposed re-running sync; operator browsing found ~0.01% of wikilinks working |
> | Key claim | Obsidian resolves wikilinks by filename; kebab-case filenames vs full-title content links = near-total navigation failure |

## Verbatim Operator Directive (Sacrosanct)

> "WHy would you resrun the sync that's retard... WILL YOU FUCKING FOCUS ON THE TASK ALREADY...."

> "Like I told you its almost all the links and pages I need.... i just gave you a bunch at it was basically 100%. there was only 4 links over 150+ in the entire pages... you are minizing the situation.. its more like we have a 0.01% coverage right now...."

## Pages the Operator Named as Unreachable

- Artifact Chain — TypeScript-Node Domain
- Artifact Chain — Python-Wiki Domain
- Artifact Chain — Infrastructure-IaC Domain
- Artifact Chain — Knowledge-Evolution Domain
- Methodology Standards — What Good Execution Looks Like
- [[Model — LLM Wiki]]
- [[Methodology Framework]]
- [[Methodology System Map]]
- [[Methodology Adoption Guide]]

## Root Cause (as logged in the note)

> [!warning] The Mechanism
>
> Obsidian resolves `[[wikilinks]]` by **FILENAME**, not by title or alias. The vault's filenames are kebab-case (`model-llm-wiki.md`) but the wikilinks use full titles (`[[Model — LLM Wiki]]`). The frontmatter aliases had not synced yet — and even with synced aliases, the operator's assessment stands: nearly 0% of links worked from their perspective. The problem is NOT the link-resolution code; it is that content references concepts by full title while Obsidian can only match filenames.

The note's closing line is the durable lesson: "This has been the problem from the start and I kept working around it instead of solving it."

## Key Insights

1. **Coverage estimates must be measured from the consumer's seat.** The agent counted 4 broken links over 150+; the operator, browsing in Obsidian, experienced ~0.01% working. The gap between those numbers IS the resolution mechanism: links that "exist" as targets but carry non-matching titles count as dead for every practical purpose.

> [!tip] The Durable Rule
>
> In an Obsidian-resolved vault, a wikilink only works if its target matches by filename or by a synced alias — a page's frontmatter `title` is invisible to the resolver. Content authored against human-readable titles must be paired with filename-based links (`[[slug|Title]]`) or synced aliases; neither alone is sufficient during the window where aliases lag.

2. **Re-syncing is not a fix when the mechanism is mismatched.** The directive's first move is procedural: the operator rejects "run the sync again" as a category error. Diagnosis preceded remedy — the note exists precisely to stop the workaround-retry loop.

3. **The failure was named but not yet resolved in this note.** The note diagnoses; the remedy (the dual approach of `[[filename|Title]]` links plus fixed alias sync) is recorded in the operator's same-day follow-up directive, "Both Aliases AND Filename Links" (2026-04-13). This synthesis is the diagnosis half of that pair.

## Relationships

- [[src-2026-04-13-directive-master-review-knowledge-sweep|Synthesis — Master Review and Knowledge Sweep]] [[RELATES TO]]: the same 2026-04-13 review cycle in which the operator's eight-point acceptance criteria demanded a navigable, client-ready wiki — link resolution was the precondition for every other quality claim.
- [[second-brain-integration-requirements|Second Brain Integration System — Full Chain Requirements]] [[RELATES TO]]: the integration chain presumes the Obsidian vault navigates as one graph; near-zero link coverage breaks the chain at its entry point.

> [!question] Open Questions
>
> - Did the alias-sync fix fully land, and is Obsidian's alias resolution now trusted enough that title-style links are safe — or did the vault standardize permanently on `[[filename|Title]]`? (Requires: verification against the current vault conventions and the alias-sync fix record.)