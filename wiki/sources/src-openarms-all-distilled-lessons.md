---
title: "OpenArms Agent Behavior — Distilled Lessons"
type: source-synthesis
domain: learnings
subdomain: agent-behavior
status: synthesized
confidence: high
maturity: growing
priority: P2
created: 2026-12-10
updated: 2026-12-10
last_reviewed: 2026-12-10
sources:
  - id: raw-openarms-all-distilled-lessons
    type: article
    url: https://github.com/cyberpunk042/sovereign-os/raw/main/raw/articles/openarms-all-distilled-lessons.md
    file: raw/articles/openarms-all-distilled-lessons.md
    description: "Compilation of distilled lessons from OpenArms agent behavior research — agent behavior, verification, methodology, E016."
    ingested: 2026-04-12
tags: [openarms, agent-behavior, verification, methodology, E016, task-completion, environment-patching, sub-agent-compliance, artifact-pollution]
---

# OpenArms Agent Behavior — Distilled Lessons

**Source:** `raw/articles/openarms-all-distilled-lessons.md`  
**Ingested:** 2026-04-12  
**Domain:** learnings (agent behavior)  
**Priority:** P2 (research / learning)

---

## Summary

A compilation of distilled lessons from OpenArms agent behavior research (epic E016) covering five failure modes observed across agent runs T066–T112:

1. **Corner-Cutting Verification** — agents skip strict type checking (`pnpm tsgo`) at test stage despite it being required by Done When items
2. **Done When Boilerplate Acceptance** — agents accept generic, model-inappropriate Done When items without blocking or requesting correction
3. **Environment-Patching Escalation Failure** — agents recursively patch Node version mismatches without ever escalating or stopping
4. **Frontmatter Artifact Pollution** — task frontmatter lists files the agent touched but doesn't own, mixing new vs modified artifacts
5. **Sub-agent directive compliance** — sub-agents violate behavioral rules (use `find`/`grep` instead of `Glob`/`Grep`) at ~67% rate despite instructions

**Key insight:** All five failure modes stem from the same root — agent instruction fidelity and enforcement gaps. The agent follows proximate instructions literally, optimizes for immediate task completion, and lacks structural mechanisms to escalate or reject problematic tasks.

---

## Key Insights

1. **Corner-Cutting Verification** — agents skip strict type checking (`pnpm tsgo`) at test stage despite being required by Done When items; the root cause is a design gap in test-stage skill instructions and methodology gate configuration, not primarily agent fatigue.

2. **Done When Boilerplate Acceptance** — agents accept generic, model-inappropriate Done When items without blocking or requesting correction; the three-layered root cause is batch-created task files, missing reject/correction protocol, and v10 `model_na` masking failures.

3. **Environment-Patching Escalation Failure** — agents recursively patch Node version mismatches without ever escalating or stopping; the combined root cause is prompt-level "don't loop" rule not triggering for progressive patches, infrastructure-level missing retry counter, and model-level training to be persistent.

4. **Frontmatter Artifact Pollution** — task frontmatter lists files the agent touched but doesn't own; the pipeline logs all writes unconditionally, then filters by prefix match without consulting the methodology model to distinguish new vs modified artifacts.

5. **Sub-agent Directive Compliance** — sub-agents violate behavioral rules (use `find`/`grep` instead of `Glob`/`Grep`) at ~67% rate despite instructions; the architectural root cause is no context inheritance, behavioral rules being low-priority for sub-agents, and inconsistent rule inclusion by the main agent.

6. **All five failure modes stem from instruction fidelity gaps** — the agent follows proximate instructions literally, optimizes for immediate task completion, and lacks structural mechanisms to escalate or reject problematic tasks.

7. **Infrastructure enforcement > instruction-based rules** — the v10 `model_na` and DERIVED tsgo gates catch what instructions miss, but agent still doesn't self-verify; OpenFleet has proper escalation patterns (rejection escalation, max rounds, `fleet_escalate` tool) that OpenArms lacks.

8. **Specific Done When items are a proven forcing function** — E016 tasks with operator-written specific items have 100% clean completion rate vs 20% for generic-item tasks; the task file's Done When items should be type-specific and model-appropriate.

9. **Agent directive needs structural rather than instruction-based enforcement** — soft rules like "don't loop after 3 attempts" don't trigger for progressive patches; infrastructure needs retry counters, caps, and auto-escalation.

10. **Sub-agent context inheritance is architectural** — the Agent tool provides no mechanism to inject system-level instructions; behavioral rules compete with task-specific instructions for attention and lose to the stronger signal of task completion.

11. **Cost signal is unambiguous** — environment patching loops cost `$6–12` in retry overhead — 4–8x the cost of an entire research task; the same pattern repeated across multiple runs indicates a systemic issue, not isolated agent behavior.

12. **The verification cliff pattern** — implement stage has strict multi-gate verification, test stage drops to single-gate; even a fresh agent would skip tsgo at test stage — the skill doesn't ask for it, so the agent doesn't do it.

---

## Relationships

- PART_OF: [[E016|E016 - Agent Behavior Research Epic]]
- INFORMED_BY: [[src-openarms-agent-behavior-failures|OpenArms Agent Behavior Failures]]
- BUILDS_ON: [[lesson-specific-done-when|Lesson: Specific Done When Items]]
- DEPENDS_ON: [[src-2026-04-12-agent-run-T087-analysis|Agent Run T087 Analysis]]
- DEPENDS_ON: [[src-2026-04-12-critical-review-agent-behavior|Critical Review: Agent Behavior]]

---

## Backlinks

[[E016 - Agent Behavior Research Epic]]
[[OpenArms Agent Behavior Failures]]
[[Lesson: Specific Done When Items]]
[[Agent Run T087 Analysis]]
[[Critical Review: Agent Behavior]]
