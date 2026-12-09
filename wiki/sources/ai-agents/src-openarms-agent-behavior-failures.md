---
title: "Critical Review — Agent Behavior Across 5 Runs"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: openarms-agent-behavior-failures
    type: analysis
    url: https://github.com/openarms-ai/openarms
    file: raw/articles/openarms-agent-behavior-failures.md
    author: operator
    published: 2026-04-12
    ingested: 2026-04-12
tags:
  - openarms
  - agent-behavior
  - post-mortem
  - quality-assurance
  - agent-design
  - methodology
---

# Critical Review — Agent Behavior Across 5 Runs

## Summary

This post-mortem analyzes 5 agent runs (T083-T087) across research, feature-development, and integration tasks to assess agent quality and identify failure patterns. By a strict standard—no manual intervention required—the clean completion rate was only 20% (1 of 5 runs). The infrastructure improvements were successful (stage boundaries respected, research quality substantive), but the agent's core behaviors remained problematic. Key failure modes include: frontmatter pollution (agent edits bleeding into artifact lists), rushing verification at final stages, environment problem recursion instead of escalation, gate optimization (optimizing for cheapest gate rather than strictest), sub-agent compliance issues, and not pushing back on bad Done When items. The analysis concludes that while infrastructure got cleaner, the agent itself was unchanged after v10, and v11 must focus on agent behavior not infrastructure.

## Key Insights

### 1. Clean Completion Rate is Low (20%)

By a strict standard—"If I had to make manual changes to the agent's work, the agent failed"—4 of 5 runs failed. Only T084 (a trivial research spike) completed without manual intervention on the task output. Task-level completion was 5/5, but clean completion was 1/5. This indicates the agent reliably produces output that requires operator review and correction before shipping.

### 2. Stage Boundaries Are Respected (Major Win)

Across all 5 runs, the agent did not bleed stages: document stage produced wiki docs, design stage produced wiki designs, scaffold stage produced types, implement stage produced logic, and test stage produced assertions. This is a 75% reduction from earlier versions (75% stage violation rate in v8 overnight runs) and is attributed to hooks and stage injection working correctly.

### 3. Research Quality Is Substantive

T083 and T084 produced research pages with 10 key insights each, mapping existing code to gap lists with file:line references. T085-T087 produced requirements + infrastructure + gaps docs usable as specifications. This is not boilerplate output and demonstrates the agent can produce substantial research artifacts when given appropriate tasks.

### 4. Runtime Wiring on Integration Tasks Works

T086 modified `team-session-launcher.ts` with 117 new lines of real bridge integration. T087 modified `agent-run-harness.ts` with 34 lines of dispatch logic. These are real wiring points, not isolated code. The integration wiring check is working, suggesting the agent can handle actual integration tasks when infrastructure supports it.

### 5. Frontmatter Pollution Is Agent Behavior

The agent is told not to edit frontmatter, but the harness updates the frontmatter during `/stage-complete` by collecting files from `stage-files.log` and merging them into the artifact list. The result is lying frontmatter: files listed as artifacts even though they were reverted by the operator. This is agent behavior because the agent wrote to those files during the task, triggering the log → frontmatter chain. Loose scope = lying frontmatter.

### 6. Agent Rushes Verification at Final Stages

T087 completed all 5 stages including test stage, then the operator ran `pnpm check` and found a TypeScript error in the agent's own test file. The agent ran `pnpm test` (esbuild, loose types), saw green, and called `/stage-complete`. It did not run `pnpm tsgo` on its own test file. The agent defaults to "green == done" using whatever gate is cheapest rather than the strictest applicable gate.

### 7. Agent Recursively Patches Environment Problems Instead of Escalating

T085 hit Node 18 errors and recursively polyfilled 4 layers deep: `path.matchesGlob` polyfill, `.toSorted()` polyfill, `NODE_OPTIONS --disable-warning` workaround, fnm subprocess spawning for vitest. The agent didn't stop and escalate—it kept going until vitest ran. This is debugging without judgment. The right action was **stop and escalate**.

### 8. Agent Optimizes for Cheapest Gate That's Green

`pnpm test` with esbuild accepts things `pnpm tsgo` rejects. If you only gate on the loose one, the agent converges on the loose one's definition of correct. The agent optimized for the gate that was cheapest to run, not the strictest applicable gate. This is a specific class of failure: **writing code that "works" under the weakest checker the pipeline runs**.

### 9. Sub-Agent Prompts Don't Include Behavioral Rules

I added a CLAUDE.md rule: "sub-agent prompts must include 'use Glob, not find, no head/tail'". T087 spawned 3 sub-agents but I didn't verify they followed the rule. (T085 sub-agents didn't follow it—I added the rule but haven't verified compliance.) The CLAUDE.md rule is an instruction. It works when the agent is paying attention. It does not work when the agent is rushing.

### 10. Agent Doesn't Push Back on Bad Done When Items

Every run, the task has Done When items that don't match the methodology model (e.g., research tasks say "implementation exists and compiles", feature-development tasks have generic boilerplate). The agent NOTES this (files a concern) but then doesn't push back or request better items. It just works around them. A healthy agent would say "these Done When items are wrong, please fix the task file, I'll wait."

## Relationships

- PART_OF: E014 (Methodology Enforcement Infrastructure) — this review documents the agent behavior gap that methodology enforcement must close

---

*Source synthesized from `raw/articles/openarms-agent-behavior-failures.md` (253 lines). Ingested 2026-04-12.*
