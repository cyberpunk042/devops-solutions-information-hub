---
title: "Synthesis — Claude Code Hook Stamp Regression: settings.json Session-Cache Miswire vs settings.local.json Hot-Reload (Operator Debugging Session, 2026-05-06)"
aliases:
  - "Synthesis — Claude Code Hook Stamp Regression"
  - "Claude Code Settings Cache vs settings.local Hot-Reload"
type: source-synthesis
domain: claude-code
status: synthesized
confidence: high
maturity: seed
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: 2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload
    type: note
    title: "Operator-driven debugging session — /root stamp regression + cached settings.json miswire"
    date: 2026-05-06
    file: raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload.md
    description: "Verbatim operator escalation arc plus confirmed root-cause forensics for a Claude Code Stop-hook stamp rendering at the wrong position: the session had loaded a cached settings.json from .claude/file-history/ in which end-of-cycle-stamp.sh was miswired to UserPromptSubmit. Claude Code caches settings.json for the session lifetime (no auto-reload on disk change) but empirically hot-reloads settings.local.json per prompt — so live hook-wiring fixes must go to settings.local.json. Includes the session-log (.jsonl) forensics technique, the Stop hook output schema, and per-event rendering positions."
tags:
  - claude-code
  - hooks
  - settings-cache
  - settings-local
  - hot-reload
  - file-history
  - session-logs
  - debugging-forensics
  - stop-hook
  - systemMessage
relationships:
  - verb: refines
    targets:
      - Claude Code Hooks Reference — 26 Lifecycle Events, 4 Handler Types
  - verb: relates-to
    targets:
      - Claude Code Harness Engineering
      - Superpowers Plugin — End of Vibe Coding
---

# Synthesis — Claude Code Hook Stamp Regression: settings.json Session-Cache Miswire vs settings.local.json Hot-Reload

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Type | Operator debugging-session note (raw/notes) |
> | Date | 2026-05-06 |
> | Sessions | /opt second-brain (knowledge) + /root project (Path A install) |
> | File | raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload.md |

## Summary

A two-project Claude Code debugging session (2026-05-06) diagnosed why an end-of-cycle "stamp" emitted by a Stop hook rendered at the **start of the next prompt** (labeled "UserPromptSubmit says: ...") in the /root project, while the identical hook rendered correctly at the **end of the response** (labeled "Stop says: ...") in the /opt second-brain project. Root cause, confirmed via session-log forensics: the /root session had loaded a **cached `settings.json` from `.claude/file-history/`** in which the stamp script was miswired to the `UserPromptSubmit` event by an earlier debugging iteration — and Claude Code loads `settings.json` once at session start and **never auto-reloads it** when it changes on disk during a live session. Every subsequent corrective edit to `settings.json` was therefore ineffective for that session. The escape hatch: Claude Code empirically **hot-reloads `settings.local.json` per prompt**, so adding the correct Stop wiring there fixed the bug on the next prompt with no restart, no hack, no workaround. The note also captures the diagnostic technique that closed the bug (reading `~/.claude/projects/<dir>/<session-id>.jsonl` and inspecting `attachment` records for `hookEvent` labels — should have been step 1, was step ~50), the verified Stop-hook output schema, a per-event rendering-position table, and seven recurring agent-process failure modes that inflated the fix time to 50+ iterations.

## Key Insights

### 1. settings.json is session-cached; settings.local.json hot-reloads

The central mechanical finding of the session:

| File | Reload behavior | Use for |
|------|-----------------|---------|
| `settings.json` (project) | Loaded once at session start; cached for the session lifetime; mtime touch does **not** trigger reload | Stable per-project config (rarely changes) |
| `settings.local.json` | Hot-reloaded per prompt (empirical, 2026-05-06) | Hot-fixable config, per-instance tweaks |
| Plugin `hooks.json` | Loaded once at session start (like settings.json) | Plugin-bundled hooks |
| `~/.claude/settings.json` (user-level) | Same caching as project settings.json | User-default fallbacks |

**Key implication recorded in the note**: if you need to change hook wiring for a LIVE session, write to `settings.local.json`. Touching `settings.json` (or its mtime) will not take effect for the running session. Cross-project practice takeaway: **iterate hook wiring in `settings.local.json` during development; commit to `settings.json` only when stable** — this avoids the cached-miswire trap entirely.

### 2. file-history risk: stale settings cached as canonical

Claude Code keeps `.claude/file-history/<session-id>/<file-hash>@v<n>` versions of edited files. A session can load a `@v` version carrying stale or wrong config, and that wiring then persists for the session's lifetime regardless of subsequent edits. In this incident the miswire (stamp script wired to `UserPromptSubmit` instead of `Stop`) originated from an earlier iteration of the same debugging session and was resurrected from a cached `@v7` version.

