---
title: "T051 — OpenCode Skill / Agent Format Audit (vs Claude Code)"
type: note
note_type: completion
layer: 0
domain: ai-models
status: draft
confidence: high
maturity: seed
created: 2026-12-23
updated: 2026-12-23
sources:
  - id: opencode-docs-agents
    type: online-docs
    url: https://opencode.ai/docs/agents/
    title: "OpenCode docs — Agents (V2)"
    ingested: 2026-12-23
  - id: opencode-docs-skills
    type: online-docs
    url: https://opencode.ai/docs/skills/
    title: "OpenCode docs — Skills (V2)"
    ingested: 2026-12-23
  - id: opencode-docs-build-plugins-server
    type: online-docs
    url: https://opencode.ai/docs/build/plugins/server
    title: "OpenCode docs — Building plugins / Server (hooks reference)"
    ingested: 2026-12-23
  - id: opencode-docs-tools
    type: online-docs
    url: https://opencode.ai/docs/tools/
    title: "OpenCode docs — Tools (V2)"
    ingested: 2026-12-23
  - id: e009-m003-skill-portability
    type: wiki
    file: wiki/backlog/modules/e009-m003-skill-portability.md
    title: "Parent module — E009 M003 Skill Portability"
  - id: local-claude-settings
    type: repository
    file: .claude/settings.json
    title: "This repo's live Claude Code hook config (comparison baseline)"
tags: [log, opencode, claude-code, skills, agents, hooks, harness-neutrality, e009, audit, t051]
---

# T051 — OpenCode Skill / Agent Format Audit

> [!info] Audit conditions — 2026-12-23 (evolution-agent, unattended)
> **The OpenCode binary is NOT installed on this host** (verified: `opencode` not on
> PATH, no `~/.config/opencode` or `~/.opencode` directories; T045 still draft).
> Per the operator's search-before-hedging directive
> (*"next time that happens you need to have searched online first"*), this audit was
> performed against the **canonical online docs** (opencode.ai, V2, fetched 2026-12-23,
> URLs in frontmatter) plus this repo's live Claude Code config as the comparison
> baseline. The task's live-binary Procedure (`opencode --help`, `~/.opencode/`
> inspection) remains owed by T045 once the binary lands; doc-level answers below are
> high-confidence and cited. Claude Code side reflects the actual `.claude/settings.json`
> + `.claude/hooks/` present in this repo (events: `PreToolUse`, `SessionStart`,
> `PostCompact`, `Stop`).

## Summary

OpenCode V2 has **two distinct concepts** where Claude Code has one: **Skills**
(reusable task instructions, `SKILL.md`) and **Agents** (named assistant profiles with
prompt + model + permissions). Critically for E009 M003: **OpenCode reads
`.claude/skills/` directories natively as a compatibility source** — a translation
layer is probably unnecessary for skills, which materially changes T052/T053 (porting)
from "write a translator" to "verify + possibly thin-wrapper".

## Where OpenCode looks (discovery)

Skills — searched automatically, lowest→highest precedence:

1. Built-in skills
2. `.claude/skills` (global `~/.claude/skills`, then ancestors → cwd) ← **Claude compat**
3. `.agents/skills` (same walk) ← second compat source
4. `~/.config/opencode/skills`
5. Project `.opencode/skills` (ancestor → cwd walk)
6. Explicit `skills` array entries in any `opencode.json(c)` (local dirs + HTTP catalogs; arrays combine, not replace)

- Project sources are discovered from the current directory **up to the filesystem
  root**, at every level. Hidden files, `node_modules` skipped; search stops 6
  directories below a source root.
- Accepted shapes: `<source>/<id>.md` (flat) or `<source>/<id>/SKILL.md` (directory).
  Only files named exactly `SKILL.md` may nest in grouping dirs.
- Skill **ID = path-derived, case-sensitive** (`skills/git-release/SKILL.md` →
  `git-release`); frontmatter `name` is display-only.

Agents — two roots only: `~/.config/opencode/agents/<name>.md` and
`.opencode/agents/<name>.md` (ancestor walk; nested path becomes part of the ID,
e.g. `team/reviewer.md` → `team/reviewer`; frontmatter `name` can override).

## File format

Skills (`SKILL.md`, markdown + YAML frontmatter — all frontmatter optional):

| Field | Meaning |
|---|---|
| `name` | Display label (path ID is authoritative) |
| `description` | Summary shown to the model; **skills without one are not advertised** |
| `metadata.opencode/autoinvoke: false` | Hide from the model's available list (still loadable by explicit ID) |
| `disable-model-invocation: true` | Same effect; `opencode/autoinvoke` wins if both set |
| `license`, `compatibility` | Accepted (portability fields), not interpreted by V2 |

