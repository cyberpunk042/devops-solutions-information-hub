---
title: OpenFleet Agent Hooks
type: source-synthesis
domain: ops
status: synthesized
confidence: high
created: 2026-12-15
updated: 2026-12-15
sources:
  - id: openfleet-agent-hooks
    type: file
    file: raw/articles/openfleet-agent-hooks.yaml
tags:
  - config
  - agent-hooks
  - structural-enforcement
---

# OpenFleet Agent Hooks

**Source:** `[[raw/articles/openfleet-agent-hooks.yaml]]`

Agent hooks fire on lifecycle events (PreToolUse, PostToolUse, SessionStart, etc.) and enforce behavior structurally — the agent cannot bypass them.

This config drives: `scripts/configure-agent-settings.sh`. The script reads this file and writes hooks into each agent's `.claude/settings.json` alongside permissions and effort.

## Summary

Two hook types (command and http) enforce behavior at PreToolUse and PostToolUse events. Default hooks enforce commit format, warn on missing progress, and record trail events. Role-specific hooks add structural guardrails per role responsibilities.

## Key Insights

- **Exit codes**: 0=allow, 1=warn, 2=block — allows progressive enforcement
- **Trail recording**: Every state-modifying tool call gets a trail event appended to `.fleet-trail.log`
- **Structural enforcement**: Hooks cannot be bypassed — agents cannot complete without running tests, without proper commit format, etc.
- **Future monitoring**: HTTP hooks can stream activity to a monitoring dashboard when service is available

## Relationships

- [[openfleet-standing-orders.yaml]] — Standing orders define autonomous authority per role; hooks enforce structural compliance
- [[openfleet-tier-profiles.yaml]] — Tier profiles control context depth; hooks ensure behavior quality
- [[openfleet-synergy-matrix.yaml]] — Synergy matrix drives contribution creation; hooks ensure contribution quality

## Hook Types

| Type | Description |
|------|-------------|
| `command` | Runs a shell command. Exit code 0=allow, 1=warn, 2=block |
| `http` | POSTs payload to URL (async, non-blocking) |

## Default Hooks (All Agents)

### PreToolUse

#### fleet_commit
- **Type**: command
- **Purpose**: Enforce conventional commit format
- **Pattern**: `^(feat|fix|refactor|test|docs|chore|ci|style|perf)\(.+\): .+ \[task:[a-f0-9]{8}\]$`
- **Exit**: 2 (block) if format invalid

#### fleet_task_complete (no progress)
- **Type**: command
- **Purpose**: Warn if completing without prior progress reports or commits
- **Exit**: 1 (warn)

### PostToolUse

#### Trail recording
- **Matcher**: `fleet_task_complete\|fleet_commit\|fleet_approve\|fleet_contribute\|fleet_task_accept`
- **Purpose**: Record trail events for state-modifying tool calls
- **Action**: Appends `trail:$(date -Iseconds):$TOOL_NAME:${FLEET_AGENT:-unknown}` to `.fleet-trail.log`

## Role-Specific Hooks

### software-engineer

#### PreToolUse - fleet_task_complete
- **Purpose**: Warn if completing without running tests
- **Check**: Recent trail for `pytest` or `test_` patterns
- **Exit**: 1 (warn) — does not block

### fleet-ops

#### PreToolUse - fleet_approve
- **Purpose**: Prevent rubber-stamp approvals
- **Enforcement**: Comment must be >= 20 chars if approved, >= 30 chars if rejected
- **Exit**: 2 (block) if too short

### devsecops-expert

#### PreToolUse - fleet_approve
- **Purpose**: Reminder to verify security_hold is cleared before approving
- **Type**: command (informational only)
- **Exit**: 0 (allow) — actual check is done by MCP tool

### project-manager

#### PreToolUse - fleet_task_create
- **Purpose**: Warn when creating tasks without key fields that affect dispatch
- **Checks**: `agent_name`, `task_type`
- **Exit**: 1 (warn) — does not block (PM may create contribution subtasks)

### architect

#### PreToolUse - fleet_contribute
- **Purpose**: Warn if design_input lacks specific file references
- **Check**: At least one file path pattern match
- **Exit**: 1 (warn)

### qa-engineer

#### PreToolUse - fleet_contribute
- **Purpose**: Warn if QA test definition lacks structured TC-XXX criteria
- **Check**: Content contains `TC-` or `tc-`
- **Exit**: 1 (warn)

### devops

#### PreToolUse - fleet_commit
- **Purpose**: Warn when committing infrastructure files to verify deployment behavior
- **Checks**: Infrastructure files modified with `feat`/`fix` commit
- **Exit**: 1 (warn)

### technical-writer

#### PreToolUse - fleet_contribute
- **Purpose**: Warn if ux_spec contribution lacks states or accessibility requirements
- **Checks**: Content includes state types (loading, empty, error, success) and accessibility (accessib, keyboard, screen reader, wcag)
- **Exit**: 1 (warn)

### accountability-generator

#### PreToolUse - fleet_alert
- **Purpose**: Warn if compliance alerts lack sufficient evidence detail
- **Check**: Details length >= 50 chars for compliance category
- **Exit**: 1 (warn)

## Future: Monitoring Hooks

When a monitoring service is available, enable HTTP hooks to stream agent activity to a dashboard:
- `PostToolUse`: Stream all tool calls
- `SessionStart`: Record session start events

## Hook Deployment

Hooks are written to `.claude/settings.json` per agent workspace. Structure:
```json
{
  "permissions": { "allow": [...], "deny": [...] },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "fleet_commit",
        "hooks": [
          {
            "type": "command",
            "command": "..."
          }
        ]
      }
    ],
    "PostToolUse": [...]
  }
}
```

Note: Claude Code hooks use a nested structure — each matcher has a list of hooks under it.
