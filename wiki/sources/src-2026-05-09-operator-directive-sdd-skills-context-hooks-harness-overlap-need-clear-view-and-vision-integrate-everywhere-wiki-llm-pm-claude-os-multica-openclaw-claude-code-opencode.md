---
title: "Synthesis — Operator Directive (Turn 3): SDD ↔ Skills ↔ Context/Context-Injection ↔ Hooks ↔ Harness Unification and Integration Everywhere"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
created: 2026-05-09
updated: 2026-12-15
sources:
  - id: 2026-05-09-operator-directive-turn-3
    type: note
    url: ""
    file: raw/notes/2026-05-09-operator-directive-sdd-skills-context-hooks-harness-overlap-need-clear-view-and-vision-integrate-everywhere-wiki-llm-pm-claude-os-multica-openclaw-claude-code-opencode.md
    description: "Operator directive 2026-05-09 (turn 3 of E024 arc) — synthesis directive: the 5 abstractions (SDD, Skills, Context/Context-Injection, Hooks, Harness Engineering) overlap heavily and need unification across tools and destinations."
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - "2026-05-09"
  - sdd-skills-context-hooks-harness
  - unification-synthesis
  - integration-everywhere
  - multi-tool-portability
  - ai-agents
  - spec-driven-development
---

# Synthesis — Operator Directive (Turn 3): SDD ↔ Skills ↔ Context/Context-Injection ↔ Hooks ↔ Harness Unification and Integration Everywhere

## Summary

Operator directive 2026-05-09 (turn 3) is a synthesis directive: the five abstractions (SDD, Skills, Context/Context-Injection, Hooks, Harness Engineering) overlap heavily, and a unified view + vision is needed. The unification must enable integration across tools (Wiki LLM, PM tools, Claude OS, Multica, OpenClaw, Claude Code, OpenCode) and across destinations (Wiki LLM, PM tools). The directive authorizes "continue" (strong-loop) to produce this synthesis.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Operator Directive — Turn 3 (E024 arc) |
> | Type | note |
> | Date | 2026-05-09 |
> | Key claim | SDD, Skills, Context, Hooks, and Harness overlap heavily; a unified framing is required to enable integration everywhere across tools and destinations. |

## Key Insights

1. **The 5 overlapping abstractions**:
   - **SDD (Spec-Driven Development)** — project/feature-level declarative spec; the SPEC programs the AI's behavior (11-impact-area denotation)
   - **Skills workflow** — Orchestrator + child skills wired by skill.md (atomic-action-level spec)
   - **Context engineering / context-injection** — WHAT the AI sees + WHEN it's injected (per Model Context Engineering)
   - **Hooks** — lifecycle-event-driven behavior modification (per Hook Architecture)
   - **Harness engineering** — runtime substrate that hosts the AI (OpenArms, OpenClaw, Multica, etc.)

2. **Overlap is intentional but distinct**: The operator notes overlap A LOT, but overlap doesn't mean SAME:
   - SDD vs Skills: both declarative-spec-of-workflow, but SDD is project/feature-level; Skills are atomic-action-level
   - Context vs Injection vs Hooks vs Harness: three distinct overlapping things grouped. Context = what AI sees; injection = how it gets there; hooks = lifecycle-event mechanism; harness = runtime host

3. **Synthesis directive, not "build something new"**: The unification is a NEW KNOWLEDGE artifact that maps existing territory — it should show HOW layers relate (Venn diagram + dimensions), WHAT each provides uniquely, and HOW each is realized in each tool.

4. **Integration scope: everywhere**:
   - Both the abstractions AND the per-project Assistant Profile architecture must be integrable everywhere
   - Destinations: Wiki LLM, PM tools (Obsidian PM, Multica board), and extensible (git platforms, dashboards, terminals, etc.)
   - Tools: Claude OS, Multica, OpenClaw, Claude Code, OpenCode, and extensible (Hermes, Codex, Gemini, Pi, Cursor Agent, Kimi, Kiro CLI)

5. **Strong-loop authorization**: "continue × 2" means keep going — don't pause, don't over-survey, execute the synthesis.

## The Unification Gap

The wiki currently has SEPARATE models/patterns for each layer:
- SDD: [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts]]
- Skills: [[model-skills-commands-hooks]] + [[skill-systems-orchestrator-plus-modular-child-skills-the-architecture-pattern-anthropic-wont-solve-for-you]]
- Context: [[model-context-engineering]]
- Hooks: [[hook-architecture rules]]
- Harness: scattered across openarms/openclaw/multica work

MISSING: a single synthesis page that shows:
- HOW these 5 layers relate (Venn diagram + dimensions where they overlap)
- WHAT each provides uniquely
- HOW each is realized in each tool (5 layers × 5 tools matrix)
- WHICH layer to use when (decision tree / heuristic)
- HOW the E024 Per-Project Assistant Profile pattern bridges all 5
- HOW destinations (Wiki LLM, PM tools) consume the integrated view

## Relationships

- RELATES TO: [[spec-driven-agentic-build-is-the-2026-convergent-pattern-prompts-are-first-class-artifacts|SDD]]
- RELATES TO: [[model-skills-commands-hooks|Skills, Commands, Hooks]]
- RELATES TO: [[skill-systems-orchestrator-plus-modular-child-skills-the-architecture-pattern-anthropic-wont-solve-for-you|Skill Systems Pattern]]
- RELATES TO: [[model-context-engineering|Context Engineering]]
- RELATES TO: [[hook-architecture|Hook Architecture]]
- RELATES TO: [[per-project-assistant-profile-standards|Per-Project Assistant Profile Standards]]
- RELATES TO: [[e024-m006-cross-project-profile-catalog-everywhere-integration|E024-M006]]

## Backlinks

[[SDD]]
[[Skills, Commands, Hooks]]
[[Skill Systems Pattern]]
[[Context Engineering]]
[[Hook Architecture]]
[[per-project-assistant-profile-standards|Per-Project Assistant Profile Standards]]
[[E024-M006]]
