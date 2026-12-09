---
title: "Synthesis — StepanKropachev/obsidian-pm — Project Manager for Obsidian"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: stepankropachev-obsidian-pm
    type: documentation
    url: https://github.com/StepanKropachev/obsidian-pm
    file: raw/articles/stepankropachevobsidian-pm.md
    description: "Full-featured project management plugin for Obsidian storing data as plain Markdown with YAML frontmatter — Table views, Gantt charts, Kanban boards, custom fields, time tracking, smart scheduling."
    author: StepanKropachev
    published: 2026-04-08
    ingested: 2026-05-15
tags:
  - obsidian
  - project-management
  - plain-text-workflows
  - gantt-charts
  - kanban
  - time-tracking
  - task-management
---

# Synthesis — StepanKropachev/obsidian-pm — Project Manager for Obsidian

## Summary

[[StepanKropachev/obsidian-pm]] is a **full-featured project management plugin** for [[Obsidian]] that stores projects and tasks as plain Markdown files with YAML frontmatter. It provides three interactive views (Table, Gantt, Kanban), custom fields, time tracking, dependencies, milestones, recurring tasks, and smart scheduling — all without external services, sync subscriptions, or cloud lock-in.

## Key Insights

**1. Three complementary views on the same data.**

The plugin supports Table (sortable, filterable grid with bulk actions), Gantt (interactive timeline with draggable bars and dependency arrows), and Kanban (card-based board grouped by status). All views share the same underlying data — switching views instantly reflects changes.

**2. Plain-text data ensures portability and version control.**

Projects and tasks live as `.md` files in a configurable vault folder (default: `Projects/`). Any sync mechanism that works for Obsidian (Git, Obsidian Sync, iCloud, Dropbox, Syncthing) synchronizes projects automatically. Git conflicts appear as standard Markdown conflicts.

**3. Comprehensive task management with dependencies and scheduling.**

Tasks support subtasks to any depth, blocking/dependent links, milestones (zero-duration deliverables), recurring patterns (daily/weekly/monthly/yearly), time estimates and actual logging, and configurable due date notifications. The smart scheduler auto-adjusts dependent task dates when blockers shift and detects circular dependencies.

**4. Customizable without vendor lock-in.**

Custom fields (text, number, date, select, multi-select, person, checkbox, URL), custom statuses & priorities (edit labels, colors, icons), team rosters, and saved filter/sort combinations adapt the tool to your workflow. All customizations are stored alongside data — portable across vaults.

**5. Import and conversion workflows.**

Import existing vault notes as tasks in batch, creating tasks from Markdown files with optional move or copy to the project folder. Alternatively, add `pm-project: true` to any note's frontmatter and open it directly as a project.

## Technical Details

| Aspect | Detail |
|--------|--------|
| Minimum Obsidian version | 1.4.0 |
| Installation | Via BRAT plugin manager or manual copy to `.obsidian/plugins/project-manager/` |
| Data format | YAML frontmatter in Markdown files |
| Sync mechanism | Any Obsidian sync (Git, iCloud, Dropbox, Syncthing, etc.) |
| Real-time collaboration | None (sync conflicts resolve like Markdown notes) |

## Data Format

Tasks stored as Markdown files with required frontmatter:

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

## Maturity Notes

This synthesis covers the project as of ingestion (2026-05-15) based on README and CHANGELOG. Latest release: **1.4.0** (2026-04-29) includes duplicate task action, "Open current file as project" command, improved Gantt rendering, and theme-aware accent colors.

## See Also

- [[obsidian]]
- [[project-management]]
- [[plain-text-workflows]]

## Relationships

- **PROVIDES** [[project-management|Project Management]] — Full-featured task, project, and milestone tracking within Obsidian
- **RELATES TO** [[obsidian|Obsidian]] — Native plugin extending the Obsidian ecosystem
- **RELATES TO** [[plain-text-workflows|Plain-Text Workflows]] — All data stored as portable Markdown with YAML frontmatter
- **RELATES TO** [[gantt-charts|Gantt Charts]] — Interactive timeline with dependency visualization
- **RELATES TO** [[kanban|Kanban]] — Card-based board grouped by status
