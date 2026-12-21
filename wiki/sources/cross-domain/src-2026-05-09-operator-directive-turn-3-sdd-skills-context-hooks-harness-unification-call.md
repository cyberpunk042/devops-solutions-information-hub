---
title: "Synthesis — Operator Directive (2026-05-09, turn 3): SDD ↔ Skills ↔ Context/Context-Injection ↔ Hooks ↔ Harness Overlap Heavily — Need a Clear View + Vision + Integration Everywhere (Wiki LLM · PM Tools · Claude OS · Multica · OpenClaw · Claude Code · OpenCode)"
aliases:
  - "Synthesis — SDD/Skills/Context/Hooks/Harness Unification Directive"
  - "Operator Directive — Turn 3 Unification Call (2026-05-09)"
  - "The Five-Overlapping-Abstractions Directive"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
last_reviewed: 2026-12-21
sources:
  - id: operator-directive-2026-05-09-turn-3
    type: directive
    file: raw/notes/2026-05-09-operator-directive-sdd-skills-context-hooks-harness-overlap-need-clear-view-and-vision-integrate-everywhere-wiki-llm-pm-claude-os-multica-openclaw-claude-code-opencode.md
    title: "Operator directive 2026-05-09 (turn 3 of the E024 per-project-assistant arc) — verbatim + note-side decomposition"
    description: "Sacrosanct verbatim operator directive: 'In the end SDD and Skills workflow overlap a lot, then context and context-injection / hooks and harnesss engineering too but, what I mean is we need a clear view and vision on and about all this. continue / Both need to be possible to use / integrate properly everywhere, Wiki LLM, PM management tools, etc.... Through whatever tool Claude OS, Multica, OpenClaw, Claude Code, OpenCode... continue'. The raw note carries the decomposition (A: the 5 abstractions; B: the overlap observation; C: the clear-view directive + strong-loop 'continue'; D: destinations = Wiki LLM, PM tools, etc.; E: tool spectrum = Claude OS, Multica, OpenClaw, Claude Code, OpenCode + extensible), the unification-gap statement (the wiki had separate models per layer but no single page relating them), a 5-step action plan, and a five-clause no-conflate guard (overlap ≠ same; context/injection/hooks/harness are three-plus distinct things; synthesis-not-build; tool-agnostic integration; execute-don't-pause)."
    author: operator
    published: 2026-05-09
    ingested: 2026-05-09
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - e024
  - sdd
  - skills
  - context-engineering
  - context-injection
  - hooks
  - harness-engineering
  - unification-synthesis
  - integration-everywhere
  - multi-tool-portability
  - claude-os
  - multica
  - openclaw
  - claude-code
  - opencode
  - no-conflate-guard
  - source-synthesis
relationships:
  - verb: FEEDS INTO
    targets:
      - "[[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools|Concept — The Declarative Agent Programming Spectrum]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-05-09-operator-directive-turn-2-hermes-clarification-frontier-pulling-classify-existing-approaches|Synthesis — Operator Directive (2026-05-09, turn 2): Hermes Clarification, Information-Surfacing, Pull-from-Frontier]]"
      - "[[src-2026-05-09-operator-correction-turn-4-do-not-conflate-corrupt-redefine-profile|Synthesis — Operator Correction (2026-05-09, turn 4): DO NOT CONFLATE/CORRUPT/REDEFINE Profile]]"
      - "[[src-2026-05-09-operator-correction-turn-6-profiles-plural-per-project-focused-assistant-jobs|Synthesis — Operator Correction (2026-05-09, turn 6): PROFILES PLURAL per project]]"
---

# Synthesis — Operator Directive (2026-05-09, turn 3): The Unification Call

> [!info] Reference card
>
> | Field | Value |
> |---|---|
> | **Directive** | SDD ↔ Skills ↔ Context/Context-Injection ↔ Hooks ↔ Harness overlap heavily; need a clear view + vision; integrate everywhere |
> | **Arc** | E024 per-project-assistant configurations, session turn 3 (2026-05-09) |
> | **Named destinations** | Wiki LLM (this vault), PM management tools, "etc." |
> | **Named tools** | Claude OS, Multica, OpenClaw, Claude Code, OpenCode, "..." |
> | **Authorization** | "continue" ×2 — strong-loop; execute, do not pause |
> | **Output demanded** | A unification + integration SYNTHESIS (new knowledge artifact, not new tooling) |
> | **Downstream artifact** | [[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools\|Declarative Agent Programming Spectrum concept]] |

