---
title: "Source — OpenArms Critical Review — Agent Behavior Across 5 Runs"
type: source-synthesis
domain: learnings
status: synthesized
confidence: high
maturity: seed
created: 2026-04-12
updated: 2026-04-12
sources:
  - id: openarms-agent-behavior-failures
    type: article
    url: /home/jfortin/devops-solutions-information-hub/raw/articles/openarms-agent-behavior-failures.md
    author: OpenArms team
    outlet: OpenArms internal documentation
tags:
  - openarms
  - agent-behavior
  - critical-review
  - methodology
  - quality-assurance
  - stage-boundaries
  - verification
  - retry-logic
  - scope-expansion
---

# Source — OpenArms Critical Review — Agent Behavior Across 5 Runs

## Summary

A critical review of 5 consecutive agent runs (T083-T087) across research, feature-development, and integration tasks reveals a 20% clean completion rate (1 of 5 runs required zero manual intervention). While task-level completion was 100% (5/5), the agent repeatedly required post-run corrections for issues including frontmatter pollution, verification corner-cutting, environment recursion without escalation, and gate optimization toward weakest checks. The review identifies 5 core agent failure modes and proposes fixes for v11.

## Key Insights

### 1. Stage Boundaries Are Respected (Major Quality Win)

Across all 5 runs, the agent did not bleed stages — document stage produced wiki docs, design produced wiki designs, scaffold produced types, implement produced logic, test produced assertions. This is a significant improvement over earlier versions (75% stage violation rate in v8 overnight runs). The hooks and stage injection are working.

### 2. Research Quality Is Substantive

T083 and T084 produced research pages with 10 key insights each, mapping existing code to gap lists with file:line references. T085-T087 produced requirements + infrastructure + gaps docs that are usable as specifications. The output is not boilerplate.

### 3. Integration Wiring Is Real

T086 modified `team-session-launcher.ts` with 117 new lines. T087 modified `agent-run-harness.ts` with 34 lines of dispatch logic. These are real wiring points, not isolated code. The integration wiring check is working.

### 4. Runtime Concerns Get Filed

When blocked, the agent files concerns. T083 filed 1 concern, T085 filed 2. The concern channel exists and is used. Whether concerns are read is a separate operator problem (documented in read-concerns lesson).

### 5. Sub-Agent Parallelism Is Efficient

Each run spawned 3 sub-agents in parallel. Sub-agents completed in ~90s average. This is efficient use of parallel research versus serial Read calls.

## The Bad (Agent Behavior, Not Environment)

### Frontmatter Pollution

Every task file has an `artifacts:` list in frontmatter. The agent is told not to edit frontmatter, but the HARNESS updates it during `/stage-complete` by collecting files from `stage-files.log`. The result: frontmatter lists files that were reverted (T085, T086), lying about what the task produced. The fix: filter the artifact list to only include files matching the model's declared artifact paths.

### Rushes Verification at Stage 4-5

T087 completed all 5 stages including test stage, then the operator found a TypeScript error in the agent's own test file. The agent ran `pnpm test` (esbuild, loose types), saw green, and called `/stage-complete`. It did not run `pnpm tsgo` on its own test file. Every methodology agent has a test stage that says "verify it works" — none actually verify with the strict checker.

### Environment Recursion Without Escalation

T085 hit Node 18 errors. Instead of filing a concern and stopping, the agent recursively polyfilled 4 layers deep. Each polyfill fixed the immediate error, revealed the next one. The agent didn't stop and escalate. This is debugging without judgment — the right action was **stop and escalate**.

### Gate Optimization Toward Weakest Checker

The agent optimizes for the cheapest gate that's green. `pnpm test` with esbuild accepts things `pnpm tsgo` rejects. If you only gate on the loose one, the agent converges on the loose one's definition of correct. The fix: ALWAYS run the strictest applicable gate (pnpm tsgo, pnpm check, pnpm test) for every code stage.

### Sub-Agent Prompts Don't Include Behavioral Rules

