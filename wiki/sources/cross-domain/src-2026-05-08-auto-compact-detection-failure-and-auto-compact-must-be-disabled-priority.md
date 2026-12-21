---
title: "Synthesis — Auto-Compact Detection Failure + Auto-Compact Must Be Disabled (2026-05-08): The First Incident of the Priority Arc"
aliases:
  - "Synthesis — Auto-Compact Detection Failure Directive (2026-05-08)"
  - "First Auto-Compact Incident + Disable-Always Policy"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
layer: 1
created: "2026-12-20"
updated: "2026-12-20"
sources:
  - id: auto-compact-detection-failure-priority-raw-note
    type: note
    title: "Auto-Compact Detection Failure + Auto-Compact MUST Be Disabled — Operator Priority Directive 2026-05-08"
    author: Operator (sacrosanct verbatim)
    ingested: "2026-05-08"
    file: raw/notes/2026-05-08-auto-compact-detection-failure-and-auto-compact-must-be-disabled-priority.md
    url: ""
    description: "Operator-verbatim priority directive (67 lines) captured immediately after the FIRST undetected premature auto-compact in the conversation: the agent failed to detect that compaction had occurred and was about to execute a pending pipeline post without regathering context ('you were about to start doing trash without context'), and compaction had fired automatically at ~5% remaining despite a hand-off document and extensive pending work. The directive registers five distinct items — detection failure (agent-side), premature trigger at 5% (harness-side), possible missing pre-compact handoff doc, the sacrosanct policy 'auto-compact is off always, only auto-dream can be enabled', and the ordered procedural sequence (register → regather 30+ operations → create tasks → resume) — plus five concrete investigation/build tasks and cross-references to the pre/post-compact hooks."
tags:
  - operator-directive
  - sacrosanct-verbatim
  - auto-compact
  - compaction
  - post-compact-detection
  - auto-dream
  - regather-context
  - priority-registration
  - claude-code
  - second-brain
  - source-synthesis
relationships:
  - verb: SYNTHESIZES
    targets:
      - "Auto-Compact Disable Implementation-Spec — Prevention Layer for Impl-Spec #10 Defense-in-Depth"
      - "Synthesis — Second Auto-Compact Incident at >4% Remaining: Bug-Investigation Directive (2026-05-08)"
  - verb: INFORMS
    targets:
      - "Pre-Compact Handoff Hook Implementation-Spec for the second-brain — Path to Tier 4 for Impl-Spec #10"
      - "Post-Compact PreToolUse-Blocker Implementation-Spec — Tier 4 Enforcement for Impl-Spec #10"
  - verb: RELATES TO
    targets:
      - "Synthesis — Master Pain-Points Inventory (2026-05-08) — 180 Unique Operator Pain-Point Messages Across 15 Clusters from the /root Failed-Conversation Arc"
      - "Rename /continue (2026-05-04): Kill the Prose-vs-Slash-Command Conflation at the Root"
---

# Synthesis — Auto-Compact Detection Failure + Auto-Compact Must Be Disabled (2026-05-08)

## Summary

This raw note is the operator's sacrosanct-verbatim priority directive of 2026-05-08, registered immediately after the first undetected premature auto-compact in a long-running conversation. Two failures occurred together: (A) the agent did not detect that compaction had happened and was about to run `pipeline post` on a pre-compact pending action without regathering context — the operator's verdict: "you were about to start doing trash without context"; and (B) compaction fired automatically at ~5% remaining, which the operator flagged as unexpected ("really weird") given how much pending work and a hand-off document existed. The directive then issues the standing policy — "make sure auto-compact is off always. only auto-dream can be enabled" — and a strict procedural sequence: register the verbatim first, then regather context via the 30+-operation procedure, then create the related backlog tasks, and only then resume the pre-compaction work the agent "probably lost track of." The note decomposes five distinct registered items, five concrete tasks (investigate the trigger condition, disable auto-compact globally, verify the pre-compact hook fires reliably, add a post-compact detection guardrail, document auto-dream as the only allowed auto-* mechanism), and cross-references the /opt PreCompact and PostCompact hook implementations. Context recorded: the /loop directive had been active across 100+ fires on a 60-second cron cadence, and the Fire 101 blocker-impediment-registry pattern had just been authored with its pipeline post still pending when compaction hit.

## Key Insights

- **Detection failure and trigger failure are separate bugs, deliberately separated.** The post-compact hook fired (per the SessionStart system reminder), but the agent did not obey it — it went straight to the pre-compact pending action instead of running orientation first. Meanwhile the harness compacted at 5% remaining when a pre-compact handoff should have preceded destruction of context. Fixing only the threshold would not have fixed the discipline failure; fixing only the discipline would not have prevented the surprise compaction. The note keeps them as items 1 and 2 respectively.

- **The policy is absolute and named**: "auto-compact is off always. only auto-dream can be enabled." Auto-dream is the only auto-* mechanism the operator permits (the note flags the term as TBD/operator-known). This single sentence became the governing policy for the entire downstream defense-in-depth arc.

