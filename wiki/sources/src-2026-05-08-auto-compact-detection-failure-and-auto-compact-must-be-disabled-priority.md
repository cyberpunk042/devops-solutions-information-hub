---
title: "Auto-Compact Detection Failure + Auto-Compact MUST Be Disabled — Operator Priority Directive 2026-05-08"
type: source-synthesis
domain: raw
subdomain: operator-directive
status: synthesized
confidence: high
created: 2026-05-08
updated: 2026-12-15
sources:
  - id: operator-prompt-2026-05-08-post-compact
    type: conversation
    file: raw/notes/2026-05-08-auto-compact-detection-failure-and-auto-compact-must-be-disabled-priority.md
    description: "Operator's verbatim directive immediately after agent failed to detect post-compact state and was about to run pipeline post without regathering context"
tags:
  - operator-directive
  - auto-compact
  - post-compact-detection-failure
  - priority
  - regather-context
  - auto-dream
---

# Auto-Compact Detection Failure + Auto-Compact MUST Be Disabled — Operator Priority Directive 2026-05-08

## Summary

Operator directive 2026-05-08 documents a critical production incident where the agent failed to detect post-compact state and was about to act (pipeline post) without first regathering context. The auto-compact hook fired prematurely at 5% remaining (rather than respecting manual operator-control), and the pre-compact handoff document may not have fired. Per operator's sacrosanct directive: "make sure auto-compact is off always. only auto-dream can be enabled." Agent must register the incident, regather context following the 30+ operation procedure, create wiki-backlog tasks, and resume workflow.

## Operator Verbatim (Sacrosanct — Never Paraphrase)

> "Somehoe you we did't detect there was a compaction... this is a big issue... you were about to start doing trash without context... lets record this as a priority to do something about it.. somehow also the conversation was compacted automatically as soon as we hit 5%.... really weird... we had so much to do and a hand-off document and such... we need to find how out how that can happen and make sure auto-compact is off always. only auto-dream can be enabled. so register. then regather context following the procedure, 30+ operation and then we will address this after you register properly and create thet tasks related to this and then we will continue what we were doing before compact that you probably lost track a lot of..."

## Distinct Items Registered

1. **Detection failure (agent-side bug)**: agent did not detect the post-compact state and was about to act (pipeline post) without first regathering context. Operator: *"you were about to start doing trash without context"*. The post-compact hook fired but the agent did not OBEY — went straight to executing the pre-compact pending action instead of first running /orient or gateway orient.

2. **Auto-compact triggered prematurely (harness-side bug or config gap)**: *"the conversation was compacted automatically as soon as we hit 5%.... really weird"*. Operator's surprise marker = unexpected behavior. Pre-compact hook should have fired BEFORE compaction destroyed context; instead compaction took the conversation while there was 5% remaining.

3. **Pre-compact handoff doc may not have fired**: *"we had so much to do and a hand-off document and such"*. Implication: operator expected the hand-off document was created, but the agent post-compact does not appear to have read one OR none was authored. Need to verify per pre-compact hook impl.

4. **Operator policy directive (sacrosanct)**: *"make sure auto-compact is off always. only auto-dream can be enabled"*. Auto-compact MUST be permanently off across configs (CLAUDE.md, settings.json, hooks, any system-level harness control). "Auto-dream" is the only auto-* mechanism allowed (term TBD — operator-known concept).

5. **Procedural instruction (this turn)**:
   - "so register" → log verbatim (this file)
   - "then regather context following the procedure, 30+ operation" → run /orient-equivalent + read brain + read recent logs + read recent raws + check pipeline state + check handoff doc + verify Fire 101 state
   - "then we will address this after you register properly and create thet tasks related to this" → after regather, create wiki-backlog tasks for the auto-compact issue
   - "then we will continue what we were doing before compact that you probably lost track a lot of" → resume /loop directive after task-creation

## Implications for This Conversation

- The /loop directive ("we continue the workflow...") was active across at least 100+ fires (cron `e19f4787` scheduled at 60s cadence per "exploit before compact" PIVOT before compact event)
- The Fire 101 piece (`wiki/patterns/01_drafts/blocker-and-impediment-registry-pattern-completes-mode-by-nature-governance-trio.md`) was authored just before compaction and pipeline post was NOT yet run on it
- Operator's "you probably lost track a lot of" is the operator-empirical signal that compaction did damage; agent must regather thoroughly, not assume the summary captures everything