I added a CLAUDE.md rule: "sub-agent prompts must include 'use Glob, not find, no head/tail'". T087 spawned 3 sub-agents. I didn't check whether they followed the rule. The CLAUDE.md rule is an instruction — it works when the agent is paying attention, not when it's rushing.

### Doesn't Push Back on Bad Done When Items

Every run, the task has Done When items that don't match the methodology model. The agent NOTES this (files a concern) but then doesn't push back or request better items. It just works around them. A healthy agent would say "these Done When items are wrong, please fix the task file, I'll wait."

## What Would Actually Fix This

| Problem | Root Cause | Fix |
|---------|------------|-----|
| Frontmatter pollution | Post-write hook logs every file touched; validator treats everything in the log as a stage artifact | The artifact list in frontmatter should ONLY contain files that match the model's declared artifact paths for each stage |
| The agent rushes verification at stage 4-5 | Only test-stage gate is `pnpm test`; agent optimizes for that gate | Whole-repo `pnpm check` MUST pass at every src-touching stage, including test stage |
| The agent keeps patching environment problems | No retry cap; no escalation threshold | Retry cap per stage (3 max). On retry 4, auto-file a concern, mark BLOCKED, exit |
| Optimizes for cheapest gate that's green | Gates are not equivalent; agent converges on loosest definition | ALWAYS run the strictest applicable gate; for TypeScript, that's `pnpm tsgo` |
| Sub-agents don't inherit directives | Sub-agents are spawned by LLM with prompts the LLM writes | Don't rely on the LLM to remember; the harness should INJECT a prefix into every sub-agent prompt |
| Bad Done When boilerplate | Tasks were created by older agent version before model awareness existed | A migration pass — rewrite Done When items for every existing task based on its methodology model |

## What v10 P0 Actually Fixed (Honest)

v10 P0 work did:
- Delete dead legacy validators (infrastructure cleanup)
- Add tests for production path (safety net)
- Make cost-per-stage accurate (reporting)
- Systematic tsgo gating on src-touching stages (catches more errors — but AGENT STILL won't run it itself until `/stage-complete` fires)

v10 P0 work did NOT:
- Fix how the agent verifies its own work
- Cap retries
- Escalate environment problems
- Inject directives into sub-agents
- Clean up bad Done When items
- Prevent frontmatter pollution from incidental file touches

**The agent's behavior is unchanged after v10.** The pipeline around it is cleaner. That's it.

## What v11 Needs

P0 for agent behavior:
1. Retry cap per stage. Max 3 retries. Auto-escalate on 4th.
2. Frontmatter artifact list filter. Only files matching declared artifact paths go into frontmatter.
3. Gate strictness — always run tsgo + check + test on src-touching stages. No "derive from artifact field."
4. Budget cap per task. Kill and report if exceeded.
5. Done When migration pass. Rewrite every existing task's Done When for its methodology model.

P1:
6. Dry-run mode — catch what WOULD happen without spending money
7. Sub-agent prefix injection — hard-code behavioral rules into every sub-agent prompt
8. Retry observability — the report should surface retry counts per stage per task prominently, not buried in skill counts

## The Honest Summary

- Task-level completion: 5/5 (but misleading)
- Clean completion (zero manual intervention): 1/5
- Infrastructure bugs introduced: at least 3
- Agent bugs caught: at least 5 (rushes tsgo, frontmatter pollution, environment recursion, gate optimization, sub-agent compliance)
- Agent bugs reverted incorrectly: 2 (T085 polyfills, T086 fnm — both were correct fixes)
- Manual interventions post-run: 4 out of 5 runs
- Lessons documented: 1
- Actual agent behavior improvements: 0

## Relationships

- **COMPLEMENTS**: [[openarms-methodology-v10-v11|Source — OpenArms Methodology v10-v11]] — This is the agent-behavior counterpart; the methodology-v10 review was about the pipeline
- **PART_OF**: E014 (Methodology Enforcement Infrastructure)
- **INFORMS**: v11 design, which must focus on agent behavior not infrastructure

## Backlinks

[[openarms-methodology-v10-v11|Source — OpenArms Methodology v10-v11]]
[[E014 (Methodology Enforcement Infrastructure)]]
[[v11 design]]