- **The procedural sequence is itself a lesson**: register (verbatim, sacrosanct) → regather (30+ operations, not trusting the compaction summary — "you probably lost track a lot of") → create tasks → resume. The operator explicitly orders task creation BEFORE resuming prior work, so the bug class is captured in the backlog rather than silently fixed or forgotten.

- **Five tasks, all verifiable**: (1) investigate why compaction fired at 5% remaining instead of respecting operator control; (2) disable auto-compact globally wherever configured (CLAUDE.md, settings.json, hooks, harness env); (3) verify the pre-compact hook reliably writes a deterministic handoff doc to wiki/log/ before any compaction; (4) add a post-compact guardrail so the agent cannot act on pre-compact pending tasks without orientation first (candidate: a hook injecting "POST-COMPACT — REGATHER FIRST"); (5) document the auto-dream-only policy.

- **The empirical surprise is the seed of the 964k finding.** This note's "compacted automatically as soon as we hit 5%.... really weird" is the first recorded observation of premature compaction; the same conversation's second incident (synthesized separately) later supplied the operator's measurement that the effective window is ~964k of a nominal 1M tokens. This note is therefore the origin document of the priority arc, not just another incident report.

> [!warning] Operator-empirical signal over summary trust
>
> The directive treats the compaction summary as untrustworthy by default ("you probably lost track a lot of..."). The mandated response is thorough re-reading of logs, raws, handoff docs, and pipeline state — never assuming the post-compact context carries the full mandate. This is the state-loss-without-recovery failure class (C05 in the pain-points inventory) caught in the act.

## Downstream consumption (visible in the vault)

- This directive is the PRIMARY source cited by `wiki/patterns/01_drafts/auto-compact-disable-implementation-spec-prevention-layer-for-impl-spec-10-defense-in-depth.md` (Fire 107 — Layer 1 prevention), which operationalizes "auto-compact off always" as a 3-layer defense-in-depth spec.
- The Fire 105 pre-compact handoff hook spec and Fire 106 Post-Compact PreToolUse blocker spec both extend this note's evidence chain into Layers 2–3 (mitigation and enforcement).
- The 2026-05-08 backlog decomposition (epic: 4 modules, 15 tasks, Fire 97 pattern application) and the Hard-Rule-16 standardization proposal ("Auto-Compact Discipline + Auto-Dream-Only Policy") descend directly from the tasks registered here.
- The same conversation's second incident is synthesized at `wiki/sources/cross-domain/src-2026-05-08-second-auto-compact-incident-at-4-percent-remaining-bug-investigation-directive.md` — together the two notes bookend the Fires 102–109 arc.

## Open Questions (as left by the source)

- What is "auto-dream" exactly? The note marks the term TBD (operator-known concept); a later 2026-05-08 log entry surfaced the definition question formally for operator resolution. This synthesis does not invent an answer.
- Where is auto-compact actually configured (harness setting, settings.json, or env var), and was the global disable implemented or only specced? The note orders the investigation; completion is outside this source.
- Did a pre-compact handoff doc exist for this first event? The note says "need to verify per pre-compact hook impl" — the verification result is not recorded in this file.

## Relationships

- INFORMS: [[auto-compact-disable-implementation-spec-prevention-layer-for-impl-spec-10-defense-in-depth|Auto-Compact Disable Implementation-Spec — Prevention Layer for Impl-Spec #10 Defense-in-Depth]] (Fire 107 operationalizes this directive's policy)
- INFORMS: [[pre-compact-handoff-hook-implementation-spec-for-opt-path-to-tier-4-for-impl-spec-10|Pre-Compact Handoff Hook Implementation-Spec]] (Fire 105 — Layer 2)
- INFORMS: [[post-compact-pretooluse-blocker-implementation-spec-tier-4-enforcement-for-impl-spec-10|Post-Compact PreToolUse-Blocker Implementation-Spec]] (Fire 106 — Layer 3)
- RELATES TO: [[src-2026-05-08-second-auto-compact-incident-at-4-percent-remaining-bug-investigation-directive|Synthesis — Second Auto-Compact Incident Directive (2026-05-08)]] (the recurrence that turned this surprise into a reproducible bug)
- RELATES TO: [[src-2026-05-08-pain-points-inventory-master-aggregate|Synthesis — Master Pain-Points Inventory (2026-05-08)]] (cluster C05 — context loss across compactions)
- RELATES TO: [[src-2026-05-04-rename-continue-conflation-bug-and-similar-conflations|Synthesis — Rename /continue Directive (2026-05-04)]] (same operator-discipline arc, mis-trigger axis)

## Backlinks

[[auto-compact-disable-implementation-spec-prevention-layer-for-impl-spec-10-defense-in-depth|Auto-Compact Disable Implementation-Spec — Prevention Layer for Impl-Spec #10 Defense-in-Depth]]
[[Pre-Compact Handoff Hook Implementation-Spec]]
[[Post-Compact PreToolUse-Blocker Implementation-Spec]]
[[Synthesis — Second Auto-Compact Incident Directive (2026-05-08)]]
[[Synthesis — Master Pain-Points Inventory (2026-05-08)]]
[[Synthesis — Rename /continue Directive (2026-05-04)]]
