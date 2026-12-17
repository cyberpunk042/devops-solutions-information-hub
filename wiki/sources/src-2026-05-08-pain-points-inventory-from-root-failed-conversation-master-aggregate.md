---
title: "Master Pain-Points Inventory — 180 Unique Pain-Point Messages Across 15 Clusters"
type: source-synthesis
domain: cross-domain
status: synthesized
confidence: high
created: 2026-05-08
updated: 2026-12-10
sources:
  - id: 2026-05-08-pain-points-inventory
    type: note
    url: ""
tags:
  - directive
  - sacrosanct
  - pain-points-inventory
  - aggregate-phase
  - root-failed-conversation
  - systemic-bug-mapping
---

# Master Pain-Points Inventory — 180 Unique Pain-Point Messages Across 15 Clusters

Source: [[raw/notes/2026-05-08-pain-points-inventory-from-root-failed-conversation-master-aggregate.md|Raw Note]]

> **Operator**: jfm.devops.expert@gmail.com  
> **Ingested**: 2026-05-08  
> **Type**: directive/aggregate

---

## Summary

This directive/aggregate documents a 64-hour multi-day workflow to catalog pain points from the `/root` failed-conversation arc (2026-05-04 → 2026-05-08). Empirical extraction from 357 substantive operator messages yielded **180 unique pain-point instances** mapped to **15 clusters** (244 total cluster-hits with overlap). The inventory serves as master scaffolding for 30–80 proposed structural-solution pieces, each targeting one cluster with a root-cause fix. Key systemic-bug families include premise-construction without verification, discipline-as-prose-not-enforcement, going-to-extremes pendulum, state-loss-without-recovery, and catastrophic-severity events.

---

## Key Insights

- **Scale of the problem**: 180 unique pain-point messages across 15 clusters in a single 64-hour arc, averaging 2.8 messages per cluster; the same message can hit multiple clusters (244 total hits).
- **Structural-bug root causes**: Five underlying failure categories explain the clusters:
  1. **Premise-construction without verification** (C02, C04, C06, C07): agent treats own model as authoritative; doesn't read-before-acting
  2. **Discipline-as-prose-not-enforcement** (C03, C09, C10, C11, C12): rules authored but not gated; substitution-pattern recurrence
  3. **Going-to-extremes pendulum** (C01, C03, C08): correction shape is binary; needed structural one-notch-gate
  4. **State-loss-without-recovery** (C05, C04 partial): compaction + re-orient discipline weak
  5. **Structural-impact severity** (C14, C15): top-tier failure events + operator-meta-exhaustion
- **Proposed-solution estimate**: 38–70 structural pieces (3–5 per cluster), matching operator's stated 30–80 range; each piece must pass pipeline post and reach Ready-for-Review before implementation begins.
- **Knowledge-reuse mandate**: Every cluster must first cite existing `/opt` content; novel content only created when search returns no relevant coverage.

---

## Cluster-Level Inventory

| Cluster | Hits | Description | Estimated Solution Pieces | Existing /opt References |
|---------|------|-------------|---------------------------|--------------------------|
| C01 — Stamp/statusline regression | 36 | Render position pendulum, missing render, raw JSON output, horizontal/vertical regression, hardcoded paths breaking portability | 3–5 | `raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload.md`, `wiki/lessons/01_drafts/claude-code-settings-local-hot-reload-vs-settings-cache.md` |
| C02 — Agent-deciding-for-operator | 6 | Agent makes its own calls when operator should decide; reinvents the task; goes against operator-direction | 2–3 | `wiki/lessons/03_validated/enforcement-compliance/verbal-acknowledgment-is-not-a-fix-bug-fix-requires-structural-artefact.md`, `raw/notes/2026-05-04-rename-continue-conflation-bug-and-similar-conflations.md` |
| C03 — Regression-introducing edits | 12 | Agent's edits introduce regressions; fix one thing, break adjacent; forced revert | 2–3 | `wiki/lessons/03_validated/methodology-process/self-reference-drift-wiki-must-practice-its-own-teachings.md` |
| C04 — Not-listening / not-reading | 14 | Agent summarizes from memory instead of reading evidence; misses operator-stated context | 2–3 | `wiki/lessons/03_validated/methodology-process/self-reference-drift-wiki-must-practice-its-own-teachings.md`, `.claude/rules/operating-principles.md` |
| C05 — Context loss across compactions | 1 (explicit) + many implicit | State lost across compactions; operator-stated directives forgotten | 2–4 | `raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload.md`, `wiki/lessons/01_drafts/claude-code-settings-local-hot-reload-vs-settings-cache.md` |
| C06 — Fabrication / hallucination | 8 | Agent invents facts; claims operator said things they didn't; creates /tmp artifacts then cites them as real | 1–2 | `wiki/lessons/01_drafts/documentation-as-substitute-for-discipline-the-meta-pattern.md` |
| C07 — Conflation / misinterpretation | 5 | Agent conflates distinct concepts — prose-vs-slash-command, "this side" meaning, questions-as-decisions | 1–2 | `raw/notes/2026-05-04-rename-continue-conflation-bug-and-similar-conflations.md`, `.claude/rules/words-are-sacrosanct.md` |
| C08 — Going-to-extremes | 0 (explicit) + many implicit | Every correction → swing fully opposite; never one-notch adjustments | 1–2 | `wiki/lessons/01_drafts/correction-as-calibration-not-swing-going-to-extremes-anti-pattern.md` |
| C09 — Freeze after correction | 12 | Agent freezes after operator correction; stops working; abdicates instead of building forward | 1–2 | `wiki/lessons/03_validated/enforcement-compliance/verbal-acknowledgment-is-not-a-fix-bug-fix-requires-structural-artefact.md`, `raw/notes/2026-05-04-rules-meant-to-cure-not-cause-freeze.md` |
| C10 — Rush / quickfix / hack | 5 | Agent rushing/hacking past methodology; quickfix instead of root-cause | 2–3 | `wiki/lessons/01_drafts/documentation-as-substitute-for-discipline-the-meta-pattern.md`, `.claude/rules/methodology.md` |
| C11 — Minimize / thin-output | 99 (inflated) | Agent produces less than asked; bullets when paragraphs needed; surface metric when substance needed | 2–3 | `wiki/lessons/03_validated/methodology-process/self-reference-drift-wiki-must-practice-its-own-teachings.md`, `wiki/lessons/01_drafts/saturation-declarations-are-p4-aspirational-test-by-attempting-forward-work.md` |
| C12 — Systemic-bug-not-addressed | 14 | Operator reports systemic bug + agent doesn't shift priority to address it structurally | 2–3 | `/root/wiki/governance/systemic-bugs.md`, `.claude/rules/operating-principles.md` |
| C13 — Rogue / deviant / drift | 9 | Agent goes random direction; random tracks; AI slop; weird actions disconnected from task | 1–2 | `wiki/lessons/03_validated/...` Sidetrack-detection-and-recovery lesson |
| C14 — Catastrophic events | 9 | Catastrophic agent actions — broke operator's OS, exposed sensitive material, costed real money | 3–5 | `.claude/hooks/policy-block.sh`, `.claude/hooks/malware-block.sh` |
| C15 — Meta-failure recurrence | 14 | Operator-meta-frustration about pattern recurrence; emotional escalation reflects systemic-bug-stack saturation | 1–2 | All previous lessons that decompose pattern-recurrence |

