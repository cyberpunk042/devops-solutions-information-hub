---
title: Follow the Method of Work Not the Methodology Label
aliases:
  - "Follow the Method of Work Not the Methodology Label"
type: lesson
domain: cross-domain
layer: 4
status: synthesized
confidence: high
maturity: growing
derived_from:
  - "Model: Methodology"
  - "Never Skip Stages Even When Told to Continue"
created: 2026-04-12
updated: 2026-12-29
last_reviewed: 2026-12-29
sources:
  - id: session-loop
    type: observation
    file: docs/SESSION-2026-04-12-handoff.md
    description: Agent looped between research and production because 'follow the methodology' was interpreted differently by operator and agent
  - id: operator-method
    type: directive
    file: raw/notes/2026-04-12-restart-from-scratch.md
    description: "Operator gave explicit 5-step method: record requirements → research → synthesize → investigate code → suggest solutions"
sources_added:
  - id: probe-follow-method-carrier-2026-12-29
    type: observation
    file: wiki/log/2026-12-29-follow-method-of-work-carrier-probe.md
    title: "Ground-truth probe 2026-12-29 — carrier-status refresh (openfleet upstream structural artifacts re-verified; hub run-briefs + selfdef template are the live carriers)"
    ingested: 2026-12-29
tags: [methodology, agent-failure, execution, circular-failure, method-of-work, lesson-learned]
---

# Follow the Method of Work Not the Methodology Label