Claude Code skills use the same `name` + `description` frontmatter shape — **the
format is effectively a superset-compatible match** (Claude's `.claude/skills/<name>/SKILL.md`
convention is exactly what OpenCode's compat source expects). Supporting files (scripts/,
references/) live beside `SKILL.md`; paths inside a skill are relative to its directory.

Agents (markdown body = system prompt; frontmatter mirrors an `agents` config entry):

| Field | Meaning |
|---|---|
| `description` | Purpose; shown to the model choosing which agent to launch |
| `mode` | `primary` (default for new custom agents) / `subagent` / `all` |
| `model` | `provider/model#variant`, e.g. `anthropic/claude-sonnet-5-5#high` |
| `permissions` | Ordered rules `{action, resource, effect: allow/ask/deny}`; last match wins |
| `steps` | Max model steps per allowance |
| `hidden`, `color`, `disabled` | UI/visibility controls |
| `request` | Header/body overlays (V2: preserved but not yet sent) |

JSONC equivalent: `agents` map in any `opencode.json(c)`. Built-ins: `build`, `plan`
(primary), `general`, `explore` (subagent); hidden `compaction`/`title`/`summary`.

## Invocation

- **Skills:** not slash commands by default. OpenCode lists permitted skills with a
  description at each model step (ID/name/description only); the model loads one by
  calling the `skill` tool with the exact ID. **User-side explicit invocation is
  `@skill-id` mentioned in the prompt** — this is the closest OpenCode analogue to
  Claude Code's `/skill-name args` and should be the Harness Contract's abstract
  "invoke named capability" binding for skills.
- **Agents/subagents:** natural-language delegation ("Use the reviewer subagent to…")
  through the `subagent` tool; parent's `subagent` permissions gate which agents it may
  launch. Subagents run in fresh-context background child sessions; the parent gets
  reports when a child goes idle.
- **Args passing:** no positional/named arg schema for skills — the `@skill-id` mention
  carries whatever free text surrounds it (raw-string). Agent invocations pass the task
  as prompt text. (Claude Code: free-text after the command name — same raw-string
  shape.)

## Hook events vs Claude Code

OpenCode has **no settings-file hook declarations**; hooks are **registered in code by
plugins** (`.opencode/plugins/` auto-discovery or `plugins` config). V2 hook surface:

| OpenCode hook (plugin ctx) | Claude Code analogue (settings.json) |
|---|---|
| `session.hook("prompt")` — prompt admission (redact/annotate/attach files) | `UserPromptSubmit` |
| `tool.hook("execute.before")` — inspect/replace tool input | `PreToolUse` |
| `tool.hook("execute.after")` — inspect results/errors | `PostToolUse` |
| `shell.hook("create.before")` — modify command/cwd/timeout/env | `PreToolUse` on `Bash` |
| `permission.hook("evaluate")` — review allow/ask decisions (configured `deny` stays final) | permission prompt flow (no direct hook) |
| `session.hook("context"/"compaction"/"generate"/"title")` — rewrite outgoing model calls | n/a (closest: statusline/context features, not hooks) |
| `session.hook("retry")`, `"http.request"/"http.response"`, `"experimental.model.resolve"`, `experimental.ws.*` | n/a |
| `experimental.push.hook("send")` | notification hooks |
| plugin `setup`/cleanup + agent/session lifecycle | `SessionStart`, `SessionEnd`, `Stop`, `PostCompact` (partial) |

Mapping notes for this repo's live hooks: `PreToolUse` (Bash/WebFetch/Write guards) →
`tool.execute.before` + `shell.create.before` + `permission.evaluate` (three separate
registration points, one concept); `SessionStart`/`session-orient.sh` → plugin `setup`
or first-prompt logic (no exact event); `PostCompact` → `session.hook("compaction")`;
`Stop` → no direct named equivalent (session idle/turn events arrive via the session
event bus, not a hook). **Gap: OpenCode hooks are programmatic (TS/JS plugins), not
declarative JSON — a ported guard is code, not a config stanza.** That is the single
biggest divergence for the Harness Contract.

## Can OpenCode consume `.claude/skills/*.md` directly?

**Yes — no translation needed for the discovery path.** `.claude/skills` (project) and
`~/.claude/skills` (global) are first-class compatibility sources with lower precedence
than `.opencode/skills`. Caveats: (1) this repo keeps its ported skills at `skills/`
(repo root, lowercase `skill.md` — note: OpenCode expects `SKILL.md` **exactly**,
case-sensitive, so `skills/*/skill.md` as-is would NOT be discovered even via a
compat-style source; the hub's own `skills/` dir is neither a Claude nor OpenCode
convention and would need renaming/copying to port); (2) duplicate IDs: a later source
overrides an earlier one, so `.opencode/skills/<same-id>` can deliberately override a
`.claude/skills` entry.

