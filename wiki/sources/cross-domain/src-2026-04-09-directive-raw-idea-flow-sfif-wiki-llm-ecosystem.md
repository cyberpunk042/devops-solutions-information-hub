---
title: "Synthesis — Operator Directive (2026-04-09): Raw Idea Flow — The SFIF Build Lifecycle, Skyscraper/Pyramid/Mountain, the Wiki-LLM Evolution, and the Skills/Commands/Hooks Ecosystem That Seeded the Whole Methodology System"
aliases:
  - "Synthesis — Raw Idea Flow: Patterns, Standards, Wiki LLM Evolution (2026-04-09)"
  - "SFIF Origin Directive (2026-04-09)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: directive-2026-04-09-raw-idea-flow-patterns-standards
    type: directive
    file: raw/notes/2026-04-09-user-directive-raw-idea-flow-patterns-standards.md
    title: "Operator directive — raw idea flow: patterns, standards, wiki LLM evolution (2026-04-09)"
    description: "Verbatim operator directive (137-line raw note: verbatim block + interpretation) that formalizes the Scaffold → Foundation → Infrastructure → Features (SFIF) 4-stage build lifecycle as a universal, recursive pattern; introduces the Skyscraper/Pyramid/Mountain structural-maturity analogy; defines the POC-vs-MVP distinction; proposes evolving the Karpathy-style LLM Wiki into a wiki/log + wiki/backlog (epics/modules/tasks/issues) structured-PM substrate with heavy metadata/annotations; calls for using all high-quality marketplace skills plus hooks/reverse-hooks and custom per-role /commands (naming artemgetmann/claude-slash-commands and backnotprop/plannotator); and positions the whole model as the standard OpenFleet agents will embrace. Closes with specs.md/design.md as standard agent artifacts and 'check if we need to improve our second brain too.'"
    ingested: 2026-04-09
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - sfif
  - scaffold-foundation-infrastructure-features
  - skyscraper-pyramid-mountain
  - build-lifecycle
  - wiki-llm
  - structured-pm
  - backlog-epics-modules-tasks-issues
  - skills-commands-hooks
  - openfleet
  - second-brain
  - methodology
  - source-synthesis
relationships:
  - verb: ORIGINATES
    targets:
      - "[[scaffold-foundation-infrastructure-features|Scaffold → Foundation → Infrastructure → Features (validated pattern)]]"
      - "[[skyscraper-pyramid-mountain|Skyscraper, Pyramid, Mountain (concept)]]"
  - verb: IMPLEMENTS
    targets:
      - "[[methodology-framework|Methodology Framework (the meta-system that consumes SFIF)]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-11-methodology-full-directive-log|Synthesis — Full Directive Log: Methodology Standards Initiative (2026-04-11) — the two-days-later refinement of this directive's 'standards for everything' demand]]"
      - "[[src-claude-slash-commands|Synthesis — Claude Code Slash Commands (artemgetmann) — one of the two repos this directive ordered ingested]]"
---

# Synthesis — Operator Directive (2026-04-09): Raw Idea Flow — SFIF, Skyscraper/Pyramid/Mountain, Wiki-LLM Evolution

> [!info] Directive reference card
> **Issued:** 2026-04-09, as a stream-of-consciousness operator directive (verbatim block + structured interpretation in the raw note) · **Significance:** the earliest formal articulation of the build-lifecycle doctrine the whole methodology system was later built on — SFIF, the Skyscraper/Pyramid/Mountain analogy, and the wiki-as-PM substrate all appear here first, two days before the 2026-04-11 Methodology Standards Initiative directive log that pressure-tested them.

## Summary

