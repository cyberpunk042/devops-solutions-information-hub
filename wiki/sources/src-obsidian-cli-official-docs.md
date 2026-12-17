---
title: "Synthesis — Obsidian CLI — Official Documentation"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: obsidian-cli-official
    type: documentation
    url: https://help.obsidian.md/cli
    file: raw/articles/obsidian-cli-official-docs.md
    description: "Official Obsidian CLI documentation covering 130+ commands for scripting, automation, and integration. Supports both single-command and interactive TUI modes."
    ingested: 2026-04-08
tags: [obsidian, cli, automation, scripting, tui, vault-management, agent-tools]
---

# Synthesis — Obsidian CLI

## Summary

The Obsidian CLI is a first-party command-line interface shipping with Obsidian v1.12.7+ that exposes the full power of the Obsidian application to the terminal. It provides over 130 commands across 15 categories — file operations, search, links, tags, properties, tasks, daily notes, plugins, sync, publish, themes, workspaces, developer tools, and more. It supports both single-command execution for scripting and an interactive Terminal User Interface (TUI) with autocomplete, command history, and reverse search (Ctrl+R). The CLI requires the Obsidian desktop app to be running (auto-launches if not) and communicates via IPC, making it the canonical bridge between AI agents, shell scripts, cron jobs, and Obsidian vaults.

## Key Insights

### 1. Two Execution Modes

- **Single-command mode**: `obsidian <command>` for scripting and automation
- **TUI mode**: Run `obsidian` alone for interactive exploration with autocomplete, history, and Ctrl+R reverse search

### 2. Vault and File Targeting

- Default vault: current working directory or active vault
- Override vault: `vault=<name>` or `vault=<id>` as first parameter
- File targeting: `file=<name>` (wikilink-style) or `path=<path>` (exact)

### 3. Structured Output

Many commands support `format=json|csv|tsv|md` output, making results parseable by scripts and downstream tools. The `--copy` flag sends output to clipboard.

### 4. Command Categories

| Category | Examples | Automation Value |
|----------|----------|-----------------|
| Search & Analysis | search, backlinks, links, orphans, deadends | High — graph intelligence |
| File Operations | create, read, append, move, rename | High — content pipeline |
| Properties | property:set, property:read, property:remove | High — metadata automation |
| Tasks | tasks, task toggle | Medium — PM integration |
| Plugins | plugin:install, plugin:enable, plugin:disable | Medium — vault setup |
| Sync/Publish | sync, publish:add, publish:status | Medium — deployment pipeline |
| Developer | eval, dev:cdp, dev:screenshot | Low (niche) — debugging |

## The Complete Command Reference

### General
- `help [command]`, `version`, `reload`, `restart`

### Bases (Database)
- `bases`, `base:views`, `base:create`, `base:query [format=json|csv|tsv|md|paths]`

### Bookmarks
- `bookmarks [format=json|tsv|csv]`, `bookmark [file] [subpath] [folder]`

### Commands & Hotkeys
- `commands [filter=prefix]`, `command id=<id>`, `hotkeys`, `hotkey id=<id>`

### Daily Notes
- `daily`, `daily:path`, `daily:read`, `daily:append content=<text>`, `daily:prepend content=<text>`

### File History
- `diff [from=n] [to=n]`, `history`, `history:list`, `history:read [version=n]`, `history:restore version=n`, `history:open`

### Files & Folders
- `file`, `files [folder] [ext]`, `folder path=<path>`, `folders`, `open`, `create [template]`, `read`, `append content=<text>`, `prepend content=<text>`, `move to=<path>`, `rename name=<name>`, `delete [permanent]`

### Links & References
- `backlinks [format=json|tsv|csv]`, `links`, `unresolved`, `orphans`, `deadends`

### Outline
- `outline [format=tree|md|json]`

### Plugins
- `plugins [filter=core|community]`, `plugins:enabled`, `plugins:restrict [on|off]`, `plugin id=<id>`, `plugin:enable id=<id>`, `plugin:disable id=<id>`, `plugin:install id=<id>`, `plugin:uninstall id=<id>`, `plugin:reload id=<id>`

### Properties
- `aliases`, `properties [format=yaml|json|tsv]`, `property:set name=<n> value=<v>`, `property:remove name=<n>`, `property:read name=<n>`