## Side-by-side table (Done-When capture)

| Dimension | Claude Code (this repo, verified) | OpenCode V2 (docs, 2026-12-23) | Gap? |
|---|---|---|---|
| Skill root dir | `.claude/skills/` + `~/.claude/skills/` | `.opencode/skills` + `~/.config/opencode/skills`, **plus `.claude/skills` + `.agents/skills` as compat sources** | No — compat read |
| Skill file format | markdown + YAML frontmatter (`SKILL.md`) | same, `SKILL.md` exact-case; flat `<id>.md` also allowed | Minor (case of filename) |
| Invocation | `/skill-name args` | model calls `skill` tool by ID; user mentions `@skill-id` | Yes — contract needs abstract "invoke" binding |
| Args schema | free-text after name | free text around the `@` mention | No |
| Named assistant profiles | agents (`.claude/agents/`, out of T051 scope) | `agents` — md or JSONC, mode/model/permissions/steps | Parity-ish; richer permission model |
| Hook events | declarative settings.json: `PreToolUse`, `PostToolUse`, `SessionStart`, `PostCompact`, `Stop`, `UserPromptSubmit` | programmatic plugin hooks: `tool.execute.before/after`, `shell.create.before`, `session.prompt/context/compaction`, `permission.evaluate`, `retry`, http/ws | **Yes — code vs config; biggest porting cost** |
| Permissions | `permissions.allow/deny` tool-name patterns | ordered `{action, resource, effect}` rules, last-match-wins, per-agent scoping | Different model; OpenCode more expressive |
| Repo-local skills (`skills/*/skill.md`) | not a Claude convention either | not discovered (needs `SKILL.md` + a source root) | Yes — rename/copy to port |

## Verdict for T052/T053 (port `continue`, `ingest`, `log`)

1. **Skills port by copy, not translation** — place each as
   `.opencode/skills/<id>/SKILL.md` (or rely on `.claude/skills/` compat if the skill
   lives there); ensure exact-case `SKILL.md` + a `description`.
2. **Slash-command UX must be re-expressed**: either `@skill-id` mentions, or register a
   plugin `command` (name + description + executor) for true `/log`-style invocation —
   the docs show `ctx.command.transform` as the supported path.
3. **Hook-implemented guards** (this repo's pre-bash/pre-write corpus checks) need
   plugin equivalents (`tool.execute.before` / `shell.create.before`); budget that as
   TS/JS work, and record it in the Harness Contract (T055/M004) as the portability
   cost envelope.

## Done-When crosswalk (T051)

- [x] Where OpenCode looks for skills/agents → Discovery + Formats sections (global, project, compat sources, config array)
- [x] File format → markdown + optional YAML frontmatter; `SKILL.md` exact-case; agents md/JSONC
- [x] Invocation syntax → `skill` tool by exact ID (model-side), `@skill-id` (user-side); agents via `subagent` tool / natural language
- [x] Args-passing convention → raw-string free text; no positional/named schema
- [x] Hook events → full V2 hook table above vs this repo's live Claude events; declarative-vs-programmatic gap called out
- [x] `.claude/skills` direct consumption → yes, native compat source (precedence caveats documented)
- [x] Findings captured at a scratch note — delivered here. **Path deviation (dated, not silent):** the task text and module say `wiki/log/2026-04-23-opencode-skill-format.md` / `2026-04-24-…` (the planned dates); written at the actual date `2026-12-23-opencode-skill-format.md` per hub convention that log filenames carry the real entry date (same pattern as T029's date-shifted STUB).

## Rollback

Read-only audit — nothing to roll back (delete this log page if unwanted).

## Relationships

- PART OF: [[e009-m003-skill-portability|e009-m003-skill-portability]]
- PART OF: [[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
- DEPENDS ON (live-binary verification only): [[T045-install-opencode-binary|T045-install-opencode-binary]]
- FEEDS INTO: [[T055-draft-harness-contract-outline|T055 — Harness Contract outline]]
- DELIVERS: [[T051-audit-opencode-skill-and-agent-format|T051 — Audit OpenCode's Skill / Agent Format]]

## Backlinks

[[e009-m003-skill-portability|e009-m003-skill-portability]]
[[E009-harness-neutrality-and-opencode-parity|E009-harness-neutrality-and-opencode-parity]]
[[T055 — Harness Contract outline]]
[[T051 — Audit OpenCode's Skill / Agent Format]]
