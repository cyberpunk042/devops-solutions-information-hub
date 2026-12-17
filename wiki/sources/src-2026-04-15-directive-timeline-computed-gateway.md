---
title: "Operator Directive — Computed Timeline as a Gateway Command"
type: source-synthesis
domain: devops
status: synthesized
confidence: high
maturity: growing
created: 2026-04-15
updated: 2026-12-14
sources:
  - id: 2026-04-15-directive-timeline-computed-gateway
    type: note
    file: raw/notes/2026-04-15-directive-timeline-computed-gateway.md
    ingested: 2026-04-15
tags:
  - operator-directive
  - gateway
  - timeline
  - computed-view
  - cross-project
  - scope
---

# Synthesis: Computed Timeline as a Gateway Command

## Summary

The operator directed implementation of a **computed timeline** feature— a gateway command that dynamically generates a chronological view of project activity across one or more projects, without storing pre-computed artifacts. The design emphasizes position-aware scope semantics (`self`, `brain`, `all`, or explicit project names), reuses existing data readers, and defaults to a 7-day window for operational practicality. The timeline computes events from commits, lessons/patterns/decisions/syntheses/concepts, epics/tasks, directives, sessions/handoffs, using the sister-projects registry as the source of truth for "what projects exist." MCP exposure and CLI shape are specified, with Phase 1 adding delta-event enhancements for fields that show progress.

## Key Insights

- **Computed vs stored**: The directive explicitly rejects manual digests or pre-stored artifacts in favor of on-demand computation from source of truth. Each invocation re-reads the source of truth.

- **Position-aware scope semantics**: `self` means the invoking project, `brain` means the declared second-brain (`research-wiki` from sisters, `self == brain` from wiki itself), and explicit project names can be composed via comma-separated lists.

- **Registry as source of truth**: The brain's `sister-projects.yaml` registry defines "what projects exist"; sisters consume it via MCP or source_resolver and don't duplicate it locally.

- **Delta-event enhancement**: For fields that show progress (e.g., epic readiness, task stages_completed, page maturity), the timeline emits delta events in addition to snapshot events to highlight change over time.

- **Default 7-day window**: The most common operator question is "what happened this week," so the default time window is 7 days.

- **No-caps for full content**: The `--full-content` flag surfaces the entire event body; default output is title+subject+signal preview to limit token burn.

## Relationships

- [[Operator directive — brain vs second-brain no-slop]] — related directive on second-brain vs self positioning
- [[Operator directive — portability absolute paths]] — related directive on path handling
- [[OpenArms correction health lint page type]] — OpenArms health-check directive
- [[OpenArms correction hook count]] — OpenArms hook-count directive
- [[Timeline computed gateway CLI]] — CLI shape specification for the gateway command

## What the Directive Says

> "we should be able to see a timeline. can we compute such a thing ? I would like to see the evolutions of each repo / projects and see them in time and be able to look at the lessons for example and aggregate them all in a timeline and such."

> "not a manual timeline silly... a computed one, one demand, with the given arguments, like the rest via the gateway... you can check only your project or you can check all sister projects."

The directive rejects manual digests or stored artifacts in favor of on-demand computation from source of truth.

## Core Concept

A **gateway command** that COMPUTES a timeline on demand from existing data across projects. No manual digest, no stored artifact. Computed each call from source of truth.

## Scope Model (Position-Aware, Set-Valued)

- `self` = the invoking project (resolved via `--wiki-root`)
- `brain` = the declared second-brain (resolved via `--brain`; `research-wiki` from sisters, `self == brain` from wiki itself)
- `all` = every project in the brain's registry (brain + all sisters)
- Explicit names: `openarms`, `openfleet`, `aicp`, etc.
- **Set-valued** via comma: `--scope self,brain,openarms` composes freely; duplicates collapse.

### Default Scope by Caller

- From the brain: `self` (just the wiki's own activity)
- From a sister: `self,brain` (sister + its backup config source)

## What Sources the Timeline Reads Per Project

Uniform across scopes, reusing existing readers:

| Event type | Source |
|---|---|
| commit | `git log` per project root |
| lesson / pattern / decision / synthesis / concept | `wiki/**/*.md` frontmatter `created` / `updated` |
| epic / task | `wiki/backlog/**/*.md` frontmatter + stage transitions |
| directive | `raw/notes/YYYY-MM-DD-*.md` |
| session / handoff | `docs/SESSION-*.md` (wiki) or `log/YYYY-MM-DD-*.md` (sisters) |

Cross-project paths resolved via the existing `sister-projects.yaml` registry.

## CLI Shape

```
python3 -m tools.gateway timeline
    [--scope LIST]                 # default: self (from brain) or self,brain (from sister)
    [--since DATE|DURATION]        # default: 7d
    [--until DATE|DURATION]
    [--type LIST]                  # lesson,pattern,decision,synthesis,epic,task,session,directive,commit
    [--group-by date|project|type] # default: date
    [--format markdown|json]
    [--full-content]               # no-caps: include full event body
    [--wiki-root PATH] [--brain PATH]
```

MCP exposure: `wiki_gateway_timeline(scope, since, until, types, group_by, format, full_content)`.

## Delta-Event Enhancement (Phase 1)

For fields that show progress, emit delta events in addition to snapshot events:

- Epic `readiness: 45 → 70` → its own timeline event
- Task `stages_completed: document,design → document,design,scaffold` → its own timeline event
- Page `maturity: seed → growing` → its own timeline event

Snapshot events (plain `updated`) for anything else.

## Standing Rules Going Forward

1. **Timeline is computed, not stored.** No `wiki/timeline/` artifacts. Each invocation re-reads source of truth.
2. **Scope semantics are position-aware.** `self` means the invoker; `brain` means the declared second-brain.
3. **Registry stays at the brain.** Sisters consume the brain's `sister-projects.yaml` via MCP or source_resolver; they don't duplicate it locally.
4. **Default time window 7 days.** Operator's most common question is "what happened this week."
5. **No-caps applied.** `--full-content` flag surfaces the entire event body; default is title+subject+signal preview.
