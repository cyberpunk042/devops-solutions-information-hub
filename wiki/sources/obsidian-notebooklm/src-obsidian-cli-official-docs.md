---
title: "Synthesis — Obsidian CLI Official Documentation"
aliases:
  - "Synthesis — Obsidian CLI Official Documentation"
  - "Obsidian CLI Reference (official docs)"
type: source-synthesis
layer: 1
maturity: seed
domain: tools-and-platforms
status: synthesized
confidence: high
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: obsidian-cli-official-docs
    type: documentation
    url: https://help.obsidian.md/cli
    file: raw/articles/obsidian-cli-official-docs.md
    title: "Obsidian CLI — Official Documentation"
    ingested: 2026-04-08
tags:
  - obsidian
  - cli
  - vault-management
  - automation
  - scripting
  - command-reference
  - headless
  - ipc
relationships:
  - verb: extends
    targets:
      - Obsidian Knowledge Vault
  - verb: complements
    targets:
      - Synthesis — pablo-mano-Obsidian-CLI-skill
      - Synthesis — axtonliu-axton-obsidian-visual-skills
---

## Summary

Official reference documentation for the Obsidian CLI, the command-line interface that ships with Obsidian v1.12.7+ and lets you control Obsidian from the terminal for scripting, automation, and integration with external tools. It documents setup/registration per platform, the two interface modes (single-command and interactive TUI), vault and file targeting semantics, the complete command surface (~30 command families covering files, search, properties, tags, tasks, links, plugins, sync, themes, workspaces, Bases, history, and developer tools), and the key operational limitations — most importantly that the CLI drives a RUNNING Obsidian app (it does not work app-free except via the separate Obsidian Headless product for sync).

---

## Reference Card

> [!info] Obsidian CLI — Official Documentation
> - **What it is:** Command-line interface bundled with Obsidian v1.12.7+ ("anything you can do in Obsidian can be done from the command line")
> - **Source:** https://help.obsidian.md/cli (redirects to obsidian.md/help/cli)
> - **Interface:** `obsidian <command>` one-shots, or bare `obsidian` for a TUI with autocomplete, history, and Ctrl+R reverse search
> - **Constraint:** Requires the Obsidian app to be running (auto-launches if not active)

## Requirements & Setup

- Obsidian 1.12.7+ installer, with the app running (auto-launches if not active).
- Enable via **Settings > General > Enable "Command line interface"**, follow the registration prompts, and restart the terminal for PATH changes.
- Platform-specific PATH handling:
  - **Windows:** requires a terminal redirector (`Obsidian.com`) which adds the CLI to PATH.
  - **macOS:** creates a symlink at `/usr/local/bin/obsidian`; needs admin privileges.
  - **Linux:** copies the binary to `~/.local/bin/obsidian`; PATH must be configured manually.

## Targeting Model

> [!abstract] Vault & File Targeting
> - **Vault:** defaults to the current-working-directory vault or the active vault; override with `vault=<name>` or `vault=<id>` as the first parameter.
> - **File:** `file=<name>` resolves via wikilink logic; `path=<path>` is an exact path from the vault root.
>
> [!warning] `file=` fails if multiple files share the same name — use `path=` in that case. `move` and `rename` only auto-update inbound links if the corresponding Obsidian setting is enabled.

## Command Surface

The docs enumerate ~30 command families. Grouped:

