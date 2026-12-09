---
title: "Integration Sprint Learnings — OpenArms 2026-04-09"
type: source-synthesis
domain: learnings
status: synthesized
confidence: high
maturity: growing
created: 2026-04-09
updated: 2026-12-07
sources:
  - id: src-openarms-integration-sprint-learnings
    type: article
    file: raw/articles/openarms-integration-sprint-learnings.md
    ingested: 2026-04-09
tags:
  - integration
  - learnings
  - methodology
  - session
  - agent-workflows
---

# Synthesis — Integration Sprint Learnings — OpenArms 2026-04-09

## Summary

A detailed post-mortem of a three-task integration sprint (T039-T041) completed on 2026-04-09. The sprint aimed to wire network rules, cost tracking, and hook events into the runtime. The work succeeded in creating three thin bridge modules with clean separation, but revealed systemic issues in the development methodology including compliance checker false positives, timing gaps in stage transition detection, and inaccurate per-stage cost attribution.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | Integration Sprint Learnings |
> | Date | 2026-04-09 |
> | Project | OpenArms |
> | Key claim | Integration tasks produce high product value per dollar but require methodology refinements |

## Key Insights

### What Worked

1. **Specific Done When items force real integration** — When Done When specifies exact runtime files (e.g., `src/infra/net/fetch-guard.ts` imports and calls `evaluateHostAccess()`), the agent modifies that exact file. Vague items get checked off reflexively.

2. **The agent creates bridge/adapter modules** — Instead of massive changes to existing files, the agent created thin adapter modules:
   - `src/infra/net/network-rules-bridge.ts` — bridges resolver into fetch-guard
   - `src/commands/agent-run-cost.ts` — bridges cost accumulator into agent-run
   - `src/commands/agent-run-hooks.ts` — bridges hook events into agent-run
   
   This is good architecture: minimal diff to core files, clean separation. Future methodology should recognize this pattern as valid.

3. **Cost comparable to standalone tasks** — $11.77 for 3 integration tasks (~$4/task). Standalone module tasks cost $3-10/task. Integration produces far more product value per dollar.

### What Needs Improvement

1. **Compliance checker false positives on integration tasks** — The `scaffold_business_logic` detector flags `.map()`, `.trim()`, `.split()` in modified existing files. Integration tasks inherently modify existing files that already contain these patterns. Need to:
   - Only flag NEW files in scaffold, not edits to existing files
   - Or whitelist patterns in files that existed before the task

2. **implement_modified_tests timing issue** — The stage transition detection from frontmatter edits is slightly offset from when files are actually modified. This causes false positives when the agent writes tests near a stage boundary. Need to:
   - Track stage transitions by commit messages (more reliable) instead of frontmatter edit timestamps
   - Or add a tolerance window around stage transitions

3. **Cost per stage accuracy** — Per-stage costs show >100% total because:
   - Pre-stage research (reading code before starting scaffold) isn't attributed
   - Sub-agent costs go to the wrong stage
   - Stage transitions are detected late (frontmatter edit, not first file write)
   Solution: add a "research" pseudo-stage for pre-work, attribute sub-agent costs separately.

4. **Task Done When should always name integration points** — Every task of type `task` (not docs/spike) should have at least one Done When item naming the specific runtime file that consumes the new code. This should be enforced in the schema or at task creation time.

5. **Bridge module pattern should be documented** — The agent's pattern of creating adapter/bridge modules is good practice. Document it in the methodology as the preferred integration approach: create a thin bridge, import it from the consumer, keep the core module unchanged.

## Metrics Comparison

| Metric | Standalone (T023-T025) | Integration (T039-T041) |
|--------|------------------------|-------------------------|
| Tasks | 3 | 3 |
| Duration | ~50min total | 37min |
| Cost | ~$16 total | $11.77 |
| Commits | 12 | 9 |
| Tests | 83+ | 53 |
| Runtime files modified | 0 | 3 (fetch-guard, agent-run, types) |
| Files created | 8 standalone modules | 6 (3 bridges + 3 tests) |
| Product value | None (orphaned) | High (features work) |

## Open Questions

- How should the compliance checker be configured to avoid false positives on integration tasks that modify existing files?
- Should stage transitions be tracked by commit messages instead of frontmatter edit timestamps?
- What is the optimal way to attribute "research" work (reading code before starting scaffold) to cost calculations?

## Relationships

- RELATES TO: [[openarms-methodology-evolution-2026-04-09|Source — OpenArms Methodology Evolution 2026-04-09]]
- RELATES TO: [[openarms-lesson-methodology-model-right-sizing|Source — OpenArms Lesson Methodology Model Right Sizing]]
- RELATES TO: [[structured-context-is-proto-programming-for-ai-agents|Source — Structured Context Is Proto-Programming for AI Agents]]

## Backlinks

[[Source — OpenArms Methodology Evolution 2026-04-09]]
[[Source — OpenArms Lesson Methodology Model Right Sizing]]
[[Source — Structured Context Is Proto-Programming for AI Agents]]
