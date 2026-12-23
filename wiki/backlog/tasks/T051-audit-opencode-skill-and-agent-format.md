---
title: "T051 — Audit OpenCode's Skill / Agent Format + Invocation Convention"
type: task
domain: backlog
status: draft
priority: P1
task_type: task
current_stage: design
readiness: 100
progress: 0
stages_completed: [document, design]
artifacts: []
estimate: S
epic: "E009"
module: "E009-m003"
depends_on:
  - "T045"
confidence: high
created: 2026-04-22
updated: 2026-12-23
sources:
  - id: e009-m003-skill-portability
    type: wiki
    file: wiki/backlog/modules/e009-m003-skill-portability.md
  - id: audit-note
    type: wiki
    file: wiki/log/2026-12-23-opencode-skill-format.md
    title: "T051 audit findings — OpenCode V2 skill/agent format vs Claude Code"
tags: [task, p1, e009, opencode, skills, agents, audit, research]
---

# T051 — Audit OpenCode Skill / Agent Format

> [!success] Artifact delivered — 2026-12-23 (evolution-agent, lane 3 backlog advancement)
> Audit findings captured at `wiki/log/2026-12-23-opencode-skill-format.md` (all 6
> Done-When dimensions documented, side-by-side table included). **Method deviation,
> dated not silent:** the OpenCode binary is not installed on this host (T045 still
> draft; `opencode` absent from PATH, no `~/.config/opencode`), so per the
> operator's search-before-hedging directive the audit ran against the canonical
> online docs (opencode.ai V2 Agents/Skills/Plugins-server/Tools pages, fetched
> 2026-12-23, URLs cited in the log's frontmatter) + this repo's live
> `.claude/settings.json` as the Claude baseline. The task's live-binary Procedure
> steps remain owed by T045. **Load-bearing finding for T052/T053:** OpenCode V2
> natively reads `.claude/skills/` (and `.agents/skills/`) as compatibility sources —
> skills port by copy, not translation; the real porting costs are (a) `@skill-id`
> mention vs `/skill-name` invocation, and (b) hooks are programmatic TS/JS plugins,
> not declarative settings.json stanzas. Task status stays **draft** — promotion is
> operator-territory (evolution-agent rule 4).

## Summary

Spend 30-60 min auditing how OpenCode represents its user-defined "skills" or "agents". Specifically: file layout, frontmatter fields, args-passing convention, hook-event equivalents. Outputs a side-by-side comparison table against Claude Code's `.claude/skills/` format. Fully runnable today after T045. No wiki writes — results flow into T052 (port `continue`) and T055 (Harness Contract outline).

## Done When

- [x] Documented: where OpenCode looks for skills/agents (home dir? project dir? both?) (2026-12-23 — both; incl. `.claude/skills` + `.agents/skills` compat sources and config `skills` array)
- [x] Documented: the skill/agent file format (markdown? YAML? JSON?) (2026-12-23 — markdown + optional YAML frontmatter; agents also JSONC; `SKILL.md` exact-case)
- [x] Documented: invocation syntax from inside OpenCode (`/<name>` or command palette or other) (2026-12-23 — model-side `skill` tool by exact ID; user-side `@skill-id`; agents via `subagent` tool)
- [x] Documented: args-passing convention (positional, named, raw-string) (2026-12-23 — raw-string free text; no positional/named schema)
- [x] Documented: hook event names OpenCode supports (if any) — comparison to Claude Code's PreToolUse/PostToolUse/SessionStart/UserPromptSubmit (2026-12-23 — full V2 hook table in the log; key gap: programmatic plugin hooks, not declarative config)
- [x] Documented: whether OpenCode can use `.claude/skills/*.md` files directly or needs translation (2026-12-23 — yes, native compat source; precedence caveats documented)
- [x] Findings captured in a scratch note at `wiki/log/2026-04-23-opencode-skill-format.md` (2026-12-23 — delivered at the real date `wiki/log/2026-12-23-opencode-skill-format.md`; date-shift documented on the log page, same pattern as T029's STUB)

## Procedure

```bash
# Start with the docs
opencode --help
opencode skills --help 2>&1 || opencode agents --help 2>&1 || true

# Inspect default install
ls -la ~/.opencode/
find ~/.opencode -type f | head -20

# Check for a docs command or built-in reference
opencode docs 2>&1 || true

# Read the online README: https://github.com/sst/opencode

# Compare against Claude's skills dir
ls -la /home/jfortin/devops-solutions-research-wiki/.claude/skills/
head -30 /home/jfortin/devops-solutions-research-wiki/.claude/skills/continue/SKILL.md 2>/dev/null || true
```

Log template:

```markdown
| Dimension | Claude Code | OpenCode | Gap? |
|-----------|-------------|----------|------|
| Skill root dir | `.claude/skills/` + `~/.claude/skills/` | ??? | ??? |
| Skill file format | markdown + YAML frontmatter | ??? | ??? |
| Invocation | `/skill-name args` | ??? | ??? |
| Args schema | free-text after name | ??? | ??? |
| Hook events | PreToolUse, PostToolUse, etc. | ??? | ??? |
```

## Rollback

Read-only audit — nothing to roll back.

## Relationships

- PART OF: [[e009-m003-skill-portability|e009-m003-skill-portability]]
- PART OF: [[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
- DEPENDS ON: [[T045-install-opencode-binary|T045-install-opencode-binary]]
- FEEDS INTO: [[T055-draft-harness-contract-outline|T055-draft-harness-contract-outline]]

## Backlinks

[[e009-m003-skill-portability|e009-m003-skill-portability]]
[[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
[[T045-install-opencode-binary|T045-install-opencode-binary]]
[[T055-draft-harness-contract-outline|T055-draft-harness-contract-outline]]
