---
title: Obsidian CLI Skill for AI Coding Agents
source_id: src-pablo-manoobsidian-cli-skill
raw_path: raw/articles/pablo-manoobsidian-cli-skill.md
ingest_date: 2026-12-11
authors: null
publish_date: 2026-04-08
type: source-synthesis
url: https://github.com/pablo-mano/Obsidian-CLI-skill
domain: ecosystem-projects
status: draft
confidence: high
created: 2026-12-11
updated: 2026-12-11
sources:
  - id: obsidian-cli-github-2026
    type: documentation
    url: https://github.com/pablo-mano/Obsidian-CLI-skill
tags:
  - obsidian
  - cli
  - ai-agent
  - skill
  - automation
maturity: seed
---

# Obsidian CLI Skill for AI Coding Agents

The **Obsidian CLI** skill enables AI coding agents to interact with Obsidian vaults through the official Obsidian CLI (v1.12+), providing full control over notes, tasks, tags, links, plugins, sync, and developer tools. The skill is distributed as a `SKILL.md` file and is compatible with Claude Code, Cursor, Cortex Code, GitHub Copilot, Windsurf, Nanoclaw, Openclaw, and any LLM agent that supports custom system prompts.

---

## Summary

The Obsidian CLI skill provides 130+ commands across 16 major areas, enabling AI agents to perform comprehensive vault operations including reading/creating/editing notes, managing daily notes, searching, querying properties and tags, managing tasks and links, handling bookmarks and templates, installing plugins, syncing vaults, applying themes, and executing developer tools. The skill activates automatically when context indicates Obsidian vault operations or explicitly via the `$obsidian-cli` prefix in supported agents.

---

## Key Insights

- **Command coverage**: 130+ commands across 16 areas (files, daily notes, search, properties, tags, tasks, links, bookmarks, templates, plugins, sync, themes, snippets, commands, bases, history, workspace, diff, developer, vault).
- **Multi-agent compatibility**: Works with Claude Code (plugin), Cursor (skills), Cortex Code, GitHub Copilot, Windsurf, Nanoclaw, Openclaw, and any agent supporting custom instructions.
- **Cross-platform support**: macOS/Linux (automatic PATH), Windows (Obsidian.com redirector), headless Linux (xvfb + DISPLAY).
- **Installation flexibility**: Multiple install methods per agent (marketplace, direct clone, settings.json, URL-based).

---

## Relationships


---

## Core Capabilities

### Files
- `read`, `create`, `append`, `prepend`, `move`, `rename`, `delete`, `files`, `folders`, `file`, `random`

### Daily Notes
- `daily`, `daily:read`, `daily:append`, `daily:prepend`, `daily:path`

### Search
- `search`, `search:context` with scoping, limits, JSON output

### Properties
- `properties`, `property:read`, `property:set`, `property:remove`, `aliases`

### Tags
- `tags`, `tag` with counts and filtering

### Tasks
- `tasks`, `task` — query, filter, toggle

### Links
- `backlinks`, `links`, `unresolved`, `orphans`, `deadends`

### Bookmarks
- `bookmarks`, `bookmark`

### Templates
- `templates`, `template:read`, `template:insert`

### Plugins
- `plugins`, `plugin`, `plugin:enable/disable/install/uninstall`, `plugins:restrict`

### Sync
- `sync`, `sync:status`, `sync:history`, `sync:read`, `sync:restore`, `sync:deleted`

### Themes
- `themes`, `theme`, `theme:set`, `theme:install/uninstall`

### Snippets
- `snippets`, `snippets:enabled`, `snippet:enable/disable`

### Commands
- `commands`, `command`, `hotkeys`, `hotkey`

### Bases
- `bases`, `base:query`, `base:views`, `base:create`

### History
- `history`, `history:list`, `history:read`, `history:restore`

### Workspace
- `workspace`, `tabs`, `tab:open`

### Diff
- `diff`

### Developer
- `eval`, `dev:screenshot`, `dev:debug`, `dev:console`, `dev:errors`, `dev:css`, `dev:dom`, `devtools`

### Vault
- `vault`, `vaults`, `version`, `reload`, `restart`, `recents`, `outline`, `wordcount`

