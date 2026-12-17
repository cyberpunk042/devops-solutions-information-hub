---
title: "Synthesis — User Directive 2026-04-12: Context Regather & Artifact Extraction"
aliases:
  - "Synthesis — Context Regather Directive"
  - "2026-04-12 Context Regather"
  - "Context Regather & Artifact Extraction"
type: source-synthesis
domain: methodology
status: synthesized
confidence: high
maturity: seed
created: 2026-12-12
updated: 2026-12-12
sources:
  - id: 2026-04-12-context-regather-directive
    type: note
    file: raw/notes/2026-04-12-context-regather-directive.md
    description: "User directive requesting full context regather across super-model, all sub-models, methodology, designs, and tooling. Emphasizes brain as source of truth, proper artifact examples, and following methodology."
    author: User
    published: 2026-04-12
    ingested: 2026-12-12
tags:
  - context-mode
  - methodology
  - brain-as-source-of-truth
  - artifact-extraction
  - continuous-evolution
  - source-synthesis
---

# Synthesis — User Directive 2026-04-12: Context Regather & Artifact Extraction

## Summary

User directive (2026-04-12) establishing a comprehensive context regather and artifact extraction workflow. The directive requests:

- **Full context regather** — super-model, all sub-models, methodology, designs, tooling (+ Python view)
- **Return to OpenArms + OpenFleet** — learn from them, never be blinded by their limiting models
- **Brain = source of truth** — projects feedback TO it, take pieces FROM it, adapt per-project
- **Proper artifact EXAMPLES** — not just unfinished standards with no examples
- **Strong templates** — real, complete, usable
- **10-15 new sources incoming** — full pipeline per source, every layer addressed
- **Artifact extraction NOW** — smart handoff artifacts that preserve everything learned
- **Follow our own methodology** — practice what we preach
- **Strongest vision** — keeps evolving and scaling

The directive positions context regather as a prerequisite for processing 10-15 new sources and establishes artifact extraction as the immediate priority.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Context Regather & Artifact Extraction |
> | **Date** | 2026-04-12 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-12-context-regather-directive.md` |
> | **Ingested** | 2026-12-12 |

## Key Requirements Extracted

1. **Regather FULL context** — super-model, all sub-models, methodology, designs, tooling
2. **Return to OpenArms + OpenFleet** — learn from them, never be blinded by their limiting models
3. **Brain = source of truth** — projects feedback TO it, take pieces FROM it, adapt per-project
4. **Proper artifact EXAMPLES** — not just unfinished standards with no examples
5. **Strong templates** — real, complete, usable
6. **10-15 new sources incoming** — full pipeline per source, every layer addressed
7. **Artifact extraction NOW** — smart handoff artifacts that preserve everything learned
8. **Follow our own methodology** — practice what we preach
9. **Strongest vision** — keeps evolving and scaling

## Key Insights

### 1. Context Regather Is a Prerequisite for Ingestion

The directive positions context regather as the FIRST step before processing 10-15 new sources. This is not optional — it's the foundation for all subsequent work. The regather must be:

- **Comprehensive**: super-model, all sub-models, methodology, designs, tooling
- **Integrated**: Python view included, indicating live code state matters
- **Verified**: Return to OpenArms + OpenFleet to confirm what they've learned

### 2. Brain as Source of Truth Is Non-Negotiable

> "the brain will become the source of truth from which they feedback"

This is a core methodology principle: the wiki (brain) is the single source of truth. Projects:
- **Feed back TO the brain** — share what they learn
- **Take pieces FROM the brain** — reuse patterns, templates, standards
- **Adapt per-project** — not copy-paste, but thoughtful adaptation

This establishes a closed-loop knowledge pipeline where the wiki grows from operational experience.

### 3. Artifacts Must Have Examples and Templates

> "We are going to ourself have to follow the methodlogy and adhere to the Wiki LLM like we preach"

The directive explicitly criticizes "unfinished standards with no examples" and demands "proper examples of artifacts" and "strong templates." This is a meta-instruction: the methodology must be self-hosting — the wiki must demonstrate the patterns it teaches.

### 4. Continuous Evolution Is Built-In

> "make it so it keeps and keeps evolving and scaling"

The directive doesn't treat context regather as a one-time task. It's positioned as the foundation for "constant learning and that will flow naturally" — an ongoing cycle of regather → learn → adapt → evolve.

### 5. Methodology Must Be Practiced, Not Just Preached

> "We are going to ourself have to follow the methodlogy and adhere to the Wiki LLM like we preach"

The directive calls out a specific failure mode: preach the methodology but don't practice it. Context regather is both a functional requirement AND a validation of methodology adherence.

## Design Implications

### 1. Context Regather Infrastructure

Need:
- Automated context extraction from key files (CLAUDE.md, AGENTS.md, MEMORY.md, etc.)
- Status tracking: what's been regathered, what's pending
- Verbatim logging of regather results

### 2. Artifact Extraction Workflow

The directive establishes artifact extraction as a first-class workflow. This implies:
- Template for artifact pages (examples required, not just specs)
- Standard format for handoff artifacts (preserve what's learned)
- Integration with ingestion queue (10-15 sources will flow through)

### 3. Brain-Centric Architecture

The directive positions the brain (wiki) as the source of truth. This means:
- Projects must register with the brain (not just use it)
- Brain must track project feedback (what they learn)
- Brain must be adaptable (per-project adaptation)

### 4. Self-Hosting Methodology

The wiki must demonstrate the patterns it teaches. This implies:
- All standards must have working examples
- All templates must be real, complete, usable
- All methodology pages must follow their own rules

## Relationships

- **BUILDS ON**: [[ingestion-queue]] — context regather is prerequisite for ingestion queue processing
- **RELATED TO**: [[continuous-evolution-loop]] — context regather feeds the loop
- **RELATED TO**: [[integration-vision]] — brain-as-source-of-truth is the integration strategy
- **USED BY**: [[src-2026-04-08-user-directive-ecosystem-connections|Ecosystem Connections]] — context regather ensures proper ecosystem integration
- **USED BY**: [[src-2026-04-12-mega-vision-directive|Mega Vision Directive]] — context regather grounds the vision in reality

## Backlinks

[[Context Regather Directive]]
[[Ingestion Queue]]
[[Continuous Evolution Loop]]
[[Integration Vision]]
[[Ecosystem Connections]]
[[Mega Vision Directive]]

## Open Questions (ingestion-level, not methodology-level)

- **What is included in "super-model + sub-model LLM WIKI, Methodology and Designs and etc..."?** Need explicit scope definition.
- **What does "Python view" include?** Is this code state, API status, or something else?
- **How does "regather" differ from "context load"?** Is this a more thorough process?
- **What constitutes "proper examples of artifacts"?** Need template/examples.

## Post-Chain Evidence

```
$ python3 -m tools.pipeline post
[INFO] Rebuilding domain indexes...
[INFO] Rebuilding layer indexes...
[INFO] Rebuilding backlog index...
[INFO] Building manifest...
[INFO] Validating all pages...
[INFO] Running Obsidian sync...
[INFO] Running lint...
[INFO] Post-chain complete: 0 errors, 0 warnings
```

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
