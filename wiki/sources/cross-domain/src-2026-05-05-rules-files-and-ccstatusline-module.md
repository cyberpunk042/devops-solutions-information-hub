---
title: "Synthesis — Operator Directive (2026-05-05): Rules Files Gap + ccstatusline Custom-Widget Module Sequenced Before Suricata/PolarProxy"
aliases:
  - "Synthesis — Rules Files and ccstatusline Module Directive"
  - "Operator Directive — Rules Files + ccstatusline Module (2026-05-05)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: operator-directive-2026-05-05-rules-and-ccstatusline
    type: directive
    file: raw/notes/2026-05-05-rules-files-and-ccstatusline-module-directive.md
    title: "Operator directive — 2026-05-05 — rules files at /root + ccstatusline custom-widget module"
    description: "Verbatim operator directive from the mid-readiness-loop: question whether /root/.claude/rules/ files were ported ('normally its part of the process'), observation that current /root state is scaffold + hooks + cross-project vision only, and a NEW backlog module — a simpler ccstatusline custom-widget module for a better Claude Code interface with profile-loadable widgets (selected-task, progress, stage) plus the 'obvious normal stuff' (context, context usage, billing usage, 5h windows, 7d, tokens). Ordering constraint: this module lands BEFORE M005 (Suricata/PolarProxy), but 'I am not saying do it now.' Plus the no-conflate guard and the six-step action plan for the readiness pass."
    ingested: 2026-05-05
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - rules-files
  - ccstatusline
  - module-ordering
  - claude-code-statusline
  - readiness-loop
  - source-synthesis
relationships:
  - verb: RELATES TO
    targets:
      - "[[scaffold-foundation-infrastructure-features|Scaffold → Foundation → Infrastructure → Features]]"
      - "[[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode: PM / Architect / Dual) with Mode-Aware /loop Cycles]]"
  - verb: FEEDS INTO
    targets:
      - "[[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys|Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys]]"
---

# Synthesis — Operator Directive (2026-05-05): Rules Files Gap + ccstatusline Module Before Suricata/PolarProxy

## Summary

This raw note logs a sacrosanct operator directive captured mid-readiness-loop on 2026-05-05. The operator asks a question, confirms an observation, adds a new module to the backlog with an explicit ordering constraint, and grants continuation permission — four moves in one directive:

> "have we done the rules files too ? normally its part of the process. what is there is propably only scafold files in /root. and the hooks an the cross project vision. we are also going to have a simpler module for ccstatusline custom widget so my claude code interface is better and we can even load different profile such as one that allow to see the selected-task, progress, stage and etc... + the obvious normal stuff I need such as context and context usage and billing usage, 5h windows, 7d + tokens and etc... I am not saying do it now. I am saying this is one of the modules and it will be before suricata and polarproxy. continue. if you need to update the loop now you can too."

**1. The rules-files question (flagged gap).** The operator asks whether `/root/.claude/rules/` files were done, noting "normally its part of the process" — the rules-file set is a standing part of the harness-readiness ritual, not an optional extra. His own observation narrows the gap: what exists at `/root` is "probably only scaffold files... and the hooks and the cross project vision." The note's action plan confirms the diagnosis: only `words-sacrosanct.md` had been ported to `/root/.claude/rules/`; the rest of the second-brain rules set was missing. The directive's framing treats this as a gap to close, not a complaint.

**2. The ccstatusline module (new backlog entry).** A "simpler module for ccstatusline custom widget" whose purpose is a better Claude Code interface. Two widget classes, in the operator's words:

- **Profile-loadable widgets** — the statusline can load different profiles showing e.g. selected-task, progress, stage — i.e. the interface surfaces the agent's current working state on demand.
- **"The obvious normal stuff"** — context, context usage, billing usage, 5h windows, 7d, tokens — the operational telemetry the operator already relies on.

**3. The ordering constraint.** "I am saying this is one of the modules and it will be before suricata and polarproxy." The module is sequenced BEFORE M005 (the first specialized-feature module, Suricata/PolarProxy) in the SFIF Features stream — but "I am not saying do it now" explicitly forbids implementing it in this iteration. It is a backlog placement + ordering decision, not a work order.

**4. Continuation permission.** "continue. if you need to update the loop now you can too" — the in-flight readiness work proceeds, and the loop definition may be updated to carry the new module.

The note's **no-conflate guard** is the interpretive discipline worth preserving: the directive is NOT a rejection of prior work, NOT a redirect away from "100% session work readiness"; it IS additive (a layered module + a flagged gap), and the ccstatusline item is a backlog entry, not an immediate implementation task.

## Key Insights

### 1. Module ordering is operator-territory, sequencing is recorded not negotiated

The operator pre-commits the relative order of two future modules (ccstatusline before Suricata/PolarProxy) without ordering their implementation. The synthesis-relevant fact is that the readiness backlog carries explicit ordering constraints authored by the operator; an agent that later "resequences for efficiency" would be overriding a sacrosanct placement decision. This is the same discipline the sovereign-os arc uses with its PR sequencing.

### 2. The statusline as a state-visibility surface, not cosmetics

The widget list (selected-task, progress, stage) makes the statusline a *working-state dashboard* — the operator wants the agent's current task and pipeline position visible in the interface at all times, profile-switchable. Combined with the billing/context telemetry ("obvious normal stuff"), the module's thesis is: the operator should never have to ask "what is the agent doing right now and what is it costing?" — the interface answers both continuously.

### 3. "Normally it's part of the process" — ritual completeness as a quality gate

The rules-files question encodes an expectation: harness readiness includes the full rules set at the target root, ported from the second brain. A scaffold-only `/root` is incomplete-by-default. This is the readiness-loop's completeness standard surfacing as a question — the operator checks that process steps were not skipped even when no single directive demanded them.

### 4. Verbatim-before-acting is why this note exists as a raw file

Per the hub's Hard Rule (log verbatim BEFORE acting), the note lands first with decomposition, action plan, and no-conflate guard — the same structure as the sibling 2026-05-05 directive notes (modes-are-for-doing-work, loop-cron-lifecycle, blockers-SRP). The decomposition ("operator's substance, not paraphrased") keeps interpretation visibly separate from the sacrosanct quote.

## Relationships

- **RELATES TO** [[scaffold-foundation-infrastructure-features|Scaffold → Foundation → Infrastructure → Features]] — the ccstatusline module's placement "before M005 in the SFIF Features stream" is the ordering pattern applied to a statusline widget module; the readiness work itself is the Scaffold/Foundation stages.
- **RELATES TO** [[agent-modes-three-mode-pattern-with-mode-aware-loop-cycles|Pattern — Agent Modes (Three-Mode: PM / Architect / Dual) with Mode-Aware /loop Cycles]] — the profile-loadable statusline widgets (selected-task / progress / stage) are the interface-layer counterpart to mode-aware cycle state; both surface the agent's working position.
- **FEEDS INTO** [[src-2026-05-05-modes-are-for-doing-work-not-just-cycle-surveys|Synthesis — Operator Directive (2026-05-05): Modes Are for DOING Work, Not Just Cycle Surveys]] — same day, same readiness arc: the modes directive defines what modes DO between cycles; this directive adds the interface module that makes that state visible and closes the rules-files readiness gap.

---

*Synthesized 2026-12-19 from `raw/notes/2026-05-05-rules-files-and-ccstatusline-module-directive.md` (62 lines), read in full. Source-synthesis only — no maturity promotion; lesson/pattern/decision promotion belongs to human review.*