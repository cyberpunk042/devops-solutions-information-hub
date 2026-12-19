---
title: "Synthesis — StepanKropachev/obsidian-pm: Full-Featured Project Management Natively in an Obsidian Vault (Table · Gantt · Kanban over plain Markdown + YAML)"
aliases:
  - "Synthesis — StepanKropachev/obsidian-pm"
  - "Obsidian PM Source Synthesis"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: stepankropachevobsidian-pm
    type: documentation
    url: https://github.com/StepanKropachev/obsidian-pm
    file: raw/articles/stepankropachevobsidian-pm.md
    ingested: 2026-05-15
    description: "Deep fetch of StepanKropachev/obsidian-pm: README + CHANGELOG (1.0.0-beta 2026-03-30 → 1.4.0 2026-04-29 + unreleased). Remaining captured file (pnpm-lock.yaml) is build metadata with no knowledge content."
tags:
  - obsidian-pm
  - project-management
  - obsidian
  - markdown
  - yaml-frontmatter
  - gantt
  - kanban
  - local-first
  - no-lock-in
  - plain-text
  - time-tracking
relationships:
  - verb: RELATES TO
    targets:
      - obsidian-knowledge-vault
  - verb: PARALLELS
    targets:
      - obsidian-skills-ecosystem
  - verb: COMPARES TO
    targets:
      - plane
---

# Synthesis — StepanKropachev/obsidian-pm: Full-Featured Project Management Natively in an Obsidian Vault (Table · Gantt · Kanban over plain Markdown + YAML)

## Summary

**obsidian-pm** (Project Manager for Obsidian, by StepanKropachev) is an MIT-licensed Obsidian plugin that puts full-featured project management inside the vault itself: projects and tasks are plain `.md` files with YAML frontmatter in a configurable folder (default `Projects/`), rendered through three switchable views — a sortable/filterable **Table** with inline editing and bulk actions, an interactive **Gantt** with draggable/resizable bars, dependency arrows, diamond milestones and a today-line, and a status-grouped **Kanban** with drag-and-drop. Feature depth goes well beyond checkboxes: nested subtasks to any depth, blocking/dependent links with cycle detection, zero-duration milestones, recurring tasks, time estimates + logs with progress bars, due-date notifications, custom per-project fields (text/number/date/select/multi-select/person/checkbox/URL), custom statuses and priorities, saved views, a global team roster, archive, undo/redo, and a notes-as-tasks importer (`pm-project: true` frontmatter also promotes a note to a project). Collaboration is deliberately file-based — "the vault is the database": Git, Obsidian Sync, iCloud, Dropbox, and Syncthing all work with no extra setup, conflicts surface as ordinary Markdown conflicts, and there is **no real-time multi-user editing**. The plugin requires Obsidian ≥1.4.0, installs via BRAT or manual copy of `main.js`/`manifest.json`/`styles.css`, and the wiki's 2026-05-09 frontier comparison already classifies it as the frontier candidate for the **T2 "PM-in-Vault"** type (plain-Markdown PM without external services or vendor lock-in).

> [!info] Reference card
> **Plugin:** Project Manager for Obsidian (StepanKropachev/obsidian-pm) · **License:** MIT · **Requires:** Obsidian ≥ 1.4.0 (desktop + mobile) · **Data:** Markdown + YAML frontmatter, default folder `Projects/`, task flag `pm-task: true`, project flag `pm-project: true` · **Views:** Table · Gantt · Kanban · **Stack:** TypeScript, tsdown, oxlint/oxfmt, vitest, eslint-plugin-obsidianmd · **Status at capture:** v1.4.0 (2026-04-29) + active unreleased section · **Install:** BRAT beta plugin or manual three-file copy

## Key Insights

### 1. The data model is the pitch: plain text as the database

Every task is one `.md` file; every property lives in frontmatter. The README's canonical example:

```yaml
---
pm-task: true
title: "Ship v1.0"
status: in-progress
priority: high
due: "2026-04-01"
progress: 60
assignees: ["alice", "bob"]
tags: ["launch"]
dependencies: ["task-abc123"]
---
Task description in Markdown goes here.
```

The consequence chain is the whole product thesis: portable, searchable, version-controllable, "no lock-in, ever"; anything that syncs the vault syncs projects; conflicts resolve like any other Markdown file. The task property table spans title/description (rich Markdown body, with `[[` wikilinks and interactive checkboxes in descriptions), type (Task/Subtask/Milestone), status (To do → In progress → Blocked → In review → Done / Cancelled), priority (Critical → Low), start/due dates, 0–100% progress, time estimates and logs, assignees, tags, subtasks, dependencies, recurrence, and custom fields.

> [!tip] Why this belongs in this wiki
> obsidian-pm is the same architectural bet as the LLM Wiki pattern this vault uses: knowledge and workflow state as plain Markdown files that tools and agents can read and write, with the application layer (Obsidian views, or an agent) as a lens over the data rather than the owner of it. The wiki's own `wiki/backlog/` epics/modules/tasks are Markdown files with frontmatter — obsidian-pm is that structure productized with Gantt/Kanban rendering. It is the T2 frontier reference in [[assistant-platforms-and-frameworks-frontier-comparison-claude-os-obsidian-pm-multica-openclaw-command-center-2026-05-09|the assistant-platforms frontier comparison]].

### 2. Scheduling intelligence: smart scheduling with cycle detection

