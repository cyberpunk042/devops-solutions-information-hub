---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Lesson: Context Compaction Is a Reset Event — OpenArms post-compact.sh carrier retired; the mechanism re-instantiated as an UNINSTALLED sovereign-os template (post-compact-reorient.sh); the live runtime (OpenClaw) defends differently — safeguard compaction + keepRecentTokens, no re-injection hook configured; sovereign-hibernation carries the PRUNE/regrow echo"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: probe-openarms-carrier-retired-2026-12-27
    type: observation
    file: "wiki/config/sister-projects.yaml + prior 2026-12-21/26/27 probes (openarms GitHub 404 re-verified 2026-12-27)"
    description: "The lesson's primary evidence base — OpenArms post-compact.sh (29 lines) calling build-reinstruction.cjs — names a project operator-deprecated 2026-12-21 (sacrosanct verbatim directive; repo absent, GitHub HTTP 404). All quoted OpenArms evidence ('all old illnesses return', the 3-correction anecdote) is April history on a retired carrier."
  - id: probe-sovereign-os-template-carrier-2026-12-27
    type: observation
    file: "~/sovereign-os/scripts/claude-code-env/templates/post-compact-reorient.sh + templates/CLAUDE.md + apply.sh (read 2026-12-27)"
    description: "The mechanism is NOT dead in the ecosystem — sovereign-os re-instantiates it as a template: post-compact-reorient.sh fires on the Claude Code PostCompact hook event and emits a systemMessage re-injecting standing directives, perpetual-mandate semantics, and pointers to canonical files (CLAUDE.md, operator-mandate, info-hub directives). The template's own header comment states the lesson's thesis verbatim in mechanism form: 'behavioral state lost during context compaction is restored rather than silently dropped'. apply.sh carries it in its install manifest (post-compact-reorient.sh:755) and templates/CLAUDE.md documents the hooks.PostCompact wiring. BUT it is NOT installed on this host: ~/.claude/settings.json hooks = {} (empty, verified 2026-12-27) and ~/.claude/post-compact-reorient.sh does not exist. Same UNINSTALLED-CARRIER pattern as the 2026-12-27 sibling probes (mandatory-without-verification, mode-aware-via-hooks)."
  - id: probe-openclaw-runtime-defense-2026-12-27
    type: observation
    file: "~/.openclaw/openclaw.json + openclaw docs (automation/hooks.md, reference/session-management-compaction.md) (read 2026-12-27)"
    description: "The runtime that actually serves this agent (OpenClaw) defends against compaction reset DIFFERENTLY, not by re-injection: agents.defaults.compaction = {mode: safeguard, notifyUser: true, keepRecentTokens: 8000, recentTurnsPreserve: 0, midTurnPrecheck.enabled: true} — recent context is preserved verbatim through compaction rather than fully summarized away. Hook surface exists (session:compact:before/after events, compaction-notifier hook, session-memory hook) but these are notice/snapshot hooks — no state re-injection hook is configured on this host (no hooks key in openclaw.json). Continuity is instead carried by on-disk state by design: append-only SQLite transcripts, workspace memory files, session-row metadata — matching the lesson's 'files on disk survive' row."
  - id: probe-prune-regrow-echo-2026-12-27
    type: observation
    file: "~/sovereign-os/crates/sovereign-hibernation/src/lib.rs + sovereign-pressure-reactions/src/lib.rs (read 2026-12-27)"
    description: "The OpenFleet PRUNE-and-regrow alternative (kill session, orchestrator files hold authoritative state) has a structural echo in the ultimate solution: sovereign-hibernation (E0453) saves a HibernationRecord{branch_summary, compact state vector, context/memory references to restore, next_wake_condition} and resumes on wake — aggressive state-shed with explicit restore references, AgentRM-style. sovereign-pressure-reactions additionally gates 'delay replay compaction' under IO pressure — compaction treated as a resource event, not a free operation."
tags: [probe, ground-truth, context-compaction, reset-event, post-compact-hook, openclaw, sovereign-os, evolution-agent]
---

# Ground-truth probe 2026-12-27 — Context Compaction Is a Reset Event (carrier verification)

> [!info] Read-only probe. Evidence log for the layered 2026-12-27 update on
> [[context-compaction-is-a-reset-event|Context Compaction Is a Reset Event]].
> No hub content was mutated by this probe; it only read.

## Summary

