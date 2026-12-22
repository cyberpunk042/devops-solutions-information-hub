---
title: "Synthesis — Pre-Compact Imminent (2026-05-08): Operator Validate-Adjust Directive on Auto-Compact / Auto-Dream / the Custom /finish-smoothly Variant and the Post-Compact Regather Procedure"
aliases:
  - "Synthesis — Pre-Compact Imminent Validate-Adjust Directive (2026-05-08)"
  - "Pre-Compact Imminent Directive — Auto-Compact + Auto-Dream Validation"
  - "Custom /finish-smoothly Directive (2026-05-08)"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-21
updated: 2026-12-21
sources:
  - id: 2026-05-08-pre-compact-imminent-validate-adjust-directive
    type: note
    note_type: directive
    title: "Pre-Compact Imminent — Operator Validate-Adjust Auto-Compact / Auto-Dream / Finish-Smoothly Directive"
    author: Operator (sacrosanct verbatim)
    file: raw/notes/2026-05-08-pre-compact-imminent-validate-adjust-auto-compact-auto-dream-finish-smoothly-directive.md
    description: "Operator verbatim directive captured at ~5% context-window remaining: asks whether auto-compact was properly disabled and auto-dream enabled (both NO — spec authored, implementation pending), proposes a custom /finish-smoothly variant adapted to the pre-compact situation (<10k tokens trigger, continue-till-compact, post-compact handoff read + per-project knowledge regather), and orders validation/adjustment of the whole pre-compact machinery immediately."
    ingested: 2026-05-08
tags:
  - operator-directive
  - sacrosanct-verbatim
  - pre-compact-imminent
  - auto-compact-validate
  - auto-dream-validate
  - finish-smoothly-custom
  - regather-process
  - handoff-procedure
  - context-window
  - claude-code
  - second-brain
  - source-synthesis
relationships:
  - verb: INFORMS
    targets:
      - "/finish-smoothly Custom Idempotent — Pre-Compact Handoff with Existing-Doc Detection"
      - "PRE-COMPACT HANDOFF MANUAL — Imminent Compaction State Snapshot 2026-05-08"
      - "Auto-Compact Disable Implementation-Spec — Prevention Layer for Impl-Spec #10 Defense-in-Depth"
  - verb: RELATES TO
    targets:
      - "Synthesis — Auto-Compact Detection Failure + Auto-Compact Must Be Disabled (2026-05-08): The First Incident of the Priority Arc"
      - "Synthesis — Second Auto-Compact Incident at >4% Remaining: Bug-Investigation Directive (2026-05-08)"
---

# Synthesis — Pre-Compact Imminent: Validate-Adjust Auto-Compact / Auto-Dream / Finish-Smoothly (2026-05-08)

> [!info] Source reference card
>
> | Attribute | Value |
> |-----------|-------|
> | Type | Operator directive captured verbatim (sacrosanct), mid-session |
> | Date | 2026-05-08, at ~5% context-window remaining |
> | Raw source | `raw/notes/2026-05-08-pre-compact-imminent-validate-adjust-auto-compact-auto-dream-finish-smoothly-directive.md` (read in full) |
> | Distinct items registered | Four — two validation questions + one proposal + one immediate-action order |
> | Validation answers | Auto-compact NOT disabled; auto-dream NOT enabled (both pending implementation) |
> | Provenance note | A prior source-synthesis of this note existed at the same path (domain: automation) until it was deleted in the 2026-12-18 bulk reorganization (commit 2caee80); this page restores it, deepened, alongside the sibling 2026-05-08 auto-compact syntheses |

## Summary

