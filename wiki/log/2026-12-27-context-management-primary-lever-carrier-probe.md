---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Lesson: Context Management Is the Primary LLM Productivity Lever — carrier rotation verified: upstream source now states the convergence thesis outright; host carriers are UNINSTALLED (sovereign-os router-pair templates) or PARTIAL (OpenClaw context-dock); auto-compact-window config is the live carrier of the lesson's compaction cadence claim"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: probe-upstream-revalidated-2026-12-27
    type: observation
    file: "wiki/domains/ai-agents/claude-code/claude-code-best-practices.md (updated 2026-12-24) + wiki/domains/ai-agents/claude-code/claude-code-context-management.md (updated 2026-12-22) — read 2026-12-27"
    description: "The lesson's DERIVED FROM source ('Claude Code Best Practices') was itself refreshed 2026-12-24 against live upstream (shanraisshan/claude-code-best-practice, ~75.6k stars, last push 2026-12-24). The refresh CONFIRMS the lesson's central convergence thesis: upstream now states outright 'All major workflows converge on the same architectural pattern: Research → Plan → Execute → Review → Ship', and the credited framework list grew past the lesson's '10 frameworks'. New first-party surfaces recorded there: auto mode (model-classifier auto-approve, Shift+Tab Ask→Plan→Auto) and documented context: fork + agent field."
  - id: probe-host-carriers-uninstalled-2026-12-27
    type: observation
    file: "~/.claude/settings.json + ~/.claude/ directory + ~/sovereign-os/scripts/claude-code-env/templates/ (read 2026-12-27; sovereign-os HEAD d9872b29, unchanged since 2026-12-21)"
    description: "The lesson's host-side carriers are UNINSTALLED, same pattern as the 2026-12-27 sibling probes. ~/.claude/CLAUDE.md does not exist; ~/.claude/settings.json has no hooks key (verified: keys = modelSettings, skipDangerousModePermissionPrompt, theme, tui). The CLAUDE.md-as-routing-table and plan-mode mandate carriers live as TEMPLATES in sovereign-os (scripts/claude-code-env/templates/: CLAUDE.md 50 lines + AGENTS.md 62 lines, both explicitly 'ROUTERS over existing canon', plus post-compact-reorient.sh) but are not applied to ~/.claude. sovereign-os/CLAUDE.md itself is a live host-side instance of the routing-table technique: 50 lines (< the lesson's 200-line budget), delta-over-AGENTS.md, every pointer a link to canonical files."
  - id: probe-live-runtime-partial-2026-12-27
    type: observation
    file: "~/.openclaw/openclaw.json + this hub's own AGENTS.md (read 2026-12-27)"
    description: "The runtime that actually serves agents on this host (OpenClaw) carries the lesson's four techniques as a PARTIAL live implementation: subagent partitioning = sessions_spawn with clean context (context=isolated) vs transcript fork — the lesson's 'subagent partitioning' and 'context: fork' techniques, productized; plan-before-execute = progress cards + session goals; CLAUDE.md-as-index = workspace AGENTS.md is literally a routing file (links to detail docs, minimal doctrine). NOT live: the 50%-usage clearing cadence (OpenClaw uses compaction safeguard + keepRecentTokens instead) and skills context:fork (available but ~/.claude/skills/synced carries synced plugin skills, not fork-annotated user skills)."
  - id: probe-compact-window-config-2026-12-27
    type: observation
    file: "~/.claude/settings.json modelSettings (read 2026-12-27)"
    description: "The lesson's compaction-cadence advice ('clear context before 50%', 'status line progress bar') has an unexpected live carrier: ~/.claude/settings.json sets autoCompactWindow: 1000000 for EVERY configured model (claude-opus-5-5, claude-sonnet-5-5, claude-fable-5-2, etc.) — i.e. the manual-clearing cadence is deliberately DEFUSED at the config level on this host (auto-compact effectively pushed out of the window), leaving continuity to external state (memory files, transcripts) rather than in-session clearing. This is a real operator decision that contradicts the April lesson's literal '/clear before 50%' tactic while agreeing with its thesis (context hygiene matters — here, by deferring hygiene to persistent state)."