This 137-line raw note is the origin document for three load-bearing concepts in this vault. **(1) SFIF:** the operator articulates a universal 4-stage build lifecycle — Scaffold (core config, project structure, tech stack, AI files, READMEs) → Foundation (modules, design system, spine structure, diagrams, architecture docs, ending in a single entry point to build/update) → Infrastructure (common components others depend on — e.g., an Excel module or an MCP tool-caller; after this stage "you already have a solution, but it doesn't do anything special") → Features (the specialized product value) — and explicitly notes the pattern is **recursive**: it repeats at project level, feature level, design level, and across sub-components, sometimes top-down, sometimes bottom-up. **POC vs MVP** is defined inside the same frame: a POC "rushes things and skips steps to deliver something that would normally need to be rewritten"; an MVP is done properly with at least three good features and is ready to scale. **(2) Skyscraper/Pyramid/Mountain:** the skyscraper is the ideal (clean structure, achievable from scratch or when anything can be refactored), the mountain is "the spaghetti and deprecated patterns and solutions," and the pyramid is the deliberate compromise for dealing with real-world limitations — used in the operator's systems-course. **(3) Wiki-LLM evolution:** adapt the Karpathy-style LLM wiki into a structured-PM substrate — `wiki/log` (notes/messages log) plus `wiki/backlog` with `/epics|modules|tasks|issues`, heavy use of document headers/annotations/metadata/custom-fields, specs.md and design.md as standard agent artifacts — which "doesn't remove anything that we are already doing in openfleet, it just transforms it, evolves it," and once done becomes the model that OpenFleet's group-calls, tool-chains, and sync features embrace, fitting the Ops/Kanban board and the real PM/Scrum/Plane board. Along the way the directive orders concrete ecosystem work: use all high-quality marketplace skills, explore hooks and "reverse hooks," build custom per-role /commands, and pair commands with plugins — naming `artemgetmann/claude-slash-commands` and `backnotprop/plannotator` ("which will be key, especially with the PM"). The raw note's own interpretation section decomposes this into 5 topics and 10 action items, and closes with "This is a long task, treat it as such and check if we need to improve our second brain too."

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `raw/notes/2026-04-09-user-directive-raw-idea-flow-patterns-standards.md` (137 lines, read in full) |
> | Type | Operator directive — verbatim stream + structured interpretation |
> | Date | 2026-04-09 (ingested 2026-04-09) |
> | Key claim | The Scaffold → Foundation → Infrastructure → Features lifecycle is a universal, recursive build pattern, and the wiki (log + backlog + metadata) is the substrate that lets agents work inside it |

## Key Insights

### 1. SFIF's stage exit criteria are behavioral, not deliverable-based

> [!abstract] Each stage ends with a changed capability, not a file list
> The operator's own words define the exits: after **scaffold** you have decided "where the project is headed and choosing the main technologies"; after **foundation** you have "a single entry point to manage everything, build, and update your product build"; after **infrastructure** "you already have a solution, but it doesn't do anything special; it's simply in place and established" — and crucially, "if you want to add a feature, you just have to respect the structure and design," which is "what an AI does naturally when instructed with the right configuration." The last clause is the payoff the whole agent-compliance effort later chased: a properly-built SFIF base is what makes AI agents productive without micro-management.

### 2. The pattern's recursion is the load-bearing property

The directive states SFIF "repeat[s] again" for any single feature or sub-development, "at multiple stage[s]," "sometimes top-down and then bottom-up," and gives the front ↔ middleware ↔ backend (or mediator, "when there is more than two ends") example: "this is not limited to the literal of it but like top-down and bottom-up there is a pattern and paradigms." This is why the later [[scaffold-foundation-infrastructure-features]] pattern page carries per-layer instances (frontend, middleware, backend, per-project) rather than a single linear chain.

### 3. POC and MVP are posture distinctions, not size distinctions

"POC is when you rush things and skip steps to deliver something that would normally need to be rewritten. One or two or three features that prove the concept. MVP is when you do things properly and have at least three good features/features, plus additional ones, and are ready to scale/evolve without major problems." The difference is whether SFIF stages were honored — a POC skips them (mountain behavior), an MVP respects them (pyramid/skyscraper behavior). Reading this alongside [[skyscraper-pyramid-mountain]]: the pyramid "is how you deal with real world situation in general or already damaged solution[s] to be able to compromise and deliver anyway."

