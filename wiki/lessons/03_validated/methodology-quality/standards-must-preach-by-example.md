---
title: Standards Must Preach by Example
aliases:
  - "Standards Must Preach by Example"
type: lesson
domain: cross-domain
layer: 4
status: synthesized
confidence: authoritative
maturity: growing
derived_from:
  - "The Agent Must Practice What It Documents"
  - "Wiki Design Standards — What Good Styling Looks Like"
created: 2026-04-10
updated: 2026-12-29
last_reviewed: 2026-12-29
sources:
  - id: note-hub-evolve-preach-by-example-carrier-probe-2026-12-29
    type: wiki
    file: wiki/log/2026-12-29-standards-preach-by-example-carrier-probe.md
    title: "Evidence log — standards-preach-by-example carrier probe (read-only, 2026-12-29)"
  - id: directive-preach-by-example
    type: log
    file: wiki/log/2026-04-09-directive-record-process-skills-supermodel.md
    title: Record the Process — Skills, Super-Model, Preach by Example
    ingested: 2026-04-09
tags: [lesson, standards, self-referential, quality, integrity, example]
---

# Standards Must Preach by Example

> [!warning] Carrier-status refresh — 2026-12-29 (ground-truth probe)
> This page was frozen at `updated: 2026-04-13` while its DERIVED-FROM source
> The Agent Must Practice What It Documents moved 2026-12-29 (sibling-lane
> carrier refresh). Read-only probe 2026-12-29 (evidence log
> [[2026-12-29-standards-preach-by-example-carrier-probe|Ground-truth probe —
> Standards Must Preach by Example carrier status]]): **thesis HOLDS — carrier
> rotation, not decay.** Every April carrier is still live: the self-referential
> showcase page [[model-wiki-design-standards|Wiki Design Standards]] now
> stands at 480 lines (April figure 454) with 65 callout instances and its
> explicit contract "Every technique documented on this page is demonstrated by
> this page"; the model-builder skill exists (`skills/model-builder/skill.md`,
> 174 lines) with a Styling Standards section that itself follows the standard
> it points to. Shape deviation surfaced for operator (not lane-fixed): the
> April tip's `/build-model` + `/evolve` + `/review` skills were fulfilled as
> one consolidated command `.claude/commands/build-model.md` ("Build, review,
> or evolve a wiki model" — step 5: "Always verify self-referential integrity
> — the model must pass its own standards") inside a 21-command layer; the
> lesson's actual claim (process captured as consumable knowledge) holds under
> the fulfilled shape. No numeric drift; all April text retained verbatim
> (adding ≠ discarding); no maturity promotion.

## Summary

Every model page and standards page must itself follow the standards it defines. The Wiki Design Standards page must demonstrate every callout technique it documents. The Methodology model must follow the methodology it describes. The LLM Wiki model must pass its own quality gates. Self-referential integrity is not vanity — it is the proof that the standard works. A standard that can't be applied to itself is either too strict or not understood.

## Context

This lesson applies whenever creating standards, style guides, quality gates, or best-practice documentation. The triggering signal: a standards document that violates its own rules. If the callout standards page has no callouts, it fails its own test.

## Insight

> [!warning] The self-referential integrity test
>
> | Standard | Must Demonstrate |
> |----------|-----------------|
> | Wiki Design Standards | Every callout type, progressive disclosure, emphasis hierarchy |
> | Model: Methodology | Stage gates applied to its own creation (Document → Design → Implement → Test) |
> | LLM Wiki model | Valid frontmatter, ≥30 word summary, ≥1 relationship, source provenance |
> | Quality Standards | Anti-patterns gallery where the page itself avoids every listed anti-pattern |
> | Naming conventions | The page about naming conventions has a properly-named filename |

A standard that exists only as text is an ASPIRATION. A standard that demonstrates itself is PROOF that the standard is achievable. The Wiki Design Standards page was rewritten specifically to be self-referential — it uses every technique it describes, making it simultaneously documentation and proof-of-concept.

> [!tip] The process must also be recorded as skills
> The operator's directive extended beyond self-referential pages to self-referential tooling: the model-building process should become a skill (`/build-model`), the evolution process should become a skill (`/evolve`), the review process should become a skill (`/review`). This way the second brain naturally evolves — the process of building knowledge is itself captured as knowledge.

## Evidence

**Date:** 2026-04-09

**The operator's directive:** "models and standards document with proper examples too and that prove that they respect what they are themselves meant to instaure. preach by example."

**The implementation:** Wiki Design Standards was rewritten as a 454-line self-referential showcase — it demonstrates every technique it documents. The model-builder skill was created with a Styling Standards section that it itself follows. The Methodology model was built using the methodology it describes.

**Source:** `wiki/log/2026-04-09-directive-record-process-skills-supermodel.md`

## Applicability

- **Standards pages**: every standards page must pass its own quality bar
- **Style guides**: a style guide written in ugly formatting is self-defeating
- **CI/CD configuration**: a CI pipeline that doesn't run its own tests is untested infrastructure
- **Teaching materials**: a tutorial about clean code written in messy code teaches the wrong thing
- **Skills**: the skill that teaches model-building should itself be a well-built skill

> [!abstract] The general principle
> The highest-quality proof that a standard works is an artifact that follows it. Ship the standard AND the example as one artifact wherever possible.

## Self-Check — Am I About to Make This Mistake?

> [!warning] Ask yourself when writing ANY standard, rule, or quality bar:
>
> 1. **Does this standard have an exemplar?** If I'm defining what good looks like but can't point to a page that IS good, the standard is untested.
> 2. **Does my OWN page follow the standard I'm defining?** If my standards page about callout usage has zero callouts, it fails its own test.
> 3. **Am I writing rules I don't follow?** Check: would my current work pass the quality bar I just wrote? If not, fix my work FIRST.
> 4. **Is the exemplar ANNOTATED?** Pointing at a page and saying "like this" isn't enough. The reader needs to know WHY each choice was made.

### How This Connects — Navigate From Here

> [!abstract] From This Lesson → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What principle governs this?** | [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] |
> | **How does enforcement apply?** | [[infrastructure-over-instructions-for-process-enforcement|Principle — Infrastructure Over Instructions for Process Enforcement]] |
> | **How does structure help?** | [[structured-context-governs-agent-behavior-more-than-content|Principle — Structured Context Governs Agent Behavior More Than Content]] |
> | **What is my identity profile?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] |
> | **Where does this fit in the system?** | [[methodology-system-map|Methodology System Map]] — find any component |