tags: [probe, ground-truth, context-management, productivity-lever, claude-code, openclaw, sovereign-os, evolution-agent]
---

# Ground-truth probe 2026-12-27 — Context Management Is the Primary LLM Productivity Lever (carrier verification)

> [!info] Read-only probe. Evidence log for the layered 2026-12-27 update on
> [[context-management-is-primary-productivity-lever|Context Management Is the Primary LLM Productivity Lever]].
> No hub content was mutated by this probe; it only read.

## Summary

The lesson's thesis **holds and is now better supported by its own primary source**;
its host-side carriers have rotated into three states:

1. **Upstream: thesis re-confirmed (stronger).** The DERIVED FROM source
   (Claude Code Best Practices) was refreshed 2026-12-24 against live upstream and
   now records that the credited framework source itself states the convergence
   claim outright ("All major workflows converge on the same architectural pattern:
   Research → Plan → Execute → Review → Ship") — the lesson's "10 frameworks
   independently arrived at Research-Plan-Execute-Review-Ship" quote is now a
   superset claim (~15+ named frameworks). New first-party surfaces (auto mode,
   documented `context: fork` + agent field) extend, not contradict, the four-
   techniques table.
2. **Claude Code host carriers: UNINSTALLED.** ~/.claude/CLAUDE.md absent;
   settings.json hooks = none. The CLAUDE.md-as-routing-table / plan-mode mandate
   exist only as sovereign-os templates (templates/CLAUDE.md 50 lines +
   AGENTS.md 62 lines, both self-described "ROUTERS over existing canon").
   Same uninstalled-carrier pattern as the 2026-12-27 sibling probes
   (compaction-reset-event, mandatory-without-verification).
3. **Live runtime (OpenClaw): PARTIAL implementation.** Subagent partitioning is
   productized (sessions_spawn, context=isolated vs fork), plan-before-execute
   has surfaces (progress cards, goals), and the workspace AGENTS.md is a live
   CLAUDE.md-as-index. Not live: the literal "clear before 50%" cadence — see 4.

The surprising finding: **autoCompactWindow: 1000000 on every configured model**
in ~/.claude/settings.json deliberately defuses in-session clearing/compaction
cadence — continuity is delegated to persistent on-disk state (memory files,
append-only transcripts). This contradicts the lesson's literal tactic
("/clear before 50%") while agreeing with its thesis (the variable you control
is what's in context — here, by keeping context small and durable rather than
periodically clearing it).

## Verbatim ground-truth reads (2026-12-27)

- `claude --version` → `2.1.337 (Claude Code)` — same version as the 2026-12-24
  upstream probe (latest release v2.1.358); version-specific tactics still age fast.
- `~/.claude/settings.json` keys → `['modelSettings', 'skipDangerousModePermissionPrompt', 'theme', 'tui']`
  — no hooks; `modelSettings.*.autoCompactWindow = 1000000` for all 10 configured models.
- `~/.claude/CLAUDE.md` → absent.
- `~/sovereign-os` HEAD → `d9872b29` (unchanged since 2026-12-21); templates dir carries
  CLAUDE.md + AGENTS.md routers + post-compact-reorient.sh (not applied to ~/.claude).
- `~/sovereign-os/CLAUDE.md` → 50 lines, "<200 lines" budget honored in the wild.

## Cross-references

- Sibling probe same day: [[2026-12-27-context-compaction-reset-event-carrier-probe|Ground-truth probe 2026-12-27 — Context Compaction Is a Reset Event]]
  (the OpenClaw safeguard-compaction defense documented there is the direct
  counter-mechanism to this lesson's "/clear before 50%" tactic).
- Refreshed source page: [[claude-code-best-practices|Claude Code Best Practices]] (updated 2026-12-24).
- Companion synthesis: [[claude-code-context-management|Claude Code Context Management]] (updated 2026-12-22).