---

## Agent-Specific Integration

### Claude Code — Plugin (native)

**Marketplace install (recommended):**
```
/plugin marketplace add https://github.com/pablo-mano/Obsidian-CLI-skill
/plugin install obsidian-cli
```

**Direct plugin load:**
```bash
git clone https://github.com/pablo-mano/Obsidian-CLI-skill
claude --plugin-dir ./Obsidian-CLI-skill
```

**Persistent via `settings.json`:**
```json
{
  "plugins": {
    "obsidian-cli": {
      "source": { "source": "github", "repo": "pablo-mano/Obsidian-CLI-skill" }
    }
  }
}
```

### Cursor
```bash
git clone --depth 1 https://github.com/pablo-mano/Obsidian-CLI-skill /tmp/Obsidian-CLI-skill
mkdir -p ~/.cursor/skills
cp -r /tmp/Obsidian-CLI-skill/skills/obsidian-cli ~/.cursor/skills/
rm -rf /tmp/Obsidian-CLI-skill
```

### Cortex Code
```
/skill add https://github.com/pablo-mano/Obsidian-CLI-skill.git
```

### GitHub Copilot
Create `.github/copilot-instructions.md` in repo and paste `SKILL.md` body.

### Windsurf
Create `.windsurf/rules/obsidian-cli.md` and `obsidian-cli-reference.md` with rule activation.

### Nanoclaw
```bash
cp -r Obsidian-CLI-skill /path/to/nanoclaw/.claude/skills/obsidian-cli
```

### Openclaw
```bash
cp -r Obsidian-CLI-skill /path/to/openclaw/skills/obsidian-cli
```
Restart agent after copying.

---

## Quick Examples

### Append to today's daily note
```bash
obsidian daily:append content="- [ ] Review pull requests"
```

### Search vault and pipe to jq
```bash
obsidian search query="meeting notes" format=json | jq '.[].path'
```

### Vault health check
```bash
obsidian files total
obsidian tags counts sort=count
obsidian tasks
obsidian orphans
obsidian unresolved
```

### Create note from template
```bash
obsidian create path="projects/new-feature" template="project-template"
obsidian property:set path="projects/new-feature.md" name="status" value="planning"
obsidian property:set path="projects/new-feature.md" name="created" value="$(date -I)"
obsidian daily:append content="- Started [[projects/new-feature|New Feature]]"
```

---

## Prerequisites

- **Obsidian Desktop**: v1.12.0+ (available to all users, no Early Access or Catalyst license required)
- **CLI enabled**: Settings → Command line interface → Toggle ON
- **Obsidian running**: Desktop app must be running (CLI communicates over IPC)

### Platform notes

- **macOS / Linux**: `obsidian` binary added to PATH automatically
- **Windows**: Requires `Obsidian.com` redirector file; must run from normal-privilege terminal
- **Headless Linux**: Use `.deb` package (not snap); run under `xvfb` with `DISPLAY=:5`; set `PrivateTmp=false` for systemd

---

## Troubleshooting

| Problem | Cause | Fix |
|---|---|---|
| Empty output / hangs | Obsidian not running, or admin terminal (Windows) | Start Obsidian; use normal-privilege terminal |
| `command not found` | CLI not registered in PATH | Re-enable CLI in Settings; restart terminal |
| Unicode errors | Bug fixed in v1.12.2+ | Update Obsidian |
| Wrong vault targeted | Multi-vault ambiguity | Pass vault name as first argument |
| IPC socket not found (Linux) | `PrivateTmp=true` in systemd unit | Set `PrivateTmp=false` |
| Snap confinement errors | Snap restricts IPC | Use `.deb` package instead |
| `property:set` list value is string | CLI stores value as-is | Edit frontmatter directly or use `eval` |
| Colon+params exit 127 (missing `.com`) | Outdated installer | Reinstall from obsidian.md/download |
| Colon+params exit 127 (Git Bash) | Bash resolves `obsidian` to `.exe` | Create wrapper script in `~/bin` |

---

*Synthesized from raw/articles/pablo-manoobsidian-cli-skill.md (2026-04-08 ingest).*