## Summary

This raw note is the verbatim record of the operator's turn-3 directive in the 2026-05-09 E024 arc: the observation that five abstractions the wiki already models separately — **SDD**, **Skills workflows**, **Context/Context-Injection**, **Hooks**, and **Harness engineering** — "overlap a lot," paired with the demand for "a clear view and vision on and about all this" and the requirement that the unified view "be possible to use / integrate properly everywhere" — across the Wiki LLM, PM management tools, and "whatever tool" (Claude OS, Multica, OpenClaw, Claude Code, OpenCode, extensible). The note is more than a quote: it carries the acting session's own decomposition (five labeled sections A–E), an explicit statement of the unification gap (the vault had per-layer models but no page showing how the layers relate, what each provides uniquely, how each is realized per tool, which layer to use when, and how the E024 Per-Project Assistant Profile bridges all five), a five-step action plan, and a five-clause no-conflate guard that constrains how the synthesis may be written (overlap does not mean same; context vs injection vs hooks vs harness are distinct; this is a synthesis directive, not a build directive; the result must be tool-agnostic per the anti-vendor-lock-in mission; "continue" ×2 authorizes execution without pausing). The directive's downstream product is the [[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools|Declarative Agent Programming Spectrum]] concept page — originally 5 layers, widened to 7 (adding L0 Agents Brain Files and L3 Commands) after the turn-4 correction.

## Key Insights

1. **The operator's overlap claim is a taxonomy critique, not a merge request.** The no-conflate guard in the note is explicit: "overlap doesn't mean SAME." SDD and Skills both encode workflows declaratively but at different granularities (project/feature-level vs atomic-action-level); context (what the AI sees), injection (how it gets there), hooks (the lifecycle-event mechanism), and harness (the runtime that hosts the agent) are "three distinct overlapping things grouped." The directive asks for ONE clear view that MAPS distinct territory — a knowledge artifact — not for collapsing the categories into one tool's config. The downstream spectrum concept honors exactly this: 7 named layers that "compose; per-project Profiles span across them but DO NOT collapse them."

2. **"Integrate properly everywhere" is the anti-vendor-lock-in mission applied to abstractions.** The destinations (Wiki LLM, PM tools) and the tool spectrum (Claude OS, Multica, OpenClaw, Claude Code, OpenCode, "…") are named as axes of an integration matrix, and the guard clause states the unified view "must be tool-agnostic (per the anti-vendor-lock-in mission)." Each of the five (later seven) layers is realized in each tool through different native mechanisms; the clear view is what makes portability possible — you can only move a behavior definition across tools if you know which layer programs it.

3. **The note is a model of the vault's own directive-processing discipline.** It follows the standing pattern: verbatim quote logged sacrosanct BEFORE acting → decomposition without paraphrasing the directive → explicit gap statement → numbered action plan with status → no-conflate guard → "continue" treated as strong-loop authorization ("Don't pause, don't over-survey, execute"). This is the same discipline the [[src-2026-05-08-brain-improvement-mandate-meta-arc-and-documentation-as-substitute-for-discipline|Brain-Improvement Mandate meta-arc]] synthesis later audits; turn 3 is an instance of the discipline working as designed.

4. **The directive's action plan was consumed end-to-end.** Of the note's five planned actions — log verbatim (done in the note), author the unification concept page, cross-reference into existing models (context-engineering, skills-commands-hooks, spec-driven lesson), update E024 to reference the spectrum page, and run `pipeline post` — the surviving artifacts are the spectrum concept page (citing this raw note as its primary source) and the E024 linkage recorded in the concept's frontmatter (`epic-e024`). The vault's provenance chain from verbatim directive → concept page is intact and traceable.

5. **Turn 4 immediately widened the taxonomy — and the raw note preserved the pre-correction state.** The spectrum concept carries a `> [!warning]` refactor banner: the operator's turn-4 correction ("we see more, commands, hooks, agents brain files, etc...") expanded the 5-layer frame to 7 layers (L0 Agents Brain Files, L1 SDD, L2 Skills, L3 Commands, L4 Context/Injection, L5 Hooks, L6 Harness), with "etc." left open for further layers (MCP server design, telemetry config, governance gates). This synthesis is therefore deliberately kept at the raw note's 5-abstraction framing: the note is the primary source for what the operator said on turn 3, and the 7-layer widening is recorded on the concept page, not back-edited here.

## Deep Analysis

