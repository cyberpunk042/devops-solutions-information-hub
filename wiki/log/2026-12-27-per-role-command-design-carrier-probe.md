---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Per-Role Command Design Decisions vs live carriers: platform-precedence decision unexercised (no user-level commands dir on ai-workstation), all three frontmatter conventions (requires/version/roles) NEVER exercised across 21 hub commands, mode-aware-via-hooks pattern HALF-CARRIED (3 PreToolUse handlers live, none reads mode; no .claude/active-mode file), Plannotator exists upstream but absent from this host"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes; no mutation beyond this log + the decision-page banner"
sources:
  - id: probe-hub-commands-2026-12-27
    type: observation
    file: ".claude/commands/ (21 files), ~/.claude/commands (absent), CLAUDE.md (line 115, 117)"
    description: "Live read 2026-12-27: the hub carries 21 project slash-commands (orient, load-brain, load-context, backlog, gaps, status, healthcheck, ingest, distill, checkin, log, build-model, assistant-*, load-brain-light, load-context-deep). ~/.claude/commands does NOT exist on ai-workstation — the personal-vs-project scope collision the decision resolves has never occurred on this host. grep across all 21 commands: zero carries requires:, version:, or roles: frontmatter — all three declared conventions are unexercised. CLAUDE.md line 115: 'Skills directory context (skills not yet built; project uses commands + MCP + loaded knowledge)' — the command→skill dependency question presumes a skills layer this project has explicitly not built yet."
  - id: probe-hooks-mode-carriers-2026-12-27
    type: observation
    file: ".claude/settings.json hooks block, .claude/hooks/*.sh (8 files), .claude/active-mode (absent)"
    description: "Live read 2026-12-27: 8 hooks wired (PreToolUse x3: pre-bash.sh, pre-write-no-blockers.sh, pre-webfetch-corpus-check.sh; SessionStart x2; PostCompact x2; Stop x1). None of the PreToolUse handlers reads a mode/session-state file to constrain tool calls — pre-write-no-blockers.sh gates on backlog blockers, pre-bash.sh on CLAUDE.md Hard Rule 1, not on active mode. The Stop hook end-of-cycle-stamp.sh (lines 412-417) documents the per-project active-mode mechanism ({PROJECT_ROOT}/.claude/active-mode) and states 'this project has no active-mode mechanism so auto = on' — the mode file itself does not exist. Mode-aware-via-hooks is therefore the pattern's live FORM with a DOCTRINE-ONLY mode axis: same declarations-aspirational pattern as the 2026-12-27 sibling probes."
  - id: probe-plannotator-2026-12-27
    type: observation
    file: "filesystem sweep; ~/.claude/plans/fuzzy-questing-fern.md (2026-12-03); github.com search (web_fetch 2026-12-27 14:39 UTC)"
    description: "Plannotator (backnotprop/plannotator) exists upstream and is active — GitHub repository search 2026-12-27 returns a live ecosystem of Plannotator-family tools (terminal markdown/diff annotation, Herdr browser panes, DSH plan-annotation plugin, guided-review skill). It is NOT installed on ai-workstation (no plannotator binary, no project files; the 2026-12-27 hooks probe recorded the same absence). ~/.claude/plans/ holds one Claude-Code-native plan file (fuzzy-questing-fern.md, 2026-12-03 — '24/7 AI Powerhouse' plan), which is Claude Code's own plan mechanism, not Plannotator. The decision's 'Plannotator pattern validates this' rationale is upstream-valid but locally unexercised."
tags: [slash-commands, per-role, commands, hooks, mode-enforcement, carrier-probe, staleness, evidence-log, evolution-agent]
---

# Ground-truth probe 2026-12-27 — Per-Role Command Design decision vs live carriers

Read-only carrier probe supporting the layered staleness banner on
[[per-role-command-design-decisions|Decision — Per-Role Command Design Decisions]]
(updated 2026-04-13). One lane action; no wiki content deleted, all April
text retained verbatim.

## Summary

