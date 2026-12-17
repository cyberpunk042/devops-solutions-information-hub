---
title: "2026-05-09 Operator Directive (Turn 8): Common Cross-Project State Surface — .cursor/ Folder, /view + /questions, Auto-Regeneration"
type: source-synthesis
domain: cross-domain
subdomain: cross-project
status: synthesized
confidence: high
maturity: seed
priority: P2
created: 2026-05-09
updated: 2026-12-15
last_reviewed: 2026-12-15
sources:
  - id: operator-directive-2026-05-09-turn-8
    type: note
    url: "https://github.com/cyberpunk042/sovereign-os/blob/main/raw/notes/2026-05-09-operator-directive-common-cross-project-cursor-surface-folder-for-view-questions-vision-focus-trace-with-auto-regeneration-from-assistants.md"
    file: raw/notes/2026-05-09-operator-directive-common-cross-project-cursor-surface-folder-for-view-questions-vision-focus-trace-with-auto-regeneration-from-assistants.md
    description: "Operator directive 2026-05-09 (turn 8) — common cross-project state surface (.cursor/ folder) for /view + /questions + tracking; root-ghostproxy alignment; auto-regeneration by assistants"
    ingested: 2026-05-09
tags: [operator-directive, sacrosanct, verbatim, common-cross-project-surface, cursor-files-pattern, gitignored-state-folder, view-questions-vision-mission-tracking, auto-regenerated-by-assistants, root-ghostproxy-propagation-alignment]
---

# 2026-05-09 Operator Directive (Turn 8): Common Cross-Project State Surface

**Date:** 2026-05-09  
**Type:** Operator directive (verbatim + decomposition)  
**Domain:** Cross-project methodology / shared infrastructure  

---

## Summary

Operator directive turn 8 establishes a common cross-project state-surface pattern:

1. **Common state folder (`.cursor/`)** — A gitignored, per-system folder accessible by `/view`, `/questions`, and other commands. Contains snapshot files for vision, status, tracking, progress, focus, mission, and more.

2. **Root-ghostproxy alignment** — The slash commands (`/view`, `/questions`) are root-propagated; the state folder exists to serve them. The `/opt` repository's job is to host the state folder and its content, not to author the slash commands themselves.

3. **Auto-regeneration** — The state folder content is regenerated periodically (via CRON) from project sources. It is a runtime cache, not persistent state.

---

## Verbatim Directive

> *"continue and also:
> maybe we can have a common user surface accross project so that for instance if I want to see the state of the progress I can see the snapshot of the /view (you dont know about yet) and /questions (you probably dont know about yet either) but that allow me to see where we are and see if there are pending question and even enter mode like a interactive mode to solve the questions, well if all Agent mode and AI Assistant mode and platform driven agent can know and agrees on this and if the global commands that will be imposed globally from root-ghostproxy and align all this we will be able to have a common surface not only for the Wiki LLM and PM inside it but also the vision / status / tracking / current trace and progress and focus and mission and etc that can also be regenerated / updates sometimes even automatically. This folder can possibly be a gitignored folder so that we are aware its a temp folder that we dont necessarily manage directly and that its more about managing for on one system, not accross multiple computer. This also avoid git conflict. this overlap a bit or connect ratther with the cursor files of the root-ghostproxy."*

---

## Key Insights

1. **Common state folder** — The `.cursor/` folder is a gitignored, per-system runtime cache containing snapshot files. It is shared across projects (same structure, many repos) and serves as the backend for operator slash commands.

2. **Root-ghostproxy alignment** — The slash commands (`/view`, `/questions`) come FROM root-ghostproxy and propagate to all projects. The state folder (`/opt/.cursor/`) exists to serve these commands, not to implement them.

3. **Auto-regeneration** — The state folder content is regenerated periodically from project sources (wiki, git, backlog). It is temporary (gitignored) and recoverable.

---

## Scope (What /opt Authors)

| /opt-Territory | NOT /opt-Territory |
|---|---|
| The `.cursor/` folder structure | The `/view` slash command (root-propagated) |
| The state files inside (`view-snapshot.md`, `questions-snapshot.md`, `vision.md`, etc.) | The `/questions` slash command (root-propagated) |
| The regeneration tool (`tools/state.py` or similar) | Cross-project state propagation logic (root-ghostproxy's job) |
| `.gitignore` entry for `.cursor/` | Global command conventions (root-propagated) |
| `wiki/spine/standards/cursor-state-folder-standards.md` (the convention as knowledge) | The slash-command implementations themselves |
| `.assistant/_global/cron.yaml` job for periodic regeneration | |

---

## Relationships

- BUILDS ON: [[2026-05-09-operator-correction-turn-7-not-done-til-script-spawns-live-assistant-with-multi-surface-cron-and-command-equivalents|turn 7 directive]] (the lifecycle management system)
- EXTENDS: [[[[.assistant/|`.assistant/` infrastructure]] with a sibling `.cursor/` (project-state runtime cache)]]
- ALIGNS WITH: [[[[root-ghostproxy cursor-files convention|root-ghostproxy cursor-files convention]] (operator-stated)]]
- ENABLES: [[[[/view|operator's /view slash command]] and [[/questions|operator's /questions slash command]] to render against /opt's state quickly]]

---

## Backlinks

[[turn 7 directive]]
[[`.assistant/` infrastructure]]
[[root-ghostproxy cursor-files convention]]
[[operator's /view slash command]]