This raw note captures a sacrosanct verbatim operator directive issued on 2026-05-08 with roughly 5% of the context window remaining — the "pre-compact imminent" state in which compaction is about to fire and everything not on disk is at risk. The directive does three things at once. First, it asks two validation questions about the pre-compact machinery: *"was the auto-compact properly disabled and the auto-dream enabled?"* — the note's own honest answers are NO to both (the Fire 107 disable spec was authored but tasks #25–#26 were pending implementation, and the Q1 auto-dream definition was still a BLOCKER with task #29 pending, so nothing was actually enabled; the harness default was still operative). Second, it proposes a **custom `/finish-smoothly` variant** adapted to the situation: trigger when <10k tokens remain, keep continuing productive work until compaction actually fires, and — critically — on the post-compact side, read the handoff doc **and** run the full regather process covering not just the task-at-end but *"the general needed knowledge per-project before starting working or doing anything."* Third, it orders immediate validation/adjustment of the whole apparatus at the 5% mark (*"righ now would be a good time to valide / adjust all this we are readhing the 5%"*). The note closes with the implications for the then-active conversation: with no PreCompact hook wired at /opt, the handoff had to be authored MANUALLY per the Fire 105 + Fire 157 specs (the 11-section handoff design), and the post-compact agent would recover via the wired `/opt` post-compact.sh + post-orient.sh hooks plus this raw note. This directive is the upstream ask that the `/finish-smoothly` idempotent pattern later operationalized, and it sits inside the same 2026-05-08 priority arc as the auto-compact detection-failure directive (first incident) and the second-incident bug-investigation directive.

## Key Insights

1. **The directive is a status-check first, a build-order second.** The operator's frame is "validate / adjust" — a YES/NO audit of what the pre-compact machinery actually does versus what it was specced to do. The note's most valuable payload is the honest register of the gap: specs authored (Fire 107 disable spec, Fire 105/157 handoff specs) but implementation pending (tasks #25, #26, #29), with the harness default still live. That gap register — declared-but-not-built — is the same "declarations are aspirational until infrastructure verifies them" pattern the vault later generalized.

2. **The custom `/finish-smoothly` variant inverts the stop signal.** The base command forces a knowledge-extraction pass and handoff; the custom variant adds the rule that a landed handoff is NOT a stop signal — the agent keeps working until compaction fires, and idempotency (not duplication) is what prevents double handoff docs. The pattern page `finish-smoothly-custom-idempotent-pre-compact-handoff-with-existing-doc-detection.md` is the direct downstream operationalization of this proposal (detect existing recent handoff → skip or refresh → continue-till-compact → drop sentinel for the PreToolUse blocker).

3. **The post-compact regather is project-knowledge-wide, not task-scoped.** The operator's phrase is the load-bearing one: *"not only the task at end but the general needed knowledge per-project before starting working or doing anything."* The note enumerates the recovery procedure the post-compact agent must run: read the handoff doc, then regather per-project general knowledge (brain files, rules, recent directives, recent session logs) before any work begins — the deterministic-chain answer to "compaction amnesia."

4. **Trigger threshold is explicit and numeric.** "<10k token left of window" is the operator-stated trigger for the custom variant (alongside operator-explicit invocation and the PreCompact-hook auto path). Combined with the sibling arc's empirical finding of an effective window of ~964k of a nominal 1M, the threshold discipline is the practical defense against a premature compact catching the agent mid-task.

5. **Sacrosanct-verbatim discipline in action.** The note preserves the operator's message verbatim, never paraphrased, and separates the verbatim payload from the note's own parsed items ("Distinct items", "Implications", "Action required") — the standard capture shape for operator directives in this vault.

## Deep Analysis

### Position in the 2026-05-08 auto-compact arc

Three raw directive notes from 2026-05-08 form one arc, and this directive is the pivot. The first incident (auto-compact detection failure — the agent was about to run a pipeline post without regathering context) established the priority rule "auto-compact is off always, only auto-dream can be enabled." This directive then asks, at the very threshold where compaction is imminent, whether that rule has actually been IMPLEMENTED — and the honest answer (no) is what makes the note more than a repeat: it registers the spec-vs-implementation gap at the moment of maximum risk. The second incident (premature compact at >4% remaining, plus the unauthorized-handoff-doc Episode A) followed the same day and carried the empirical 964k-vs-1M evidence. Read together, the three notes are the vault's clearest documentation of why process enforcement needs infrastructure (hooks, sentinels, deterministic chains) rather than more declared intentions.

### From directive to pattern

The directive's proposal was minimal — a custom variant that triggers late, continues till compact, and regathers broadly after. The pattern page built from it added the three idempotency mechanisms (detection check → refresh-or-skip judgment → continue-till-compact), the pseudocode, and the sentinel handoff to the PreToolUse blocker draft (Fire 158). The provenance chain is clean: raw note (operator's words) → pattern draft (agent-authored, flagged as such, operator may revise/promote/replace) → hooks specs (Fire 105/157/158). No maturity promotion is claimed here; the pattern remains a draft pending operator review.

