---
title: "Synthesis — Operator Directive (2026-04-15): Execution Mode Is a Consumer Property, Not a Project Property — Solo Is the Zero State, Declared Beats Detected, and Conflation Corrections Must Be Structural"
aliases:
  - "Synthesis — Execution Mode Is a Consumer Property Directive"
  - "Operator Directive — Consumer Property vs Project Property (2026-04-15)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: directive-2026-04-15-execution-mode-consumer-property
    type: directive
    file: raw/notes/2026-04-15-directive-execution-mode-is-consumer-property-not-project.md
    title: "Operator directive — execution mode is a consumer property, not a project property (2026-04-15)"
    description: "Verbatim operator directive + agent decomposition: after `tools/gateway.py what-do-i-need` claimed 'no harness code found → solo is certain', the operator pushed back — a project is always solo by default; a harness (OpenArms) or fleet (OpenFleet) wraps it from outside and only the CONSUMER knows its runtime. Establishes five standing rules (solo is default; execution mode/methodology model/stage/SDLC profile are consumer/task properties; declared > detected; encode corrections structurally; consumer-runtime signaling belongs in the MCP config) and scopes the fix to the gateway tool + a wiki lesson + an open MCP-config signaling question."
    ingested: 2026-04-15
tags:
  - operator-directive
  - verbatim
  - execution-mode
  - consumer-property
  - project-property
  - conflation-drift
  - declared-over-detected
  - structural-enforcement
  - mcp-runtime-signaling
  - goldilocks
  - source-synthesis
relationships:
  - verb: RELATES_TO
    targets:
      - "[[mcp-runtime-signaling|MCP Runtime Signaling — Integration Guide for Consumers]]"
      - "[[execution-modes-and-end-conditions|Execution Modes and End Conditions]]"
      - "[[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]]"
  - verb: FEEDS_INTO
    targets:
      - "[[src-2026-04-15-directive-knowledge-project-methodology-rework|Synthesis — Operator Directive (2026-04-15): Knowledge-Project Methodology Rework — the 10 Verbs and Context-Aware Gateway Routing]]"
---

# Synthesis — Operator Directive (2026-04-15): Execution Mode Is a Consumer Property, Not a Project Property

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | Type | Operator directive (verbatim, sacrosanct) + agent decomposition |
> | Date | 2026-04-15 (near end of a long session) |
> | Raw source | `raw/notes/2026-04-15-directive-execution-mode-is-consumer-property-not-project.md` (83 lines) |
> | Trigger | `python3 -m tools.gateway what-do-i-need` output claimed "execution mode: solo — no harness code found → solo is certain"; agent marked it "correct"; operator pushed back |

## Summary

This directive corrects a **class of conflation** that had "slid back in": tools that pretend to *detect* properties they can only be *told*. The trigger was concrete — `gateway what-do-i-need` inferred "solo is certain" from the local absence of harness code. The operator's correction is an epistemic one about vantage points: **"you cannot know if the project is being used by a harness or a full system if you are not in the full system or the harness"** — from inside a project directory you cannot see whether some consumer elsewhere is wrapping your artifacts. Solo is therefore not a detected state but the **zero state**: "a project is always solo by default."

The directive distills into five standing rules:

1. **Solo is the default.** Any tool that "detects" a non-default execution mode from inside the project is lying — the claim is a tautology dressed as detection.
2. **Execution mode, methodology model, stage, and SDLC profile are consumer/task properties, not project properties.** Only *stable identity* (type, second-brain, domain) belongs to the project.
3. **Declared > detected for ALL identity dimensions.** Heuristics are sanity signals, never sources of truth.
4. **When a conflation is named and corrected, encode the correction structurally** (schema, lint, tool behavior) — prose alone erodes. The operator's phrase — "probably a conflation that was slidded back in" — is the core observation: corrections decay.
5. **Consumer-runtime signaling belongs in the MCP config of the consuming client**, not in heuristic detection from the hosted project — recorded as an open exploration (`.mcp.json` entries for OpenArms/OpenFleet could declare `runtime: harness-openarms-v10` / `fleet-openfleet-v1` vs default `runtime: solo-claude`), with an explicit "to explore — do not implement" status.