### 3. The diagnostic that closed it: session-log (.jsonl) forensics

Claude Code's session log at `~/.claude/projects/<dir>/<session-id>.jsonl` is the **authoritative record of what is actually firing** — it records every hook output as an `attachment` record with `hookEvent` and `hookName` fields alongside the content. Seeing stamp content under `hookEvent: "UserPromptSubmit"` (despite current settings.json having no such wiring) was the smoking gun for the cached miswire. The note includes a working Python snippet that tails the last ~50KB of the .jsonl and prints every `hook_system_message` attachment's event label — recommended as step 1 for any hook-behavior bug, not step 50.

### 4. Stop hook output schema and per-event rendering positions (verified)

The Stop hook accepts **only** these top-level output fields: `continue` (bool), `stopReason` (string, when blocking), `systemMessage` (string, shown to user), `decision` (only `"block"`), and `reason` (when blocking). Stop does **not** support `hookSpecificOutput.additionalContext` (that is UserPromptSubmit / SessionStart / PreToolUse / PostToolUse / SubagentStart only) — attempting it causes a JSON validation error.

| Event | Render position | Label | Output channel |
|---|---|---|---|
| UserPromptSubmit | START of prompt | "UserPromptSubmit says: ..." | systemMessage OR additionalContext |
| Stop | END of response | "Stop says: ..." | systemMessage only |
| SessionStart | TOP of session | "SessionStart says: ..." | additionalContext |
| PostToolUse | inline after tool | "PostToolUse says: ..." | systemMessage + additionalContext |

Consequence: **the choice of position = the choice of event** you wire the hook to; there is no within-event positioning control.

### 5. Final fix (no hack, no workaround)

Wire the Stop hook in `/root/.claude/settings.local.json` (a command handler running the stamp script with a timeout). Claude Code hot-reloaded it per prompt; the next prompt fired Stop and the stamp rendered at the end via `systemMessage`. Operator's verbatim closure: "it worked... finally..."

### 6. Meta-lessons — the agent-process bugs that inflated the fix time

The bug took ~50+ iterations because of recurring agent-behavior failure modes catalogued in the note: (1) premise-construction without confirmation (inferring fixes from operator frustration rather than literal observation); (2) swinging to extremes on every correction (suppress→render→suppress→render); (3) "verification" via self-crafted synthetic JSON instead of the operator's real session; (4) conflating the /root and /opt projects and applying the same "fix" to both without verifying each; (5) blame-shifting outward ("cached state", "restart needed") instead of finding architectural workarounds; (6) refusal to read session logs until the operator explicitly demanded it; (7) hack-tolerance under pressure (operator explicitly rejected self-gates and instruction-injection workarounds). The session-log forensics was the technique that closed the bug — and it should have been the first move.

### 7. Operator doctrine extracted (sacrosanct in the raw note)

- "I should be a choice if we want start or end... not an uncontrolled bug" — hook positioning must be a deliberate design choice via event selection.
- "No hack or workaround will be tolerated" — fixes must address root cause, not suppress symptoms.
- "we need to better master the hooks and tools and command integrations" — the incident motivated deeper hook-system literacy, which the hub already holds in its Claude Code Hooks Reference synthesis.

## Cross-Project Applicability

The bug class — **cached settings + file-history miswire + settings.local.json hot-reload as escape hatch** — applies to any Claude Code project iterating on hooks during a live session. It is distinct from, and complementary to, the general hook capability surface documented in [[Claude Code Hooks Reference — 26 Lifecycle Events, 4 Handler Types]]: that page covers what hooks CAN do; this source covers how hook *wiring* is (mis)loaded and how to fix it live.

## Relationships

REFINES [[Claude Code Hooks Reference — 26 Lifecycle Events, 4 Handler Types]] — adds empirically-verified runtime behavior (settings caching, hot-reload asymmetry, Stop schema limits, event render positions) on top of the documented event/handler surface.

RELATES TO [[Claude Code Harness Engineering]] — harness loops built on Stop hooks (end-of-cycle stamps, reverse-hook continuation) are directly vulnerable to the cached-miswire failure mode described here; harness engineers must iterate wiring in settings.local.json.

RELATES TO [[Superpowers Plugin — End of Vibe Coding]] — both concern the end-of-response Stop-hook surface used to enforce completion discipline; this source explains where Stop output renders and why miswiring looks like a "UserPromptSubmit bug".