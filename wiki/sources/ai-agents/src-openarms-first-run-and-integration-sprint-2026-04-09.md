---
title: "Synthesis — OpenArms First Agent Run Findings and Integration Sprint Learnings (2026-04-09): The Commit/Push Gap and the Birth of the Bridge Module Pattern"
aliases:
  - "Synthesis — OpenArms First Agent Run Findings"
  - "Synthesis — OpenArms Integration Sprint Learnings"
  - "OpenArms Day-One Operational Learnings — First Run + Integration Sprint"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: openarms-first-agent-run-findings
    type: article
    file: raw/articles/openarms-first-agent-run-findings.md
    title: "First Agent Run Findings (2026-04-09)"
    description: "Log of the first successful `openarms agent run` (task T012): what worked (directive/methodology reading, stage protocol adherence, quality output, frontmatter updates, stream-json monitoring) and six failures with fixes — no commit after work, no push/notification, no branch strategy, OAuth→API-key auth bridging, missing IDENTITY.md/USER.md templates, stream-json requiring --verbose. Spawned backlog tasks T013-T015."
    author: openarms operator
    ingested: 2026-04-09
  - id: openarms-integration-sprint-learnings
    type: article
    file: raw/articles/openarms-integration-sprint-learnings.md
    title: "Integration Sprint Learnings (2026-04-09)"
    description: "Post-sprint log after discovering 2,073 orphaned lines of production code: three P0 integration tasks (T039-T041) wiring network rules, cost tracking, and hook events into the runtime. Validates specific Done When items, documents the agent-invented bridge/adapter module pattern, compares integration vs standalone task cost/value, and lists compliance-checker and cost-attribution improvements."
    author: openarms operator
    ingested: 2026-04-09
tags:
  - openarms
  - agent-operations
  - first-run
  - integration-sprint
  - bridge-module-pattern
  - done-when
  - compliance-checker
  - cost-analysis
  - orphaned-code
  - source-synthesis
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-openarms-methodology-evolution-2026-04-09|Synthesis — OpenArms Methodology Evolution 2026-04-09]]"
      - "[[src-openarms-methodology-scan|Synthesis — OpenArms Methodology Scan]]"
  - verb: EVIDENCES
    targets:
      - "[[observe-fix-verify-loop|Observe-Fix-Verify Loop]]"
  - verb: FEEDS INTO
    targets:
      - "[[agent-failure-taxonomy-seven-classes-of-behavioral-failure|Agent Failure Taxonomy — Seven Classes of Behavioral Failure]]"
---

# Synthesis — OpenArms First Agent Run Findings and Integration Sprint Learnings (2026-04-09)

## Summary

These two 2026-04-09 logs are the granular companion evidence to the [[src-openarms-methodology-evolution-2026-04-09|Methodology Evolution]] day-one retrospective: one records the **first successful autonomous agent run** (T012) and the other the **first integration sprint** (T039-T041) that followed the discovery of 2,073 orphaned production lines. Together they show the full arc from "the agent did the work but left it uncommitted, unpushed, and unnotified" to "the work was wired into the runtime through thin bridge modules, at lower cost per task, with far more product value" — and they produced the two durable structural artifacts of early OpenArms: the **commit/push/notification directive chain** (backlog tasks T013-T015) and the **bridge module pattern** (documented into the methodology as the preferred integration approach in v6).

## Reference Card

> [!info] Reference Card
>
> | Attribute | Value |
> |-----------|-------|
> | Sources | Two operational logs, both 2026-04-09 (72 + 88 lines) |
> | First run | T012 — first successful `openarms agent run`; correct work, zero git hygiene |
> | First-run fixes applied in-session | auth bridge script, `claude --print` subprocess spawn, base workspace templates, auto `--verbose` for stream-json |
> | First-run tasks created | T013 (enforce commit+push), T014 (branch-per-session), T015 (completion notification) |
> | Sprint trigger | 2,073 lines of production code imported by nothing (Bug 6 of the day-one retrospective) |
> | Sprint tasks | T039-T041 (network rules, cost tracking, hook events → runtime) |
> | Sprint cost | $11.77 for 3 tasks (~$4/task) vs ~$16 for 3 standalone module tasks |
> | Sprint outcome | 3 runtime files modified; 3 bridge modules + 3 tests created; orphaning eliminated |

## Key Insights

### First run (T012): correct execution, missing close-out