### Position in the E024 arc

The 2026-05-09 session is logged turn-by-turn in the vault: turn 2 ([[src-2026-05-09-operator-directive-turn-2-hermes-clarification-frontier-pulling-classify-existing-approaches|Hermes clarification + frontier-pulling + 7-URL ingestion]]), turn 3 (this note — the unification call), turn 4 ([[src-2026-05-09-operator-correction-turn-4-do-not-conflate-corrupt-redefine-profile|DO NOT CONFLATE/CORRUPT/REDEFINE Profile — the 7-layer widening lives here]]), turn 5 (per-project profile authoring boundary), turn 6 ([[src-2026-05-09-operator-correction-turn-6-profiles-plural-per-project-focused-assistant-jobs|PROFILES PLURAL, one focused assistant job each, concurrent 24/7]]), turn 8 (common cross-project cursor state surface). Turn 3 is the arc's conceptual hinge: turns 2 and 4 are corrections around it, and turns 5–8 operationalize its output. Reading the spectrum concept page without this note loses the "why" — the operator's own words that five separate models were insufficient and that the unification had to serve integration across every tool and destination.

### What the note contributes beyond its verbatim quote

Three things. First, the **gap statement**: a precise inventory of what the vault was missing (how layers relate; unique provision per layer; per-tool realization matrix; which-layer-when heuristic; the Profile-as-bridge; destination consumption). That inventory became the spectrum concept's section structure. Second, the **no-conflate guard**, which pre-commits the synthesis against the exact failure modes the operator had been correcting across the arc (conflation, minimization, unsolicited building). Third, the **destination/tool enumeration**, which became the integration matrix's axes — including the explicit extensibility markers ("etc.", "...") that keep the matrix open rather than frozen at the 2026-05-09 tool set.

### Relationship to the standing rules cluster

The "continue ×2 — don't pause" authorization is the turn-3 instance of the doctrine the vault converged on elsewhere: rules and directives exist to filter WHICH action happens next, not to authorize idling or meta-surveying. See [[freeze-after-correction-is-class-9-of-agent-failure-taxonomy-abdication-as-freeze|Lesson — Freeze-After-Correction Is Class 9]] (generalizing the operator's 2026-05-04 "rules are the CURE, not the cause" directive). The note's guard clause "synthesis directive, not 'build something new'" is the same discipline in the opposite direction: strong-loop authorization does not license scope invention.

## Open Questions

> [!question] Has the "which layer to use when" heuristic been pressure-tested? (Requires: a concrete per-project Profile authoring session where the author must choose between L1–L6 realizations of the same behavior and record why.)

The directive demanded a decision tree / heuristic as part of the missing synthesis. The spectrum concept exists and is seed-maturity; whether the heuristic survives contact with real E024 profile authoring (turns 5–8 artifacts suggest active iteration) is not yet evidenced in the vault.

## Relationships

- FEEDS INTO [[declarative-agent-programming-spectrum-five-layers-spec-skill-context-hook-harness-unified-and-integration-matrix-across-tools|Concept — The Declarative Agent Programming Spectrum]] — the directive's named downstream artifact; this raw note is that page's primary source.
- RELATES TO [[src-2026-05-09-operator-directive-turn-2-hermes-clarification-frontier-pulling-classify-existing-approaches|Synthesis — Operator Directive (2026-05-09, turn 2)]] — preceding turn of the same E024 session.
- RELATES TO [[src-2026-05-09-operator-correction-turn-4-do-not-conflate-corrupt-redefine-profile|Synthesis — Operator Correction (2026-05-09, turn 4)]] — the correction that widened this directive's 5-layer frame to 7 layers.
- RELATES TO [[src-2026-05-09-operator-correction-turn-6-profiles-plural-per-project-focused-assistant-jobs|Synthesis — Operator Correction (2026-05-09, turn 6)]] — later operationalization: profiles plural, one focused assistant job each.
- DERIVED FROM `raw/notes/2026-05-09-operator-directive-sdd-skills-context-hooks-harness-overlap-need-clear-view-and-vision-integrate-everywhere-wiki-llm-pm-claude-os-multica-openclaw-claude-code-opencode.md` (94 lines; read in full).
- PARALLELS [[src-2026-05-08-brain-improvement-mandate-meta-arc-and-documentation-as-substitute-for-discipline|Synthesis — Brain-Improvement Mandate Meta-Arc]] — same directive-processing discipline (verbatim-first, decompose, act, post) operating as designed.