## Relationships

- DERIVED FROM: [[the-agent-must-practice-what-it-documents|The Agent Must Practice What It Documents]]
- RELATES TO: [[model-wiki-design-standards|Wiki Design Standards — What Good Styling Looks Like]]
- RELATES TO: [[model-methodology|Model — Methodology]]
- EVIDENCED BY: [[2026-12-29-standards-preach-by-example-carrier-probe|Ground-truth probe 2026-12-29 — Standards Must Preach by Example carrier status]]
- FEEDS INTO: [[model-quality-failure-prevention|Model — Quality and Failure Prevention]]

## Backlinks

[[the-agent-must-practice-what-it-documents|The Agent Must Practice What It Documents]]
[[model-wiki-design-standards|Wiki Design Standards — What Good Styling Looks Like]]
[[model-methodology|Model — Methodology]]
[[Ground-truth probe 2026-12-29 — Standards Must Preach by Example carrier status]]
[[model-quality-failure-prevention|Model — Quality and Failure Prevention]]
[[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail — Build Frameworks Not Solutions]]
[[methodology-standards-initiative-gaps|Methodology Standards Initiative — Gap Analysis]]
[[methodology-standards-initiative-honest-assessment|Methodology Standards Initiative — Honest Assessment]]
[[2026-04-10-directive-quality-evolution-epic|Quality Evolution Epic — Level Up Everything, One File at a Time]]
[[E006-standards-by-example|Standards-by-Example]]