Read-only carrier probe for the 2026-12-27 staleness refresh of Decision — Per-Role Command Design Decisions. Verdict: all five April decisions HOLD interpretively, but four of five have no live carrier on ai-workstation. The scope-precedence decision is unexercised (no `~/.claude/commands` on this host); the `requires:`/`version:`/`roles:` frontmatter conventions appear in ZERO of the hub's 21 live commands; mode-aware-via-hooks is half-carried (hook FORM live, mode axis doctrine-only — no `.claude/active-mode` file and no PreToolUse handler reads mode); and Plannotator exists and is active upstream but was never installed here. The one firm live carrier is the command layer itself: 21 functional slash-commands with a documented WHY-comment structure.

| Decision claim | Carrier status 2026-12-27 |
|---|---|
| Project overrides personal scope (same-named commands) | **UNEXERCISED** — platform behavior intact, but no `~/.claude/commands` exists on ai-workstation; collision never occurred |
| `requires: [skill-name]` frontmatter convention | **NEVER EXERCISED** — 0/21 commands carry it; CLAUDE.md states skills are "not yet built" for this project |
| Semver `version:` frontmatter convention | **NEVER EXERCISED** — 0/21 commands carry it |
| Flat `roles:` tags, not hierarchical | **NEVER EXERCISED** — 0/21 commands carry role tags; commands are function-named (orient, backlog, gaps…), not role-tagged |
| Mode-aware behavior via hooks reading session state | **HALF-CARRIED** — PreToolUse enforcement form is live (3 handlers); no handler reads mode; `.claude/active-mode` absent; Stop hook's own comment confirms "no active-mode mechanism" |
| "Plannotator pattern validates this" | **UPSTREAM-LIVE, LOCALLY-ABSENT** — Plannotator family active on GitHub (fetched 2026-12-27), not installed on ai-workstation |

## Detail

1. **The command layer is the live part.** The hub runs 21 slash-commands
   with a consistent structure (description frontmatter + "Why this command
   exists" prose + operator-literal invocation contract, e.g. healthcheck.md's
   disambiguation block against bare-prose `review`). CLAUDE.md's brain
   definition (line 89) names `.claude/commands/` as a core brain component.
   The architecture the April decision governed is real — what's missing is
   every convention the decision added on top of it.

2. **The ecosystem premise drifted down.** The decision's rejected-alternative
   rationale cites "4 projects with 3-4 practitioner types each." The sibling
   2026-12-24 membership note on
   [[per-role-command-architecture|Per-Role Command Architecture]] already
   established the four named ecosystem projects (openfleet, AICP, DSPD,
   devops-control-plane) are absent from ai-workstation; sister-projects.yaml
   carries 7 entries with 4 deprecated/historical. Role filtering has no
   population to filter for — flat-tags-vs-hierarchy remains an open design
   question with no stakeholder, which is itself the strongest evidence the
   April "premature optimization" call was right.

3. **Mode enforcement: the form won, the axis didn't.** The decision's
   headline mechanism — hooks enforce mode constraints, commands stay simple —
   has the right shape live (3 PreToolUse shell handlers blocking at the tool
   call), and the Stop hook documents exactly where mode state WOULD live
   (`.claude/active-mode`, per-project). But that file doesn't exist, and the
   Stop hook's own comment says the mechanism is auto/no-op here. This matches
   the 2026-12-27 sibling probes' recurring finding: stage/mode gating stays
   Level-0 convention while tool-call blocking graduates to Level-2.

4. **Plannotator nuance.** web_fetch of GitHub repository search
   (2026-12-27 14:39 UTC) shows Plannotator is a live upstream project with an
   ecosystem of derivative tools — so the decision's validation claim is not
   stale as ecosystem knowledge (search-before-hedging rule applied; the local
   absence is not evidence of nonexistence). What IS stale is the implication
   that this host's workflow is validated by it: no Plannotator binary, no
   integration; the one plan artifact on the box (`~/.claude/plans/`,
   2026-12-03) is Claude Code's native plan file.

5. **Nothing reversed.** No decision text rewritten; every April claim stands
   as doctrine. The drift is uniformly non-fulfillment (conventions never
   exercised) rather than contradiction — the pattern human review has been
   recording across the 2026-12-27 probe series ("declarations aspirational
   until infrastructure verifies"). Promotion/maturity questions stay with the
   operator, not this lane.