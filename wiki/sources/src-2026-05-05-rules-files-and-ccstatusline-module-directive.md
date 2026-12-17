---
title: "2026-05-05 — Operator directive: rules files at /root + ccstatusline module before Suricata/PolarProxy"
type: source-synthesis
domain: cross-domain
status: draft
confidence: high
created: 2026-05-05
updated: 2026-12-15
sources:
  - id: 2026-05-05-rules-files-and-ccstatusline-module-directive
    type: raw-note
    file: raw/notes/2026-05-05-rules-files-and-ccstatusline-module-directive.md
tags: [directive, operator, rules-files, ccstatusline, module-ordering, backlog, sacrosanct]
---

# 2026-05-05 operator directive — rules files and ccstatusline module ordering

**Source:** `raw/notes/2026-05-05-rules-files-and-ccstatusline-module-directive.md`

## Summary

Operator directive establishing two backlog items: (1) rules files population at `/root/.claude/rules/`, and (2) a new "ccstatusline module" to be added before the M005 Suricata/PolarProxy feature module in the SFIF Features stream.

## Verbatim directive

> "have we done the rules files too ? normally its part of the process. what is there is propably only scafold files in /root. and the hooks an the cross project vision. we are also going to have a simpler module for ccstatusline custom widget so my claude code interface is better and we can even load different profile such as one that allow to see the selected-task, progress, stage and etc... + the obvious normal stuff  I need such as context and context usage and billing usage, 5h windows, 7d + tokens and etc... I am not saying do it now. I am saying this is one of the modules and it will be before suricata and polarproxy. continue. if you need to update the loop now you can too."

## Substance decomposition

### 1. Rules files status
- Operator confirms current `/root/.claude/rules/` contains only scaffold files and `words-are-sacrosanct.md`.
- Missing: the rest of the second-brain rules set.
- Action: port missing rules files from second brain to `/root/.claude/rules/`.

### 2. ccstatusline module directive
**Purpose:** "so my claude code interface is better."

**Functionality:**
- Custom widget for Claude Code status line.
- Loadable profiles (e.g., one that shows selected-task, progress, stage, etc.).
- "Normal" metrics: context, context usage, billing usage, 5h windows, 7d, tokens.

**Ordering:** Must be placed in the SFIF Features stream **before** M005 (Suricata/PolarProxy).

### 3. Action plan (readiness pass)
1. Log this directive verbatim — done (source file).
2. Port rules files from second brain to `/root/.claude/rules/`.
3. Add module page in `/root/wiki/backlog/modules/` for the ccstatusline module.
4. Place it in SFIF Features stream BEFORE M005.
5. Update `/root/CONTEXT.md` and relevant index pages.
6. Do NOT implement the ccstatusline functionality this iteration.

## No-conflate guard

- This is NOT a rejection of prior work.
- This is NOT a redirect away from "100% session work readiness."
- This IS additive: layered onto existing readiness work.

## Key Insights

1. Rules files at `/root/.claude/rules/` are partially populated — only scaffold files and `words-are-sacrosanct.md` exist; the remaining second-brain rules set must be ported.
2. A new "ccstatusline module" is required to improve the Claude Code interface with custom widgets and loadable profiles showing task status, progress, stage, context, billing usage, and token metrics.
3. The ccstatusline module must be ordered BEFORE M005 (Suricata/PolarProxy) in the SFIF Features stream.
4. This directive is additive and does NOT reject prior work or redirect away from "100% session work readiness."

## Relationships

[[2026-05-05-second-brain-co-evolution-strictness-graduation-and-self-arming-loop-permission]]
[[2026-04-08-directive-first-supermodel]]
[[SFIF-Features]]
[[module-ordering]]
[[rules-files]]
[[ccstatusline]]