| Area | Commands |
|------|----------|
| General | `help`, `version`, `reload`, `restart` |
| Files & folders | `file`, `files [folder] [ext]`, `folder`, `folders`, `open`, `create [template]`, `read`, `append`, `prepend`, `move`, `rename`, `delete [permanent]` |
| Daily notes | `daily`, `daily:path`, `daily:read`, `daily:append`, `daily:prepend` |
| Search | `search query=<text> [limit=n] [format=text\|json]`, `search:context`, `search:open` |
| Links & references | `backlinks`, `links`, `unresolved`, `orphans`, `deadends` |
| Properties | `aliases`, `properties`, `property:set`, `property:remove`, `property:read` |
| Tags | `tags [sort=count]`, `tag` |
| Tasks | `tasks [status=char] [done] [todo] [daily]`, `task ref=<path:line> [toggle]` |
| Templates | `templates`, `template:read [resolve]`, `template:insert` |
| Plugins | `plugins`, `plugins:enabled`, `plugins:restrict`, `plugin:enable/disable/install/uninstall/reload` |
| Sync | `sync [on\|off]`, `sync:status`, `sync:history`, `sync:read`, `sync:restore`, `sync:deleted` |
| History | `diff [from=n] [to=n]`, `history`, `history:list`, `history:read`, `history:restore`, `history:open` |
| Bases (database) | `bases`, `base:views`, `base:create`, `base:query [format=json\|csv\|tsv\|md\|paths]` |
| Bookmarks | `bookmarks`, `bookmark` |
| Commands & hotkeys | `commands [filter=prefix]`, `command id=`, `hotkeys`, `hotkey id=` |
| Themes & snippets | `themes`, `theme:set`, `theme:install/uninstall`, `snippets:enabled`, `snippet:enable/disable` |
| Workspace | `workspace`, `workspaces`, `workspace:save/load/delete`, `tabs`, `tab:open`, `recents` |
| Publish | `publish:site`, `publish:list`, `publish:status`, `publish:add/remove/open` |
| Misc | `random`, `random:read`, `unique`, `outline [format=tree\|md\|json]`, `wordcount`, `vault [info=…]`, `vaults`, `web url=` |
| Developer | `devtools`, `dev:debug`, `dev:cdp`, `dev:errors`, `dev:screenshot`, `dev:console`, `dev:css`, `dev:dom`, `dev:mobile`, `eval code=<javascript>` |

Notable details worth keeping:

- Many query-style commands accept `format=json|tsv|csv` for machine consumption — the key enabler for agent/script integration.
- `base:query` additionally supports `md` and `paths` output formats.
- The developer family includes raw CDP passthrough (`dev:cdp method=<CDP.method>`) and arbitrary JavaScript evaluation (`eval`), i.e. full escape hatches into the app.
- `delete` supports a `[permanent]` flag — destructive by default unless given.

## Limitations

> [!warning] Operational constraints from the official docs
> 1. **Requires a running Obsidian app.** For app-free sync scenarios, Obsidian points to the separate **Obsidian Headless** product — the CLI itself is not headless.
> 2. **`file=` is ambiguous** when multiple files share a name; use `path=` for exact targeting.
> 3. **Link updates on move/rename depend on a user setting** — scripts can't assume backlinks are rewritten.

## Key Insights

> [!tip] This is the primary-source companion to the community skill pages
> Where [[src-pablo-mano-obsidian-cli-skill|Synthesis — pablo-mano-Obsidian-CLI-skill]] documents the CLI *as packaged for AI agents* (130+ commands, IPC constraints, xvfb workarounds), this official doc is the vendor's own enumeration and is authoritative on setup, PATH mechanics per platform, targeting semantics (`vault=`/`file=`/`path=`), and the four documented limitations. Agent-facing pages should defer to this one for exact syntax and platform notes.

- The CLI's design posture — every listing command offering JSON/TSV/CSV/MD output — makes it a natural automation substrate for scripts and AI agents operating on a vault.
- The developer command family (`eval`, `dev:cdp`, `dev:screenshot`, `dev:console`) means the CLI is not just a file API; it can drive and inspect the full Electron app.
- The "app must be running" constraint is architectural: the CLI is a control plane over a live app, not an independent engine. Any headless automation story must go through Obsidian Headless (sync-only) or a virtual display.

## Open Questions

> [!question] Not answered by the official docs
> - Concurrency: the docs do not state whether multiple simultaneous CLI invocations are serialized or conflict. (Requires: external testing or Obsidian IPC documentation.)
> - Which "move/rename auto-update links" setting governs the behavior, and its default value. (Requires: Obsidian settings documentation.)
> - Exact feature/availability differences between Obsidian Headless and the app-backed CLI. (Requires: Obsidian Headless product documentation.)

## Relationships

- EXTENDS: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
- COMPLEMENTS: [[src-pablo-mano-obsidian-cli-skill|Synthesis — pablo-mano-Obsidian-CLI-skill]]
- COMPLEMENTS: [[src-axton-obsidian-visual-skills|Synthesis — axtonliu-axton-obsidian-visual-skills]]

## Backlinks

[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[src-pablo-mano-obsidian-cli-skill|Synthesis — pablo-mano-Obsidian-CLI-skill]]
[[src-axton-obsidian-visual-skills|Synthesis — axtonliu-axton-obsidian-visual-skills]]
[[src-obsidian-basic-formatting-syntax|Synthesis — Obsidian Basic Formatting Syntax]]