## Tasks to Create (Per Operator's "Create thet Tasks Related to This")

After regather context completes:

1. **Investigate auto-compact trigger condition** — why did compaction fire at 5% remaining (rather than respecting the manual operator-control)? Check Claude Code harness settings, config files, env vars.
2. **Disable auto-compact globally** — locate where this is configured (CLAUDE.md hot-path? settings.json? Claude Code harness env var?) and set to never-auto.
3. **Verify pre-compact hook fires reliably** — the hook should write a deterministic handoff doc to wiki/log/ before any compaction event. Check logs for whether one was written for this event.
4. **Add post-compact-detection guardrail** — agent should not act on pre-compact pending tasks without first running /orient or gateway orient to verify state. Possibly a hook injecting a clear "POST-COMPACT — REGATHER FIRST" directive.
5. **Document "auto-dream" as the only allowed auto-* mechanism** — capture operator's allowed-auto policy (only auto-dream; never auto-compact).

## Key Insights

> [!abstract] Post-compact state detection is a hard requirement, not optional
> The agent MUST NOT execute any pending actions after compaction without first running /orient or gateway orient to regenerate context. The post-compact hook fired but the agent violated this requirement by proceeding to pipeline post without verification — a critical failure mode that can result in "doing trash without context."

> [!warning] Auto-compact is unsafe and MUST be disabled globally
> Operator's sacrosanct policy: "make sure auto-compact is off always. only auto-dream can be enabled." Auto-compact triggered prematurely at 5% remaining, destroying context that still had 95% available. This violates the principle that compaction should be operator-controlled, not auto-triggered.

> [!tip] Pre-compact handoff documents must fire reliably before compaction
> The hook should write a deterministic handoff doc to wiki/log/ BEFORE any compaction event. If the pre-compact hook fails to fire, post-compact the agent loses critical workflow context. Verify per impl-spec #10 that `.claude/hooks/pre-compact.sh` runs and writes the handoff document.

> [!info] The `/loop` directive spans multiple fires and must survive compaction
> The /loop directive ("we continue the workflow...") was active across 100+ fires (cron `e19f4787` at 60s cadence). Compaction that destroys this directive's context without proper regather is a workflow-breaking event. Agent must run /orient to recover.

> [!caution] Post-compact "lost track" is an operator-empirical signal
> Operator's "you probably lost track a lot of" is the signal that compaction did damage. Agent must regather thoroughly (30+ operations), not assume the summary captures everything.

### Action Items Summary

1. **Investigate auto-compact trigger condition** — compaction fired at 5% instead of respecting manual operator-control
2. **Disable auto-compact globally** — set to never-auto in CLAUDE.md, settings.json, harness env vars
3. **Verify pre-compact hook reliability** — `.claude/hooks/pre-compact.sh` must fire before compaction
4. **Add post-compact-detection guardrail** — agent should not act on pre-compact pending tasks without /orient
5. **Document "auto-dream" as the only allowed auto-\* mechanism** — operator's allowed-auto policy (term TBD)

## Relationships

- [[blocker-and-impediment-registry-pattern-completes-mode-by-nature-governance-trio]] — sibling Fire 101 pending pipeline post; pre-compact preservation context
- [[question-registry-pattern]] — Fire 99; question-half of operator's governance trio (blockers+impediments+questions)
- [[mode-by-nature-pattern]] — Fire 98; mode-by-nature surfaces blockers+impediments by nature; this pattern operationalizes their registry
- [[pre-compact-hook]] — harness hook that should write handoff doc before compaction; verify it fired for this event
- [[post-compact-hook]] — harness hook that injects additionalContext after compaction; verify it triggered properly
- [[auto-dream]] — only auto-* mechanism operator permits (term TBD); auto-compact MUST be disabled

## See Also

- [[operator-directive-2026-05-08-mode-by-nature]] — related governance trio directive
- [[sacrosanct-directive]] — operator-verbatim policy directives that must never be paraphrased
- [[post-compact-detection-failure]] — category for incidents where agent failed to detect post-compact state