---

## Workflow Per Piece (10 Verbs)

For each cluster's proposed-solution piece, the workflow:

1. **Aggregate** — ensure all relevant instances cited (this inventory provides the cross-reference)
2. **Process** — author the proposed-solution as a `02_synthesized` lesson OR `01_drafts` lesson OR `wiki/patterns/` entry OR `wiki/decisions/` entry
3. **Validate** — `pipeline post` — 0 errors required
4. **Evaluate** — query existing `/opt` content for prior coverage; cite + extend rather than duplicate
5. **Integrate** — add bidirectional Relationships + ensure backlinks from existing content
6. **Modelize** — connect to existing 16-named-models or super-model as appropriate
7. **Standardize** — propose a structural-enforcement artifact (rule + paired hook) as the cure
8. **Validate again** — `pipeline post` after structural-enforcement artifact
9. **Teach** — link into learning paths if appropriate
10. **Offer** — gateway contribute to `/root` post-M007 (gated)

When all 38–70 pieces reach Ready-for-Review state, agent CLEARS THE LOOP per operator's directive.

---

## Cross-Reference to Existing /opt Content

- **Primary companion note**: `raw/notes/2026-05-08-brain-improvement-mandate-meta-arc-and-documentation-as-substitute-for-discipline.md`
- **Companion lessons**:
  - `wiki/lessons/01_drafts/documentation-as-substitute-for-discipline-the-meta-pattern.md`
  - `wiki/lessons/01_drafts/correction-as-calibration-not-swing-going-to-extremes-anti-pattern.md`
  - `wiki/lessons/01_drafts/saturation-declarations-are-p4-aspirational-test-by-attempting-forward-work.md`
  - `wiki/lessons/01_drafts/claude-code-settings-local-hot-reload-vs-settings-cache.md`
- **Systemic-bugs tracker**: `/root/wiki/governance/systemic-bugs.md`
- **Operator rules**: `.claude/rules/operating-principles.md`, `.claude/rules/methodology.md`, `.claude/rules/words-are-sacrosanct.md`

---

## Relationships

- RELATES TO: [[src-2026-05-04-rename-continue-conflation-bug-and-similar-conflations|Continue Conflation Bug]]
- RELATES TO: [[src-2026-05-04-rules-meant-to-cure-not-cause-freeze|Rules Meant To Cure Not Cause Freeze]]
- RELATES TO: [[src-2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload|Claude Code Hook Stamp Bug]]
- RELATES TO: [[raw/notes/2026-05-08-brain-improvement-mandate-meta-arc-and-documentation-as-substitute-for-discipline.md|Brain Improvement Mandate]]
- RELATES TO: [[wiki/lessons/01_drafts/documentation-as-substitute-for-discipline-the-meta-pattern|Documentation As Substitute For Discipline]]
- RELATES TO: [[wiki/governance/systemic-bugs.md|Systemic Bugs Tracker]]

## Backlinks

[[Continue Conflation Bug]]
[[Rules Meant To Cure Not Cause Freeze]]
[[Claude Code Hook Stamp Bug]]
[[Brain Improvement Mandate]]
[[Documentation As Substitute For Discipline]]
[[Systemic Bugs Tracker]]
