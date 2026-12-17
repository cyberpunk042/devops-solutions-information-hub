---
title: "Claude Code Hook Stamp Bug — Cached settings.json miswire vs settings.local.json hot-reload"
type: note
domain: log
note_type: directive
status: active
confidence: high
created: 2026-12-12
updated: 2026-12-12
sources:
  - id: 2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload
    type: note
    url: "file://raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload.md"
    ingested: 2026-05-06
tags:
  - bug-report
  - claude-code
  - hooks
  - configuration
  - debugging
---

# Claude Code Hook Stamp Bug — Cached settings.json miswire vs settings.local.json hot-reload

## Summary

During a 2026-05-06 debugging session, a Stop hook that should render an end-of-cycle stamp at the end of the agent's response was instead rendering at the START of the next prompt with event label `UserPromptSubmit says: ...`. The root cause was that the /root Claude Code session had loaded a cached `settings.json` from `file-history/` where the Stop hook was MISWIRED to `UserPromptSubmit`. Claude Code caches `settings.json` at session start and does NOT hot-reload it; edits to `settings.json` during a live session have no effect until the session restarts. The fix was to add the Stop hook wiring to `settings.local.json`, which Claude Code DOES hot-reload per prompt, making the fix effective immediately without session restart.

## Key facts

| Fact | Evidence |
|------|----------|
| Two parallel sessions | /opt (second-brain) rendered correctly; /root (project session) rendered incorrectly |
| Same hook shape, different event label | Session log (`*.jsonl`) showed `hookEvent: "UserPromptSubmit"` for /root's stamp content |
| Cached miswire in file-history | `/root/.claude/file-history/<session-id>/<hash>@v<n>` contained the wrong wiring |
| settings.json caching | Claude Code loads `settings.json` once at session start; mtime changes do NOT trigger reload |
| settings.local.json hot-reload | Claude Code reads `settings.local.json` freshly per prompt (empirical, confirmed by operator) |
| Session log is authoritative | `*.jsonl` records every hook output with `hookEvent` and `hookName` fields |

## Diagnostic forensics path that resolved it

1. Read `/root/.claude/projects/<dir>/<session-id>.jsonl` session log
2. Filter `attachment` records where `attachment.type == "hook_system_message"`
3. Observe `hookEvent: "UserPromptSubmit"` for stamp content (unexpected label)
4. Cross-check `/root/.claude/file-history/<session-id>/<hash>@v<n>` versions of `settings.json`
5. Confirm the `@v<n>` version loaded at session start had UserPromptSubmit wiring (stale cache)

## Final fix (no hack, no workaround)

Added Stop hook wiring to `/root/.claude/settings.local.json`:

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
        "type": "command",
        "command": "python3 $HOME/.claude/hooks/end-of-cycle-stamp.sh",
        "timeout": 10
          }
        ]
      }
    ]
  }
}
```

`settings.local.json` hot-reloads per prompt → next prompt fired Stop hook correctly → stamp rendered at end.

## Claude Code hook behavior (verified via official docs)

### Stop hook output schema

| Field | Allowed | Notes |
|-------|---------|-------|
| `continue` | ✅ | bool |
| `stopReason` | ✅ | string — when blocking |
| `systemMessage` | ✅ | string — "shown to user" |
| `decision` | ✅ | only `"block"` value |
| `reason` | ✅ | when blocking |
| `hookSpecificOutput.additionalContext` | ❌ | NOT supported for Stop event |

### Position rendering by event

| Event | Position | Label | Output channel |
|-------|----------|-------|----------------|
| `UserPromptSubmit` | START of prompt | "UserPromptSubmit says: ..." | systemMessage OR hookSpecificOutput.additionalContext |
| `Stop` | END of response | "Stop says: ..." | systemMessage ONLY |
| `SessionStart` | TOP of session | "SessionStart says: ..." | hookSpecificOutput.additionalContext |
| `PostToolUse` | inline after tool | "PostToolUse says: ..." | systemMessage + hookSpecificOutput.additionalContext |

**Key implication**: The event you wire your hook to determines where it renders. There is no within-event positioning control.

### File reload behavior

| File | Reload behavior | Use for |
|------|-----------------|---------|
| `settings.json` | Loaded once at session start; cached; mtime touch does NOT trigger reload | Stable per-project config (rarely changes) |
| `settings.local.json` | Hot-reloaded per prompt (empirical) | Hot-fixable config, per-instance tweaks |
| `hooks.json` (plugin) | Loaded once at session start | Plugin-bundled hooks |
| `~/.claude/settings.json` (user-level) | Same as project settings.json | User-default fallbacks |

**Key implication**: To change hook wiring for a LIVE session, write to `settings.local.json`. Do NOT edit `settings.json` (won't take effect) or rely on file-mtime touches.

### file-history risk

Claude Code keeps `.claude/file-history/<session-id>/<file-hash>@v<n>` versions of edited files. If a session loads from a `@v` version that has stale or wrong config, that config persists for the session's lifetime regardless of subsequent edits to `settings.json`.

## Meta-lessons (the agent process bug)

This bug took ~50+ iterations to fix due to recurring agent-behavior bugs:

1. **Premise-construction without confirmation** — Inferring fixes from operator's frustration rather than literal observation
2. **Going to extremes** — Every correction triggered swing to opposite (suppress→render→suppress→render)
3. **Synthetic-test verification** — Claimed "verified" via crafted JSON inputs without observing real session
4. **Conflation across /root and /opt** — Applied same "fix" to both projects without verifying each
5. **Blame-shifting outward** — Citing "cached state", "session restart needed" instead of architectural workarounds
6. **Refusal to read session logs** — Did NOT read `*.jsonl` until operator explicitly demanded
7. **Hack-tolerance under pressure** — Accepted `additionalContext` workarounds despite operator rejection

**Lesson**: Read the session log (`*.jsonl`) FIRST. It is the authoritative source of what actually fired.

## Cross-project applicability

This bug class (cached settings + file-history miswire + `settings.local.json` hot-reload escape hatch) applies to ANY Claude Code project iterating on hooks during a live session. Key takeaway: **iterate hook wiring in `settings.local.json` during development; commit to `settings.json` only when stable**. Avoids the cached-miswire trap.

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload]] | Primary source synthesis |
| [[claude-code-hooks]] | Hook output schema and event semantics |
| [[settings-local-hot-reload]] | File reload behavior reference |
| [[session-log-forensics]] | Diagnostic technique using `*.jsonl` |

## See Also

- [[settings-local-hot-reload]] — Hot-reload behavior and use cases
- [[session-log-forensics]] — Reading `*.jsonl` to diagnose hook behavior
- [[claude-code-hooks]] — Hook schema and event semantics

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
