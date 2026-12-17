---
title: "Synthesis — Obsidian CLI Skill — Full Vault Control from CLI for AI Agents"
type: source-synthesis
domain: ai-agents
layer: 1
status: synthesized
confidence: high
maturity: seed
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: pablo-mano-obsidian-cli-skill
    type: documentation
    url: https://github.com/pablo-mano/Obsidian-CLI-skill
    file: raw/articles/pablo-mano-obsidian-cli-skill.md
    description: "GitHub repository documenting a skill that enables AI coding agents to control Obsidian vaults via the official Obsidian CLI (v1.12+). Covers 130+ commands across files, daily notes, search, properties, tags, tasks, links, bookmarks, templates, plugins, sync, themes, and developer tools."
    author: Pablo-Mano
    published: 2026-04-08
    ingested: 2026-04-08
tags: [obsidian, cli, skill, agent-integration, obsidian-cli, pablo-mano, documentation, source-synthesis]
---

# Synthesis — Obsidian CLI Skill — Full Vault Control from CLI for AI Agents

## Summary

This GitHub repository documents a **skill for AI coding agents** that enables full control of [Obsidian](https://obsidian.md) vaults from the terminal using the official **Obsidian CLI** (v1.12+). The skill provides 130+ commands across files, daily notes, search, properties, tags, tasks, links, bookmarks, templates, plugins, sync, themes, snippets, commands, bases, history, workspace, diff, developer tools, and vault operations. Installation is provided for Claude Code, Cursor, Cortex Code, GitHub Copilot, Windsurf, Nanoclaw, Openclaw, and any agent supporting custom instructions. The skill activates automatically when requests involve Obsidian vault operations or via explicit prefix (`$obsidian-cli`). Prerequisites include Obsidian v1.12+ (free for all users), CLI enabled in settings, and the desktop app running. Platform-specific notes cover Windows admin-privilege issues and headless Linux xvfb setup.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Obsidian CLI — Claude Code Skill |
> | **Author** | Pablo-Mano |
> | **Published** | 2026-04-08 |
> | **URL** | <https://github.com/pablo-mano/Obsidian-CLI-skill> |
> | **Type** | GitHub repository (documentation + skill specification) |
> | **Ingested** | 2026-04-08 |

## Key Insights

### 1. Obsidian CLI v1.12+ is Free and Available to All

The documentation emphasizes that **Obsidian v1.12 is available to all users** — no Early Access build or Catalyst license required. The CLI is toggleable in Settings → Command line interface. This democratizes programmatic vault access without paying for a premium tier.

**Key clarification**: The CLI communicates over IPC, so the desktop app must be running. Headless Linux setups require `xvfb` and `DISPLAY=:5`, plus `PrivateTmp=false` for systemd services.

### 2. 130+ Commands Across 15 Functional Areas

The skill covers **130+ commands** organized into 15 areas:

| Area | Commands |
|------|----------|
| **Files** | `read`, `create`, `append`, `prepend`, `move`, `rename`, `delete`, `files`, `folders`, `file`, `random` |
| **Daily Notes** | `daily`, `daily:read`, `daily:append`, `daily:prepend`, `daily:path` |
| **Search** | `search`, `search:context` with scoping, limits, JSON output |
| **Properties** | `properties`, `property:read`, `property:set`, `property:remove`, `aliases` |
| **Tags** | `tags`, `tag` with counts and filtering |
| **Tasks** | `tasks`, `task` — query, filter, toggle |
| **Links** | `backlinks`, `links`, `unresolved`, `orphans`, `deadends` |
| **Bookmarks** | `bookmarks`, `bookmark` |
| **Templates** | `templates`, `template:read`, `template:insert` |
| **Plugins** | `plugins`, `plugin`, `plugin:enable/disable/install/uninstall`, `plugins:restrict` |
| **Sync** | `sync`, `sync:status`, `sync:history`, `sync:read`, `sync:restore`, `sync:deleted` |
| **Themes** | `themes`, `theme`, `theme:set`, `theme:install/uninstall` |
| **Snippets** | `snippets`, `snippets:enabled`, `snippet:enable/disable` |
| **Commands** | `commands`, `command`, `hotkeys`, `hotkey` |
| **Bases** | `bases`, `base:query`, `base:views`, `base:create` |
| **History** | `history`, `history:list`, `history:read`, `history:restore` |
| **Workspace** | `workspace`, `tabs`, `tab:open` |
| **Diff** | `diff` |
| **Developer** | `eval`, `dev:screenshot`, `dev:debug`, `dev:console`, `dev:errors`, `dev:css`, `dev:dom`, `devtools` |
| **Vault** | `vault`, `vaults`, `version`, `reload`, `restart`, `recents`, `outline`, `wordcount` |

### 3. Multiple Installation Pathways for Diverse CLIs

The documentation provides **platform-specific installation methods** for all major coding CLIs:

| Platform | Method | Notes |
|----------|--------|-------|
| **Claude Code** | `/plugin marketplace add <url>` or `claude --plugin-dir` | Native plugin; `.claude-plugin/marketplace.json` manifest |
| **Cursor** | Copy to `~/.cursor/skills/obsidian-cli` | Skills system native to Cursor (launched Feb 2026) |
| **Cortex Code** | `/skill add <url>` or project-local copy | Supports remote install or manual file copy |
| **GitHub Copilot** | `.github/copilot-instructions.md` | Custom instructions via repo file |
| **Windsurf** | Split across two `.windsurf/rules/` files (12k char limit) | Rules system requires file splitting |
| **Nanoclaw** | Copy to `.claude/skills/obsidian-cli` | Same `SKILL.md` format |
| **Openclaw** | Copy to `skills/obsidian-cli` at project root | Skills discovered automatically; agent restart needed |
| **Generic agents** | Paste `SKILL.md` body into system prompt | Works with any agent supporting custom instructions |

**Key insight**: The `SKILL.md` format is plain Markdown, making it compatible with any agent that accepts custom system prompts.

### 4. Natural-Language Activation with Explicit Fallback

The skill activates **automatically** when a request clearly involves Obsidian vault operations. For ambiguous phrasing, users may need to invoke it explicitly:

| Method | Example |
|--------|---------|
| **Natural language** | *"add this to my daily note: …"*, *"search my vault for X"* |
| **Explicit prefix** | `$obsidian-cli append to today's daily note: "…"` |
| **Strict mode** | Enable in Claude Code settings to always load skill |

**Key clarification**: If Claude tries to answer without executing commands, just say `use obsidian-cli` and it retries with the skill active.

### 5. Platform-Specific Gotchas and Fixes

The troubleshooting section documents 10+ common issues:

| Problem | Cause | Fix |
|---------|-------|-----|
| Empty output / hangs | Obsidian not running, or admin terminal (Windows) | Start Obsidian; use normal-privilege terminal |
| `command not found` | CLI not registered in PATH | Re-enable CLI in Settings; restart terminal |
| Unicode errors | Bug fixed in v1.12.2+ | Update Obsidian |
| Wrong vault targeted | Multi-vault ambiguity | Pass vault name as first argument |
| IPC socket not found (Linux) | `PrivateTmp=true` in systemd unit | Set `PrivateTmp=false` |
| Snap confinement errors | Snap restricts IPC | Use `.deb` package instead |
| Multi-vault `"Name" command` fails | Vault name matching issue | Omit vault name; switch vault manually in UI |
| `property:set` list value stored as string | CLI stores value as-is | Edit frontmatter directly or use `eval` |
| Colon+params exit 127 (missing `.com`) | Outdated installer | Reinstall from obsidian.md/download |
| Colon+params exit 127 (Git Bash / MSYS2) | Bash resolves `obsidian` to `.exe` | Create `~/bin/obsidian` wrapper script |

### 6. Quick Examples Demonstrate Workflow

The documentation provides practical examples:

- **Append to daily note**: `obsidian daily:append content="- [ ] Review pull requests"`
- **Search and pipe to jq**: `obsidian search query="meeting notes" format=json \| jq '.[].path'`
- **Vault health check**: `obsidian files total`, `obsidian tags counts sort=count`, `obsidian tasks`, `obsidian orphans`, `obsidian unresolved`
- **Create note from template**: `obsidian create path="projects/new-feature" template="project-template"` + set metadata via `property:set`
- **Full reference**: `skills/obsidian-cli/references/command-reference.md`

## Implementation Steps (Condensed from Documentation)

1. **Enable Obsidian CLI**
   - Settings → Command line interface → Toggle ON
   - Obsidian desktop app must be running

2. **Choose your CLI / agent**
   - For Claude Code: `/plugin marketplace add https://github.com/pablo-mano/Obsidian-CLI-skill`
   - For Cursor: copy skill folder to `~/.cursor/skills/obsidian-cli`
   - For Cortex Code: `/skill add https://github.com/pablo-mano/Obsidian-CLI-skill.git`
   - For Copilot: paste `SKILL.md` into `.github/copilot-instructions.md`
   - For Windsurf: split `SKILL.md` and `command-reference.md` into `.windsurf/rules/`
   - For Nanoclaw/Openclaw: copy to `skills/obsidian-cli` at project root
   - For generic agents: paste `SKILL.md` body into system prompt

3. **Invoke the skill**
   - Describe the task naturally (e.g., *"add this to my daily note"*)
   - Or prefix explicitly: `$obsidian-cli append to today's daily note: "…"`
   - Or enable strict mode in your agent settings

4. **Troubleshoot if needed**
   - Verify Obsidian is running
   - Check PATH contains `obsidian` binary
   - For Windows: use normal-privilege terminal (not admin)
   - For Linux: ensure `PrivateTmp=false` in systemd service if headless

## Relationships

- **SOURCES** [[claude-code|Claude Code — General Purpose Coding Agent]] — Installation example for Claude Code plugin system
- **SOURCES** [[obsidian-notebooklm|Synthesis — Obsidian + NotebookLM — Persistent Knowledge Base]] — Shared Obsidian integration patterns
- **ENABLES** [[openclaw|Openclaw — Sovereign AI Agent Platform]] — Openclaw loads skills from `skills/` using `SKILL.md`
- **SOURCES** [[nanoclaw|Nanoclaw — Lightweight Agent Framework]] — Nanoclaw uses same skill format
- **SOURCES** [[cortex-code|Cortex Code — LLM Agent Platform]] — Cortex `/skill add` integration pattern

## Key Takeaways

1. **130+ Obsidian commands in one skill** — Files, daily notes, search, properties, tags, tasks, links, bookmarks, templates, plugins, sync, themes, snippets, commands, bases, history, workspace, diff, developer tools, vault operations
2. **Free for all users** — Obsidian v1.12+ is free; no Catalyst license required
3. **Multiple CLI integrations** — Claude Code, Cursor, Cortex Code, Copilot, Windsurf, Nanoclaw, Openclaw, and generic agents all supported
4. **Platform-specific gotchas documented** — Windows admin-privilege, Linux systemd `PrivateTmp`, snap confinement
5. **Automatic activation with explicit fallback** — Skill triggers naturally on vault-related requests; explicit prefix (`$obsidian-cli`) when needed
6. **`SKILL.md` is universal format** — Plain Markdown works with any agent accepting custom instructions

## References

- GitHub repository: <https://github.com/pablo-mano/Obsidian-CLI-skill>
- Obsidian CLI docs: <https://help.obsidian.md/Command+line+interface>
- Obsidian download: <https://obsidian.md/download>
- SKILL.md format: `skills/obsidian-cli/SKILL.md`
- Command reference: `skills/obsidian-cli/references/command-reference.md`

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