### Publish
- `publish:site`, `publish:list`, `publish:status`, `publish:add`, `publish:remove`, `publish:open`

### Random Notes
- `random`, `random:read`

### Search
- `search query=<text> [limit=n] [format=text|json]`, `search:context query=<text>`, `search:open`

### Sync
- `sync [on|off]`, `sync:status`, `sync:history`, `sync:read version=n`, `sync:restore version=n`, `sync:open`, `sync:deleted`

### Tags
- `tags [sort=count] [format=json|tsv|csv]`, `tag name=<tag>`

### Tasks
- `tasks [status=char] [done] [todo] [daily] [format=json|tsv|csv]`, `task ref=<path:line> [toggle]`

### Templates
- `templates`, `template:read name=<name> [resolve]`, `template:insert name=<name>`

### Themes & Snippets
- `themes`, `theme`, `theme:set name=<name>`, `theme:install name=<name>`, `theme:uninstall name=<name>`, `snippets`, `snippets:enabled`, `snippet:enable name=<name>`, `snippet:disable name=<name>`

### Unique Note
- `unique [name] [content]`

### Vault
- `vault [info=name|path|files|folders|size]`, `vaults`

### Web
- `web url=<url>`

### Word Count
- `wordcount [words] [characters]`

### Workspace
- `workspace [ids]`, `workspaces`, `workspace:save name=<name>`, `workspace:load name=<name>`, `workspace:delete name=<name>`, `tabs [ids]`, `tab:open`, `recents`

### Developer
- `devtools`, `dev:debug [on|off]`, `dev:cdp method=<CDP.method>`, `dev:errors [clear]`, `dev:screenshot [path=filename]`, `dev:console [limit=50] [level=log|warn|error]`, `dev:css selector=<css>`, `dev:dom selector=<css>`, `dev:mobile [on|off]`, `eval code=<javascript>`

## Platform Setup

- **Windows:** Requires terminal redirector (`Obsidian.com`); adds CLI to PATH
- **macOS:** Creates symlink at `/usr/local/bin/obsidian`; needs admin privileges
- **Linux:** Copies binary to `~/.local/bin/obsidian`; requires PATH configuration

**Common requirement:** Settings > General > Enable "Command line interface" + restart terminal.

## Limitations

- Requires running Obsidian app (use Obsidian Headless for app-free sync)
- `file=` fails if multiple files share same name; use `path=` instead
- Move/rename auto-update links only if setting enabled

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Obsidian CLI — Official Documentation |
> | **URL** | https://help.obsidian.md/cli |
> | **Type** | Official documentation |
> | **Fetched** | 2026-04-08 |

## Relationships

- **ENABLES** [[obsidian-cli]] — Provides the full command reference for the Obsidian CLI concept page
- **SOURCES** [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] — Core CLI reference for vault management
- **SOURCES** [[wiki-event-driven-automation|Wiki Event-Driven Automation]] — CLI commands enable event-driven vault ops
- **RELATES TO** [[notebooklm-py-cli|notebooklm-py CLI]] — Compare CLI design patterns across tools
- **PARALLELS** [[claude-code-skills|Claude Code Skills]] — CLI as an alternative to in-app agent tools

## Key Takeaways

1. **Full app parity** — "Anything you can do in Obsidian you can do from the command line"
2. **Two modes for different use cases** — Single-command for scripts, TUI for exploration
3. **Structured output** — JSON/TSV/CSV support enables pipeline integration
4. **Vault targeting** — Multi-vault scripting via `vault=` parameter
5. **Agent integration** — CLI is the canonical bridge between AI agents and Obsidian vaults

## Implementation Guidance

Organizations should:
- Prefer `path=` over `file=` when filenames aren't unique
- Use `format=json` for machine-readable results in automation
- Enable CLI in Obsidian settings before first use
- Configure PATH (`~/.local/bin` on Linux, `/usr/local/bin` on macOS) after installation
- On WSL2, invoke the Windows CLI via `/mnt/c/.../Obsidian.com` for cross-OS vault access

## References

- Original: https://help.obsidian.md/cli
- Obsidian CLI concept page: [[obsidian-cli]]