### 4. The wiki was proposed as the PM data layer, with an explicit layer argument

The directive's wiki-LLM section specifies `wiki/log` + `wiki/backlog/epics|modules|tasks|issues`, "high usage of the document header / annotations and metadata and custom fields," and per-artifact "high standards definition to be able to compare from strong document once those are defined and then the standards or vice-versa" — i.e., standards and exemplars bootstrap each other. It claims even a single agent (without OpenFleet) can "follow methodologies and proceed in orderly steps and respect rules" on this substrate, and that information will "transfer back to all the other project[s] and serve as a model." This is the direct ancestor of the vault's own backlog tree (`wiki/backlog/epics|modules|tasks`) and of the 2026-04-11 directive log's "standards for everything with example of document on top of the standards documents for each artifact type."

### 5. The ecosystem order (skills → hooks → commands → plugins) was a deliberate pairing strategy

Four short blocks in the verbatim: use "all the superpower and main skills from high quality repositories marketplaces packs"; "use the hooks and the notions of reverse hooks more"; "do our own custom /commands generic and per role, a bit like for the skills"; and pair commands with plugins — plannotator flagged as "key (especially with the PM)." The per-role framing of /commands ("a bit like for the skills") prefigures the later per-role command-architecture work in this vault, and the named repos were both ingested (see [[src-claude-slash-commands|Claude Code Slash Commands]] and the plannotator synthesis), closing action items 4 of the note's own 10-item list.

## Deep Analysis

### Provenance — deleted synthesis, restored

An earlier synthesis of this note (`wiki/sources/src-2026-04-09-user-directive-raw-idea-flow-patterns-standards.md`) was created 2026-12-11 (commit 601895d) and deleted in the 2caee80 source-tree cleanup on 2026-12-18 — the same cleanup that removed dozens of thin directive syntheses and left this raw note unsynthesized. This page is its re-synthesis from the full 137-line raw note under the current cross-domain directive-synthesis convention (matching [[src-2026-04-13-sdlc-methodology-layer-correction-directives]] and [[src-2026-04-15-directive-no-caps-no-compact-read-full]]).

### Where the directive's threads landed

| Thread (2026-04-09) | Later artifact |
|---|---|
| SFIF 4-stage lifecycle | [[scaffold-foundation-infrastructure-features]] (validated pattern, layer 5) with per-project/per-layer instances |
| Skyscraper/pyramid/mountain | [[skyscraper-pyramid-mountain]] (concept, layer 2), incl. "SFIF alignment is the Skyscraper's distinguishing property" |
| Wiki-LLM as PM substrate | This vault's own `wiki/backlog/epics|modules|tasks` tree + the methodology-framework pages that cite this note as IMPLEMENTS source |
| Standards + exemplars per artifact type | 2026-04-11 [[src-2026-04-11-methodology-full-directive-log|Methodology Standards Initiative]] directive log ("standards for everything with example of document") |
| Per-role /commands, hooks/reverse-hooks | Per-role command-architecture and hooks-lifecycle pages under `wiki/domains/ai-agents/patterns/` |
| OpenFleet embraces the model | OpenFleet methodology-scan / immune-system syntheses; SFIF pattern page carries an OpenFleet instance |

## Open Questions

- The directive's action item "Document the preferred work window in Claude Code Scheduling" (Claude's off-peak 2× usage promotion, March 2026) does not appear to have a dedicated wiki page — the promotion text is preserved only inside this raw note. (Low value today; the promotion expired 2026-03-28.)
- "Reverse hooks" are named here but never defined in the note; whether the later hooks-lifecycle work actually covers the reverse-hook notion is worth verifying when that pattern page is next touched.

## Relationships

- IMPLEMENTS INTO: [[methodology-framework|methodology-framework]]

## Backlinks

[[methodology-framework|methodology-framework]]