What worked: the agent read `agent-directive.md` and `methodology.yaml` correctly, picked T012 from the backlog, honored the document-stage protocol (read code → wiki page, no implementation code), produced a quality output (`network-rules.md` with scope levels, examples, gap analysis), quoted the operator directive verbatim, marked the task done in frontmatter, updated the backlog index, and ran with monitorable stream-json logs. What failed was everything *after* the artifacts: **no commit** (the directive mentioned committing only in stage transitions, not in the work loop), **no push, no notification** (in a real 8h session you'd return to finished-but-unpushed work), and **no branch strategy** (the agent worked directly on main). The fix list became backlog tasks T013-T015 and directive edits — the day-one origin of "the commit is the backup" and of completion-notification discipline.

Two environment findings were fixed in-session rather than deferred: (1) the embedded runtime's direct API calls were treated as third-party, so `agent-run.ts` now spawns `claude --print --dangerously-skip-permissions` instead of calling `agentCommand()`, with a `setup-solo-agent.sh` bridging Claude OAuth → `ANTHROPIC_API_KEY`; (2) Claude CLI requires `--verbose` whenever `--output-format stream-json` is set, so the harness auto-detects and adds it. Base `IDENTITY.md`/`USER.md` templates (only `.dev` variants existed) were also created to unblock workspace bootstrap.

### Integration sprint (T039-T041): specific Done When items force real integration

The sprint's headline validation: when a Done When item names the exact runtime file ("`src/infra/net/fetch-guard.ts` imports and calls `evaluateHostAccess()`"), the agent modifies that exact file — "vague items get checked off reflexively." This is the same counter-evidence later generalized in the [[src-openarms-all-distilled-lessons|E016 distilled lessons]] (specific Done When items achieved 100% clean completion vs ~20-33% for generic ones), and it is the empirical seed of the sprint's methodology proposal: **every `task`-type Done When should name at least one integration point**, enforced at task-creation time.

### The bridge module pattern — good architecture the agent invented unprompted

Instead of making massive edits to existing files, the agent created thin adapter modules: `network-rules-bridge.ts` (resolver → fetch-guard), `agent-run-cost.ts` (cost accumulator → agent-run), `agent-run-hooks.ts` (hook events → agent-run). Minimal diff to core files, clean separation. The log explicitly proposes documenting this as the methodology's preferred integration approach: create a thin bridge, import it from the consumer, keep the core module unchanged. This became methodology v6's "bridge module pattern" entry — an instance of the harness's recurring finding that agent-invented good practice should be captured into the methodology, not just tolerated.

### Cost and value: integration is cheaper AND more valuable

| Metric | Standalone (T023-T025) | Integration (T039-T041) |
|---|---|---|
| Duration | ~50 min | 37 min |
| Cost | ~$16 | $11.77 |
| Commits / tests | 12 / 83+ | 9 / 53 |
| Runtime files modified | 0 | 3 |
| Product value | None (orphaned) | High (features work) |

Integration tasks produced far more product value per dollar than standalone module tasks — the second data point (after T116 vs T117 right-sizing) feeding the [[agent-execution-cost-optimization-stack|Agent Execution Cost Optimization Stack]] pattern, and the direct antecedent of the later multi-task cost-growth lesson.

### Compliance tooling needs integration-task awareness

Three checker defects surfaced, all specific to integration tasks modifying pre-existing files: (1) the `scaffold_business_logic` detector flags `.map()/.trim()/.split()` in *edited* files that already contained those patterns — it should only flag NEW files; (2) `implement_modified_tests` false-positives because frontmatter-edit stage-transition detection is offset from actual file modification times — fix by tracking transitions via commit messages or adding a tolerance window; (3) per-stage costs sum to >100% because pre-stage research is unattributed and sub-agent costs land on the wrong stage — proposed fix is a "research" pseudo-stage plus separate sub-agent attribution. All three became open issues in the [[src-openarms-methodology-evolution-2026-04-09|evolution log]] and resurface in later cost-accuracy work.

## Deep Analysis

Read as a pair, the two logs bracket the day-one arc. The first-run log shows the agent's *instruction-following* was good and its *close-out discipline* was absent — a failure of specification (the directive mentioned commit only in stage transitions), not of capability, and the fix (explicit work-loop steps 7, 11, 12 in the 14-step loop later captured in the [[src-openarms-methodology-scan|Methodology Scan]]) is structural rather than exhortative. The sprint log shows the mirror image: with specific, file-naming Done When items, the agent not only complied but produced architecture the operator then codified. Both logs are instances of the project's meta-finding — **the gap between what an agent did and what the system needed was always a specification gap, and every durable fix was a schema/directive/gate change** — which the later [[src-openarms-all-distilled-lessons|distilled lessons]] and [[src-openarms-v10-enforcement|v10 enforcement]] evidence would confirm at scale (~25% instruction compliance vs ~100% infrastructure enforcement).

## Relationships

- COMPLEMENTS → [[src-openarms-methodology-evolution-2026-04-09|OpenArms Methodology Evolution 2026-04-09]] — the same day, same bugs: that log is the retrospective of 7 bugs and v1→v6; these two logs are the raw operational records behind its first-run and Bug 6 (orphaned implementation) chapters.
- COMPLEMENTS → [[src-openarms-methodology-scan|OpenArms Methodology Scan]] — the scan describes the post-fix methodology (14-step work loop including commit/push/notify steps); this pair documents the pre-fix state that necessitated those steps.
- EVIDENCES → [[observe-fix-verify-loop|Observe-Fix-Verify Loop]] — the sprint's Done When specificity and checker fixes are early OFV instances on the methodology itself.
- FEEDS INTO → [[agent-failure-taxonomy-seven-classes-of-behavioral-failure|Agent Failure Taxonomy]] — "didn't commit/push/notify" is an early instance of the completion-discipline failure class; the bridge pattern is the counter-example of correct agent-invented behavior.
- RELATES TO → [[src-openarms-all-distilled-lessons|OpenArms All Distilled Lessons]] — the sprint's $11.77-vs-$16 comparison and "specific Done When items" finding are cited there as cross-cutting lessons.