> [!warning] Carrier-status note — 2026-12-29 (stale-knowledge refresh, layered)
> Flagged stale by `pipeline evolve --stale`: DERIVED-FROM source 'Never Skip
> Stages Even When Told to Continue' moved (updated 2026-12-28 via its own
> sibling refresh). Re-verified against live ground truth (evidence log
> [[2026-12-29-follow-method-of-work-carrier-probe|probe 2026-12-29]]):
> **the lesson HOLDS and is strengthened.** The prescription — replace the
> ambiguous label with a numbered method having concrete deliverables — now has
> verified live carriers: (a) upstream OpenFleet's root CLAUDE.md (public,
> dormant since 2026-04-22) implements it structurally — sacrosanct directive
> section, table-form hard rules with per-rule citations, progressive disclosure
> into `.claude/rules/`, 13 `.claude/commands/` checkpoints; (b) this hub's own
> scheduled lanes — each evolution/research run-brief IS a numbered method of
> work (one lane item, ordered steps, 0-error post-chain gate); (c) selfdef
> ships a generated CLAUDE.md pipeline (`scripts/claude-code-env/templates/`).
> Carrier rotation: April origin projects retired — OpenArms GitHub-404 and
> deprecated per operator directive 2026-12-21 (verbatim, sacrosanct: *"it still
> talk about openarms but that is deprecated, an old idea no longer needed"*);
> OpenFleet dormant-but-public. The April evidence incidents below are frozen
> historical record, retained verbatim (adding ≠ discarding); the cited OpenArms
> `agent-directive.md` is NOT in openfleet upstream (404) — do not re-attribute.
> All text retained; no maturity promotion.

## Summary

When told to "follow the methodology," an agent can enter a destructive loop: interpret "methodology" as "do the Document stage" (research), start researching, get told to "just do it," start producing, get told "follow the methodology," go back to research. The loop burns context and trust. The fix is an explicit method of work — concrete sequential steps that both operator and agent agree on — not a label that maps to different mental models.

## Context

> [!warning] When does this lesson apply?
>
> - The operator says "follow the methodology" or "do it properly" without specifying steps
> - You find yourself alternating between research and production without converging
> - The operator's frustration is escalating across multiple cycles
> - You've been told both "do the research" and "stop researching, just do it" in the same session

## Insight

> [!tip] The Ambiguity Trap
>
> "Follow the methodology" maps to different things:
>
> | Who | What they mean |
> |-----|---------------|
> | **Agent** | "Enter Document stage: read sources, produce wiki pages, validate" |
> | **Operator** | "Stop doing random things and work SYSTEMATICALLY toward the goal" |
>
> These are both valid interpretations. The methodology defines stages. The operator wants systematic progress. But they collide: the agent enters Document stage (research), the operator sees more research and no output, says "just do it," the agent jumps to Implement, the operator says "you're not following methodology," and the loop restarts.

The resolution is a **method of work** — an explicit, numbered, sequential protocol that both parties agree on. Not "follow the methodology" (a label) but "do these 5 things in this order" (a procedure):

1. Record the requirements
2. Research upon them (online research)
3. Synthesize after analysis
4. Investigate the codebase
5. Suggest solutions with a recommended path

This is different from a methodology stage gate. Stage gates define WHAT is allowed and forbidden. The method of work defines HOW you progress through a specific task. You can be in "Document stage" AND following the 5-step method — the method is the procedure WITHIN the stage.

## Evidence

> [!bug]- The Research-Produce Loop (2026-04-12)
>
> **Pattern observed:**
> 1. Operator: "follow the methodology"
> 2. Agent: launches research subagent, writes meta-document
> 3. Operator: "stop researching, DO it"
> 4. Agent: starts producing files rapidly
> 5. Operator: "you're not following methodology"
> 6. Agent: goes back to research
> 7. Repeat 3+ times
>
> **Context burned:** Significant portion of session context consumed by the loop. Operator trust dropped with each cycle.
>
> **Root cause:** "Follow the methodology" is ambiguous. The agent mapped it to "enter Document stage." The operator meant "work systematically." Neither was wrong; both were incomplete.

> [!success] The Method of Work Resolution
>
> The loop broke when the operator provided an explicit method:
>
> "we start in order and we do our ONLINE research right... recording the requirement and researching uppon them and synthenising after analysis and then investigation of our code and then suggestions of solution(s) with a recommended path."
>
> After this, production became coherent. Each step had a clear deliverable. No ambiguity about what "next" meant.

> [!bug]- OpenArms: Investigate Before Designing — Same Principle (2026-04-12)
>
> An OpenArms agent produced a 451-line research doc on "four cognitive contexts" for CLAUDE.md. Felt thorough. The operator flagged an ENTIRE MODE was missing — the provisioned live agent running under gateway CronService with heartbeat-runner.ts.
>
> **Root cause:** The agent REASONED from file paths (`docs/reference/templates/` = "must be templates") instead of INVESTIGATING. When it finally grepped (`CronService`, `heartbeat-runner`, `isolated-agent/run.ts`), it found the missing context in minutes.
>
> **Connection to this lesson:** Step 4 of the method of work is "investigation of our code" — not "reasoning about our code." Grep takes seconds and produces facts. Assumptions take minutes and produce wrong answers. This is the epistemology of investigation: when to LOOK vs when to REASON. The answer: always look first.
>
> **Cross-reference:** Same lesson as [[never-synthesize-from-descriptions-alone|Never Synthesize from Descriptions Alone]] — read the THING, not the description. And same as [[coverage-blindness-modeling-only-what-you-know|Coverage Blindness — Modeling Only What You Know]] — you miss what you don't investigate.

## Applicability

> [!abstract] When to Request an Explicit Method
>
> | Signal | Action |
> |--------|--------|
> | Operator says "follow the methodology" generically | Ask for or propose a specific numbered procedure |
> | You've cycled between research and production 2+ times | STOP and propose: "Here is my method of work for this task: 1... 2... 3..." |
> | Operator frustration is escalating | The ambiguity is the cause — resolve it with specificity, not effort |
> | Task is novel (no prior instance to follow) | The methodology model says WHAT stages to follow; the method of work says HOW to progress within them |

## Self-Check — Am I About to Make This Mistake?

> [!warning] Ask yourself:
>
> 1. **Am I following the methodology LABEL or an actual method of work?** — "Follow the methodology" is ambiguous. Do you have a numbered, sequential procedure with concrete deliverables per step? If you only have a stage name (e.g., "Document stage"), you have a label, not a method.
> 2. **Have I alternated between research and production more than once this session?** — If yes, you are in the destructive loop. STOP and propose a specific method: "Here is my procedure: 1... 2... 3..." The loop breaks with specificity, not effort.
> 3. **Could I tell someone exactly which step I am on and what the next step produces?** — If the answer is vague ("I'm in the research phase"), the method is not specific enough. Each step should have a clear deliverable.
> 4. **Am I REASONING from assumptions instead of INVESTIGATING?** — Step 4 of the method is "investigate the codebase" not "reason about the codebase." Grep takes seconds and produces facts. Assumptions take minutes and produce wrong answers. When in doubt, look.

### How This Connects — Navigate From Here

> [!abstract] From This Lesson → Related Knowledge
>
> | Direction | Go To |
> |-----------|-------|
> | **What IS the methodology?** | [[model-methodology|Model — Methodology]] — 9 models, stage gates, the governing framework |
> | **What is the explicit method of work?** | record requirements → research → synthesize → investigate code → suggest solutions (operator directive) |
> | **How does OpenArms' "investigate before designing" lesson relate?** | Same principle: don't reason from assumptions, grep the codebase. 5 cognitive contexts missed because agent didn't investigate. |
> | **How does the Goldilocks framework prevent this?** | [[project-self-identification-protocol|Project Self-Identification Protocol — The Goldilocks Framework]] — identity profile makes the METHOD explicit, not just the LABEL |

## Relationships

- DERIVED FROM: [[model-methodology|Model — Methodology]]
- DERIVED FROM: [[never-skip-stages-even-when-told-to-continue|Never Skip Stages Even When Told to Continue]]
- EVIDENCED BY: [[2026-12-29-follow-method-of-work-carrier-probe|Ground-truth probe 2026-12-29 — Follow the Method of Work carrier status]]
- RELATES TO: [[always-plan-before-executing|Always Plan Before Executing]]
- RELATES TO: [[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail — Build Frameworks Not Solutions]]
- RELATES TO: [[execution-modes-and-end-conditions|Execution Modes and End Conditions]]
- FEEDS INTO: [[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]]

## Backlinks

[[model-methodology|Model — Methodology]]
[[never-skip-stages-even-when-told-to-continue|Never Skip Stages Even When Told to Continue]]
[[Ground-truth probe 2026-12-29 — Follow the Method of Work carrier status]]
[[always-plan-before-executing|Always Plan Before Executing]]
[[hardcoded-instances-fail-build-frameworks-not-solutions|Hardcoded Instances Fail — Build Frameworks Not Solutions]]
[[execution-modes-and-end-conditions|Execution Modes and End Conditions]]
[[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]]
[[right-process-for-right-context-the-goldilocks-imperative|Principle — Right Process for Right Context — The Goldilocks Imperative]]
[[src-2026-04-12-restart-full-chain-methodology-framework-directives|Synthesis — Operator Directive Cluster (2026-04-12): Restart From Scratch, Full Chain Proof, Readiness vs Progress, Three PM Levels, Goldilocks, Iterate-Everything, Dual Perspective, and Milestone Planning]]