### What "validate" cost

A subtle cost the note surfaces: at 5% remaining, the validation itself consumes the window it is trying to protect. The note's response was the right one under the constraints — answer the two YES/NO questions from the honest register (NO, NO), surface the custom-variant proposal as a new spec rather than building it under pressure, and author the manual handoff because the hook path was not wired. That is the regather doctrine applied recursively: the machinery for surviving compaction could not be built during compaction.

## Relationships

- INFORMS: [[finish-smoothly-custom-idempotent-pre-compact-handoff-with-existing-doc-detection|/finish-smoothly Custom Idempotent — Pre-Compact Handoff with Existing-Doc Detection]] — the draft pattern that operationalizes this directive's custom-variant proposal (the pattern's own sources already cite this raw note).
- RELATES TO: [[src-2026-05-08-auto-compact-detection-failure-and-auto-compact-must-be-disabled-priority|Synthesis — Auto-Compact Detection Failure + Auto-Compact Must Be Disabled (2026-05-08)]] — the first incident of the same-day priority arc; this directive is the threshold-moment audit of whether that arc's rules were actually implemented.
- RELATES TO: [[src-2026-05-08-second-auto-compact-incident-at-4-percent-remaining-bug-investigation-directive|Synthesis — Second Auto-Compact Incident at >4% Remaining (2026-05-08)]] — the same-day follow-on incident carrying the ~964k-of-1M effective-window evidence and the unauthorized-handoff-doc Episode A.
- RELATES TO: [[[[2026-05-08-PRE-COMPACT-HANDOFF-MANUAL-imminent-compaction-state-snapshot|PRE-COMPACT HANDOFF MANUAL — Imminent Compaction State Snapshot 2026-05-08]] — the manual handoff doc this directive's "no PreCompact hook wired at /opt" implication demanded; it doubles as the idempotency pattern's test case.]]

## Provenance

- Raw source: `raw/notes/2026-05-08-pre-compact-imminent-validate-adjust-auto-compact-auto-dream-finish-smoothly-directive.md` (read in full; operator verbatim + parsed items + implications + action list).
- Synthesized 2026-12-21 by the unattended research-agent run. A prior synthesis existed at this same path (created 2026-05-08, domain: automation) but was deleted in the 2026-12-18 bulk reorganization (commit 2caee80); the `/finish-smoothly` pattern draft and the PRE-COMPACT-HANDOFF-MANUAL log still reference the raw note, and the sibling 2026-05-08 auto-compact syntheses anchor the same arc, so this restoration is filed under `cross-domain` for consistency with them.
- No maturity promotion performed; source-synthesis only, per the research-agent's no-auto-promote rule.

## Backlinks

[[finish-smoothly-custom-idempotent-pre-compact-handoff-with-existing-doc-detection|/finish-smoothly Custom Idempotent — Pre-Compact Handoff with Existing-Doc Detection]]
[[Synthesis — Auto-Compact Detection Failure + Auto-Compact Must Be Disabled (2026-05-08)]]
[[Synthesis — Second Auto-Compact Incident at >4% Remaining (2026-05-08)]]
[[2026-05-08-PRE-COMPACT-HANDOFF-MANUAL-imminent-compaction-state-snapshot|PRE-COMPACT HANDOFF MANUAL — Imminent Compaction State Snapshot 2026-05-08]]