The lesson's mechanism thesis survives; its evidence base has rotated.
(1) The primary carrier (OpenArms `post-compact.sh` + `build-reinstruction.cjs`)
is retired history — operator-deprecated 2026-12-21, repo absent, GitHub 404.
(2) The mechanism re-instantiated independently in sovereign-os as an
UNINSTALLED template: `post-compact-reorient.sh` re-injects standing directives
via the Claude Code PostCompact hook `systemMessage` — the exact
'ephemeral corrections → persistent state' conversion the lesson prescribes —
but this host's `~/.claude/settings.json` hooks are empty and the script is
absent from `~/.claude/`. (3) The live serving runtime (OpenClaw) takes a
fourth path: `compaction.mode: safeguard` with `keepRecentTokens: 8000`
preserves recent turns verbatim instead of re-injecting after summarization;
its hook surface offers notices (`compaction-notifier`) and snapshots
(`session-memory`), none of which re-inject state, and none are configured
here. (4) The PRUNE-and-regrow alternative echoes in
`sovereign-hibernation` (HibernationRecord with explicit restore references)
and in `sovereign-pressure-reactions` gating replay compaction under IO
pressure. Net: the lesson's core claim — compaction is a reset, defenses must
live in infrastructure not accumulated context — is confirmed and now has
three distinct live-ecosystem implementations (re-inject template,
keep-recent safeguard, hibernate-with-restore-refs), zero of them installed
on this box in the re-inject form.

## Findings

### 1. OpenArms carrier — retired (April history)

`post-compact.sh` (29 lines), `build-reinstruction.cjs`, and the quoted
"all old illnesses return after context compaction" learning belong to
OpenArms v10/v11, operator-deprecated 2026-12-21. GitHub 404 re-verified by
the 2026-12-27 sibling probes. Every OpenArms-sourced figure and anecdote on
the lesson page is historical, not a description of live state.

### 2. Sovereign-os template carrier — mechanism alive, installation absent

`~/sovereign-os/scripts/claude-code-env/templates/post-compact-reorient.sh`
fires on the PostCompact hook event and emits a `systemMessage` that
re-injects: user-global CLAUDE.md overrides, the perpetual `/goal` mandate
("AI completion-self-assessment is NOT a stop trigger"), sacrosanct operator
words, push-policy, and a config-drift self-heal command. The template is in
`apply.sh`'s install manifest (`post-compact-reorient.sh:755`) and documented
in `templates/CLAUDE.md` ("PostCompact hook runs ~/.claude/post-compact-reorient.sh").
On ai-workstation: `~/.claude/settings.json` → `hooks` is `{}` and
`~/.claude/post-compact-reorient.sh` does not exist (direct checks 2026-12-27).
So the ecosystem's answer to the lesson exists, is shipped by the ultimate
solution, and is not wired on this host — the same declaration/implementation
gap the 2026-12-27 sibling probes found on other carriers.

### 3. OpenClaw runtime — safeguard compaction, no re-injection configured

Live config: `agents.defaults.compaction = {mode: "safeguard", notifyUser:
true, keepRecentTokens: 8000, recentTurnsPreserve: 0, midTurnPrecheck:
{enabled: true}}`. Per the session-management-compaction reference, compaction
checkpoints are metadata over the transcript and the Gateway owns session
state end-to-end (SQLite rows + append-only transcript events). The hook
surface (`docs/automation/hooks.md`) exposes `session:compact:before/after`
(notices only — "without a callback that delivers them, enabling the hook does
not guarantee a visible message"), `compaction-notifier`, and `session-memory`
(saves recent excerpts to workspace memory on resets — a snapshot, not a
re-injection). None is configured in this host's openclaw.json. The runtime
therefore embodies the lesson's "files on disk survive" row while deliberately
softening the reset itself (keep-recent), rather than rebuilding state after
it.

### 4. PRUNE/regrow echo — hibernation with restore references

`sovereign-hibernation` (E0453, "Agents should hibernate when waiting") saves
a compact record — branch summary, state vector, context references "to
restore", wake condition — and frees resources, resuming when the condition
fires. That is OpenFleet's aggressive alternative (shed everything, keep
authoritative state outside the session) restated in Rust with an explicit
restore contract. `sovereign-pressure-reactions` treats compaction as a
resource event ("delay replay compaction" under IO pressure), which the April
page anticipated under "session pressure monitoring".

## Verdict

- Mechanism thesis: **HOLDS** — compaction is a reset; specificity of
  in-session corrections dies with the summarized turns; only
  infrastructure/files survive. Now demonstrated by three independent
  ecosystem implementations.
- OpenArms evidence: **historical** (retired carrier).
- Re-inject defense: **alive upstream, uninstalled here** (template exists,
  hooks empty on this host).
- Live-runtime defense: **different strategy** — keep-recent safeguard +
  on-disk state, notices/snapshots available but unconfigured.
- PRUNE/regrow: **echo present** (sovereign-hibernation), no session-kill
  immune system on this host.

## Method

Read-only host probes (ls, grep, python3 json read of openclaw.json and
settings.json) against system python3, no venv, 2026-12-27. sovereign-os
read-only per the evolution-agent scope rule.