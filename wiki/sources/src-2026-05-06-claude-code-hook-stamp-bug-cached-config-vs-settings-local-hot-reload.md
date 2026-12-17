---
title: "Claude Code Hook Stamp Bug — Cached Config vs Settings Local Hot-Reload"
type: source-synthesis
domain: tooling
status: synthesized
confidence: high
created: 2026-05-06
updated: 2026-12-12
sources:
  - id: raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload
    type: note
    url: "file://raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload.md"
    ingested: 2026-05-06
tags:
  - claude-code
  - hooks
  - settings-cache
  - hot-reload
  - debugging
  - file-history
---

# Synthesis: Claude Code Hook Stamp Bug — Cached Config vs Settings Local Hot-Reload

## Summary

A debugging session on 2026-05-06 uncovered a regression in the `/root` Claude Code project where the end-of-cycle stamp rendered at the start of the next prompt instead of at the end of the agent response. The root cause was a cached `settings.json` in `file-history` that miswired the Stop hook to the `UserPromptSubmit` event, combined with Claude Code's behavior of caching `settings.json` at session start (but hot-reloading `settings.local.json` per-prompt). The fix was to move the Stop hook wiring to `settings.local.json` to bypass the cached miswire.

## Source Reference

| Field | Value |
|-------|-------|
| **Title** | Claude Code Hook Stamp Bug — Cached Config vs Settings Local Hot-Reload |
| **Date** | 2026-05-06 |
| **Type** | Operator debugging session note |
| **File** | `raw/notes/2026-05-06-claude-code-hook-stamp-bug-cached-config-vs-settings-local-hot-reload.md` |
| **Ingested** | 2026-05-06 |

## Context

This bug manifested during a multi-project debugging session involving:
- `/opt` second-brain project (`type=knowledge`, at `/opt/devops-solutions-information-hub`)
- `/root` project (`type=root`, Path A install at `$HOME=/root`)

Both projects had a Stop hook that runs `tools.cycle --ansi-fence` and outputs a colored end-of-cycle stamp. `/opt` worked correctly; `/root` rendered the stamp at the START of the next prompt with label "UserPromptSubmit says: ..." instead of at the end.

## Root Cause (Confirmed via Session Log Forensics)

The `/root` session loaded a cached `settings.json` from `file-history/` where `end-of-cycle-stamp.sh` was **miswired to the UserPromptSubmit event** (instead of Stop). Specifically:

- `/root/.claude/file-history/0487d686-2839-447f-bc7e-354a55a2683a/4019a4cde87723c5@v7` contained a miswire from an earlier debugging iteration

Claude Code behavior:
1. Loads `settings.json` once at session start
2. Caches the wiring decisions in memory
3. Does NOT auto-reload `settings.json` when it changes on disk during a live session
4. DOES read `settings.local.json` more freshly per-prompt

This made every subsequent fix to `settings.json` ineffective for the `/root` session — the session was running off a cached miswire from earlier.

## Final Fix (No Hack, No Workaround)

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

Claude Code hot-reloads `settings.local.json` per-prompt, so the next prompt → Stop hook fired → stamp rendered correctly at end.

## Key Insights

### Hook Event Determines Position

The CHOICE of event you wire your hook to = the CHOICE of where the output renders. There is no within-event positioning control. If you want output at the START of the prompt, wire to UserPromptSubmit; if you want output at the END of the response, wire to Stop.

### settings.json Caches at Session Start

Claude Code loads `settings.json` once at session start and caches it. File mtime touches or edits to `settings.json` do NOT trigger reload during a live session. Any miswire in the cached version persists until session restart.

### settings.local.json Hot-Reloads Per-Prompt

`settings.local.json` is read more freshly per prompt (empirical observation 2026-05-06). Use it for hot-fixable config and per-instance tweaks. This is the escape hatch when you need to change hook wiring for a live session.

### file-history Can Store Stale Configuration

Claude Code keeps `.claude/file-history/<session-id>/<file-hash>@v<n>` versions of edited files. If a session loads from a `@v` version that has stale/wrong config, it persists for the session's lifetime regardless of subsequent edits to `settings.json`.

### Session Log is Authoritative

The `.claude/projects/<dir>/<session-id>.jsonl` log is the authoritative source of what's actually firing. Read the log with `hookEvent` and `hookName` fields to confirm which event produced which output, rather than relying on file content alone.

### Multi-Project Debugging Requires Isolation

When debugging across multiple Claude Code projects (/opt vs /root), verify each independently. A fix applied to one may not apply to the other if they have different file-history states or cache states.

## Knowledge Accumulated (The 10x Details)

### Claude Code Stop Hook Output Schema

Stop hook supports only these top-level fields:
- `continue` (bool)
- `stopReason` (string — when blocking)
- `systemMessage` (string — "shown to user", position not documented)
- `decision` (only `"block"` value)
- `reason` (when blocking)

Stop hook does NOT support `hookSpecificOutput.additionalContext`.

### Position Rendering by Event

| Event | Position | Label | Output channel |
|-------|----------|-------|----------------|
| UserPromptSubmit | START of prompt | "UserPromptSubmit says: ..." | systemMessage OR hookSpecificOutput.additionalContext |
| Stop | END of response | "Stop says: ..." | systemMessage only |
| SessionStart | TOP of session | "SessionStart says: ..." | hookSpecificOutput.additionalContext |
| PostToolUse | inline after tool | "PostToolUse says: ..." | systemMessage + hookSpecificOutput.additionalContext |

### settings.json Caching vs settings.local.json Hot-Reload

| File | Reload behavior | Use for |
|------|-----------------|---------|
| `settings.json` | Loaded once at session start; cached for session lifetime | Stable per-project config |
| `settings.local.json` | Hot-reloaded per prompt | Hot-fixable config, per-instance tweaks |

**Key implication**: if you need to change hook wiring for a LIVE session, write to `settings.local.json`.

### file-history Risk: Stale Settings Cached as Canonical

Claude Code keeps `.claude/file-history/<session-id>/<file-hash>@v<n>` versions of edited files. If a session loads from a `@v` version that has stale/wrong config, it persists for the session's lifetime regardless of subsequent edits to `settings.json`.

## Diagnostic Technique

Reading `/root/.claude/projects/<dir>/<session-id>.jsonl` (Claude Code's session log) and filtering for hook outputs:

```python
import json
path = '/root/.claude/projects/<dir>/<session-id>.jsonl'
with open(path, 'rb') as f:
    f.seek(-50000, 2)  # last 50KB
    tail = f.read().decode('utf-8', errors='replace')
for line in tail.split('\n'):
    try:
        d = json.loads(line)
        if d.get('type') == 'attachment' and d.get('attachment', {}).get('type') == 'hook_system_message':
            print(d['attachment']['hookEvent'], '→', d['attachment']['content'][:80])
    except Exception:
        pass
```

This shows EVERY hook output Claude Code recorded with the EVENT label it assigned.

## Cross-Project Applicability

This bug class (cached settings + file-history miswire + settings.local.json hot-reload as escape hatch) applies to ANY Claude Code project iterating on hooks during a live session.

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[claude-code]] | Tooling overview and configuration |
| [[hooks]] | Hook wiring and behavior |
| [[settings-local-hot-reload]] | Hot-reload vs cache behavior |
| [[file-history]] | Session-level file versioning |

## See Also

- [[claude-code]] — Tooling overview and configuration
- [[hooks]] — Hook wiring and behavior
- [[settings-local-hot-reload]] — Hot-reload vs cache behavior

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