The same directive also names the prior conflation of the same class: an earlier session's error where the AI treated a project as **frozen to one methodology model forever**, corrected to methodology-model-per-TASK (bug → bug-fix model, feature → feature-development model, docs → documentation model). The gateway's behavior of picking ONE SDLC profile for the whole project based on auto-"detected" identity collapses layers that must remain orthogonal: stable identity (declared, never detected), phase/scale (declared, heuristic at best a sanity signal), SDLC profile (per task), methodology model (per task), execution mode (consumer's runtime).

## Key Insights

1. **Detection from the wrong vantage point is not detection.** The hosted project's filesystem is silent about its consumers; any "detection" of harness/fleet usage from inside is inference dressed as observation. The honest tool output is: "solo is the default; consumers (harnesses/fleets) declare non-default."
2. **Corrections decay; structure remembers.** The directive's most transferable insight is meta: a rule written once in prose erodes unless the tool, schema, or lint enforces it. "Remember that execution mode is not detectable" is exactly the kind of prose that fails; a gateway that stops claiming detection is the structural fix.
3. **Orthogonal layers must not be collapsed by one heuristic.** Auto-detection of "project identity" collapses five distinct layers (stable identity / phase-scale / SDLC profile / methodology model / execution mode) that differ in both ownership (project vs consumer vs task) and trustworthiness (declared vs heuristic). The fix is per-layer semantics, not a smarter detector.
4. **The fix scope was concrete, not just doctrine:** (a) log the directive verbatim; (b) fix `tools/gateway.py what-do-i-need` to stop claiming detection, treat declared values in CLAUDE.md/CONTEXT.md as authoritative, and surface the *menu* of SDLC profiles with task-tied selection criteria instead of picking one; (c) create a wiki lesson documenting the conflation class with structural prevention; (d) record the MCP-config consumer-signaling open question.
5. **This is the Goldilocks principle applied to tooling.** The directive cross-references [[right-process-for-right-context-the-goldilocks-imperative|the Goldilocks imperative]] — right process for right context, never one process for the whole project — and the Agent Failure Taxonomy Class 7 (memory/wiki conflation), of which this is a structural variant.

## Downstream Impact (verified in this vault)

The directive's "to explore" item became real infrastructure: this vault now carries [[mcp-runtime-signaling|MCP Runtime Signaling]] as a consumer integration guide, built on `MCP_CLIENT_RUNTIME` declared in the consuming client's `.mcp.json` env block, with `tools/common.py` providing `get_consumer_runtime()` / `consumer_runtime_is_declared()`. The declared-over-detected rule and the consumer-property lesson it demanded are cited across the self-identification protocol, the four-project ecosystem page, and the gateway output contract — evidence that the structural-enforcement rule (prose erodes, structure remembers) was itself honored: the correction landed in tool behavior, not just in prose.

## Limitations / Notes on the Source

- The raw note is the agent's own contemporaneous decomposition of the operator's three verbatim messages; the operator's words are preserved verbatim inside it and are quoted here where load-bearing.
- The MCP-config signaling mechanism is recorded as an open design question pending back-and-forth with the OpenArms and OpenFleet teams — the synthesis should not be read as authorizing implementation from this directive alone.

## Relationships

- **RELATES TO** [[mcp-runtime-signaling|MCP Runtime Signaling — Integration Guide for Consumers]] — the realized form of this directive's exploration item (`MCP_CLIENT_RUNTIME` declared by the consumer, never detected by the project).
- **RELATES TO** [[execution-modes-and-end-conditions|Execution Modes and End Conditions]] — the OpenArms envelope this directive says belongs to the *invoking consumer*, not the hosted project.
- **RELATES TO** [[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]] — the foundational principle this conflation class violates.
- **FEEDS INTO** [[src-2026-04-15-directive-knowledge-project-methodology-rework|Synthesis — Knowledge-Project Methodology Rework]] — the same session's companion directive that generalizes the lesson into context-aware gateway routing (WHO invokes / WHAT phase / WHICH track).

## Backlinks

[[mcp-runtime-signaling]]
[[execution-modes-and-end-conditions]]
[[right-process-for-right-context-the-goldilocks-imperative]]
[[src-2026-04-15-directive-knowledge-project-methodology-rework]]