The Gantt is not decoration — dragging a bar reschedules, resizing adjusts duration, and **auto-schedule** shifts dependent tasks when a blocker moves ("Cycles are refused"; the dependency picker filters out cycles; dependent tasks historically losing one day per reschedule was a fixed bug, 1.2.0). Gantt zoom spans day→quarter, milestones render as diamonds, a today-line orients, and completed/cancelled tasks can be hidden (later via a Status filter, with automatic migration of the old `ganttHideDone` setting in the unreleased section). Kanban groups by status, supports subtasks as their own draggable cards (1.3.0), and shows priority/assignees/tags at a glance (4th+ assignees shown as `+N` after an unreleased fix).

### 3. Import path: notes become tasks, notes become projects

Two migration affordances matter for vault-native PM: **Import notes as tasks** (command palette; multi-file picker; choose default status/priority; move or copy into the task folder; already-imported notes skipped; auto-targets the open project view) and **Open current file as project** (any note with `pm-project: true` in frontmatter). In 1.4.0 the auto-open-on-click behavior was deliberately made non-default (a breaking change) in favor of the explicit command — plugin behavior yieldling to user muscle memory.

### 4. Release cadence and the solo-maintainer contribution contract

The CHANGELOG shows a fast, steady arc: 1.0.0-beta (2026-03-30) → first stable 1.1.0 (2026-04-08) → 1.2.0/1.3.0 (April 2026, custom statuses, undo for Gantt drags, auto-scheduling, import) → 1.4.0 (2026-04-29) → an active Unreleased section (search/filters/saved views above every view, per-project filter persistence, Obsidian-theme-aware styling via CSS variables, "Open as note" button, screenshot/drag-drop into task descriptions saved to the attachments folder and embedded as `![[...]]`).

The README's contributing rules are themselves a notable governance artifact: issue-first for anything non-trivial, **"No AI-generated bulk code"** (massive AI-generated PRs are refused; code must be human-readable, minimalistic, style-matching), strict CI (`pnpm check`, `pnpm check:submission`, `pnpm test` — TypeScript 6, oxlint/oxfmt, vitest), and single-issue-scoped PRs. A one-person spare-time maintainer using explicit anti-slop gates to keep a public plugin codebase manageable — a live instance of the wiki's own "generated artifacts have generators / no bulk unreviewed writes" stance, applied to community contributions.

> [!warning] Limits worth stating plainly
> No real-time multi-user editing (two people editing one task = a Markdown sync conflict); notifications are local per person; team features are assignment + filtering, not collaboration infrastructure. The comparison page's T2 row already names this trade-off: it solves "PM tools that own your data" but is "constrained to one-vault context".

## Deep Analysis

### Where obsidian-pm sits in the assistant-platform taxonomy

The wiki's 2026-05-09 frontier comparison defines four assistant-platform types; obsidian-pm is the named frontier for **T2 — PM-in-Vault (plain Markdown PM)**: project management without external services or vendor lock-in, data staying in the vault as `.md` files, versus T1 memory layers (Claude OS), T3 multi-agent orchestration (Multica), and T4 assistant mission-control UIs (OCMC). Its nearest conventional-data cousin in this vault's coverage is [[plane|Plane]] — an open-source (AGPL-3) server-backed PM platform: Plane owns a database and offers real multi-user collaboration; obsidian-pm owns nothing and offers vault-native portability at the cost of real-time editing. For an operator whose whole stack is Markdown-first (this wiki, OpenArms, the six-file context methodology), obsidian-pm is the low-friction way to get Gantt/dependency views over work items that agents can also read and edit as files.

### The unreleased section as a design-direction signal

The Unreleased changelog block (fetched 2026-05-15) shows three consistent directions: (1) **Obsidian-native theming** — hardcoded purple replaced by Obsidian CSS variables (accent, near/overdue colors, badges, avatars), native button rendering, lucide icons; (2) **filter/search promotion** — the search box, filters, and saved views lifted above every view (not just Table), with per-project persistence across reloads and view-mode memory; (3) **description richness** — wikilink-capable, checkbox-interactive task bodies, screenshot drag-drop with `![[...]]` embedding. The plugin is converging on being a first-class Obsidian citizen rather than a bolted-on app — which is exactly what makes it the T2 frontier reference.

## Relationships

- RELATES TO: [[obsidian-knowledge-vault|Obsidian Knowledge Vault]] — obsidian-pm extends the vault-as-database pattern from notes to structured project state
- PARALLELS: [[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]] — both deepen Obsidian as an agent-legible platform (skills teach agents the formats; obsidian-pm defines structured task formats agents could drive)
- COMPARES TO: [[plane|Plane]] — vault-native plain-Markdown PM (no server, no real-time multi-user) vs server-backed PM platform (database, collaboration, AGPL-3)
- CONTEXT: [[assistant-platforms-and-frameworks-frontier-comparison-claude-os-obsidian-pm-multica-openclaw-command-center-2026-05-09|Comparison — Assistant Platforms & Frameworks Frontier (2026-05-09)]] — obsidian-pm is the named T2 (PM-in-Vault) frontier candidate

## Backlinks

[[obsidian-knowledge-vault|Obsidian Knowledge Vault]]
[[obsidian-skills-ecosystem|Obsidian Skills Ecosystem]]
[[plane|Plane]]
[[Comparison — Assistant Platforms & Frameworks Frontier (2026-05-09)]]
