---
title: "Harness Contract — Invariants for a Harness-Neutral Ecosystem"
aliases:
  - "Harness Contract"
  - "Harness-Neutral Invariants"
type: concept
domain: cross-domain
layer: spine
status: draft
confidence: high
maturity: seed
created: 2026-04-22
updated: 2026-12-23
sources:
  - id: operator-directive
    type: directive
    file: raw/notes/2026-04-22-directive-post-anthropic-self-autonomous-plan.md
  - id: e009-harness-neutrality-and-opencode-parity
    type: wiki
    file: wiki/backlog/epics/pre-milestone/E009-harness-neutrality-and-opencode-parity.md
  - id: claude-code-docs
    type: reference
    url: https://docs.anthropic.com/en/docs/claude-code
    title: "Claude Code documentation"
  - id: opencode-repo
    type: repository
    url: https://github.com/sst/opencode
    title: "sst/opencode"
  - id: opencode-docs-tools
    type: online-docs
    url: https://opencode.ai/docs/tools/
    title: "OpenCode docs — Tools (V2)"
    ingested: 2026-12-23
  - id: opencode-docs-mcp-servers
    type: online-docs
    url: https://opencode.ai/docs/mcp-servers/
    title: "OpenCode docs — MCP servers (V2)"
    ingested: 2026-12-23
  - id: opencode-docs-config
    type: online-docs
    url: https://opencode.ai/docs/config/
    title: "OpenCode docs — Config (V2)"
    ingested: 2026-12-23
  - id: opencode-docs-instructions
    type: online-docs
    url: https://opencode.ai/docs/instructions/
    title: "OpenCode docs — Instructions / AGENTS.md (V2)"
    ingested: 2026-12-23
  - id: opencode-docs-cli
    type: online-docs
    url: https://opencode.ai/docs/cli/
    title: "OpenCode docs — CLI / background service (V2)"
    ingested: 2026-12-23
  - id: t051-opencode-skill-format-audit
    type: wiki
    file: wiki/log/2026-12-23-opencode-skill-format.md
    title: "T051 — OpenCode Skill / Agent Format Audit (2026-12-23)"
tags: [concept, spine, harness, contract, standard, consumer-property-doctrine, methodology, mcp, skills, tool-semantics, cost-tracking]
---

# Harness Contract — Invariants for a Harness-Neutral Ecosystem

> [!note] **2026-12-23 layered update (evolution-agent, unattended)**
> E009 M003 empirical data landed: the T051 OpenCode Skill/Agent Format audit
> ([[T051-audit-opencode-skill-and-agent-format|wiki/log/2026-12-23-opencode-skill-format.md]])
> plus canonical opencode.ai V2 docs fetched 2026-12-23 (§1 tools, §5 MCP, config,
> instructions, CLI). The OpenCode rows in §1, §3, §5 are filled from those verified
> sources; §2 and §6 stay partially open (T051 hook table + a cost-rollup gap are
> recorded in-section). The binary is still NOT installed on this host (T045 draft),
> so every OpenCode cell is **docs-verified, not run-verified** — the compliance
> suite below remains unexecuted for OpenCode until T045 lands. Nothing below
> replaces the 2026-04-22 skeleton; requirement text is unchanged.

## Summary

This document defines the invariants any AI-coding harness (Claude Code, OpenCode, Gemini CLI, a custom wrapper) must provide for the research wiki + pipeline + skills + MCP ecosystem to function without modification. It turns "harness-neutral" from an aspiration into a measurable contract: each section states a *requirement*, maps how current harnesses implement it, and names the minimum compliance test a candidate harness runs to prove it meets the bar.

The contract exists because operator directive **2026-04-22** makes harness interchangeability load-bearing:

> "Every `.agents` or `.gemini` or `.claude` can be treated as equivalent to us. Every ecosystem needs one and to us it's the same thing."

> "We will personally stay on Claude Code for now but evolve our reasoning to be compatible with OpenCode or other real community service that won't lower quality or service with time."

The wiki, the pipeline, the skills, and the MCP servers are the load-bearing artifacts; the harness that drives them is interchangeable. This document codifies the interface.

> [!info] Document status
> Skeleton drafted 2026-04-22 as part of [[E009-harness-neutrality-and-opencode-parity|E009 M004]]. Sections fill in as E009 M002 (MCP continuity) and M003 (skill portability) produce empirical data from OpenCode. Status will advance from `draft` → `growing` → `mature` as gaps close.
>
> 2026-12-23: M003 data (T051) incorporated — §1/§2/§3/§5 OpenCode mappings filled, §4/§6 partially mapped, from canonical V2 docs (doc-verified; live-binary verification owed by T045). Type note: this page carries `type: concept` because the hub schema (`wiki/config/wiki-schema.yaml`) has no `standard` type enum (same deviation class as the T026/T029 standards-page precedents); the M004 checklist's `type: standard` is treated as satisfied by the concept-typed spine-standards convention.

## Key Insights

1. **The load-bearing artifacts are not in the harness.** The wiki, the pipeline, the MCP servers, and the skills are durable across harness change; the harness is a thin driver. Any time a feature feels "Claude-Code-specific", ask whether it could live in an MCP server or a skill instead — the answer is usually yes, and that move preserves portability.

2. **MCP is the universal widening point.** Tool sets that live inside the harness binary are brittle; tool sets that live in MCP servers are portable by construction. If the harness supports MCP, new capabilities added to the ecosystem inherit that portability for free.

3. **Skills are portable via convention, not via format.** Markdown + YAML frontmatter is a low-commitment shared format. As long as both harnesses can read `/<name> <args>` and pass the args through, the skill content itself is already portable — no translator layer needed for most cases.

4. **Compliance is measurable, not aspirational.** The 12-test compliance suite (§ Compliance test suite) turns "is this harness usable?" from debate into evidence. A 9/12 score with named gaps is actionable — you know exactly what's missing and can either adapt or contribute upstream.

5. **The contract exists to *preserve* operator choice, not to constrain it.** If Claude Code's subscription model changes or OpenCode introduces a compelling UX, the switch cost for the operator is the delta between the two harnesses' compliance scores — typically small, and with named fixes.

## Deep Analysis

### Why this contract, not a new standard?

Existing MCP is a *protocol* standard: it tells servers how to expose tools and harnesses how to call them. It does not constrain hook event models, skill file formats, memory scopes, or cost-attribution fields. The Harness Contract fills that gap with the minimum necessary invariants — enough to guarantee ecosystem portability without dictating implementation. It layers *on top of* MCP, not in competition with it.

### Design axes the contract deliberately leaves open

- **TUI vs headless** — OpenCode is TUI-first, Claude Code supports TUI + headless, a future harness could be pure API. The contract requires none; all tool/hook/skill/MCP semantics work headless.
- **Streaming vs non-streaming** — both are acceptable. Cost-tracking §6 specifies tokens in+out; it does not require per-chunk emission.
- **Local vs remote inference** — the contract is agnostic. A harness that only routes to a local KTransformers server satisfies the contract as long as it meets §1–§6.
- **Language/runtime of the harness binary** — Claude Code ships a Node/binary mix; OpenCode is Bun-based; a custom wrapper could be Python. Contract compliance is observable at the interface; the binary's implementation is free to choose.

### Failure modes the contract is designed to prevent

| Failure mode | Prevented by |
|--------------|--------------|
| Skills become Claude-Code-specific, trapping operator | §3 requires portable format + invocation |
| Memory lives only in-harness, vanishes when switching | §4 requires durable per-user scope |
| MCP servers accidentally depend on Claude-specific tool shapes | §1 stable tool names across harnesses |
| Cost attribution only works in one harness's UI | §6 requires durable log with the five fields |
| A harness ships without lifecycle hooks, breaking pipeline integrations | §2 names the four minimum events |

### Contract evolution (versioning)

Semantic versioning: breaking changes to the minimum-compliance set bump major; new optional sections bump minor. Operator will be on v1.x of the contract at milestone close 2026-05-10; v2 requires explicit operator approval and a migration-cost estimate from each affected harness.

## 1. Tool semantics

### Requirement

A harness MUST expose a core set of file + shell tools with stable names and predictable contracts. At minimum:

- **Read** — read a file at an absolute path; accept optional offset/limit for large files.
- **Write** — write (or overwrite) a file at an absolute path; create parent dirs as needed.
- **Edit** — apply string replacements or structural edits to an existing file without full rewrite.
- **Glob** — find files by pattern; return paths, typically sorted by mtime.
- **Grep** — regex search across files with include/exclude globs.
- **Bash** (or equivalent shell executor) — run shell commands with a working directory and timeout.

### Current harness mapping

| Harness | Read | Write | Edit | Glob | Grep | Shell |
|---------|------|-------|------|------|------|-------|
| Claude Code | `Read` | `Write` | `Edit` | `Glob` | `Grep` | `Bash` |
| OpenCode (docs, 2026-12-23) | `read` (offset/limit paging) | `write` (creates parents) | `edit` (unique oldString match; `replaceAll`) + `patch` (GPT models only) | `glob` | `grep` | `shell` (workdir/timeout/background; 2-min default) |
| Gemini CLI (hypothetical) | `read_file` | `write_file` | `replace_in_file` | `glob` | `grep` | `run_shell_command` |

All six contract tools have named OpenCode equivalents — **§1 is fully mapped** (docs-verified: opencode.ai/docs/tools). OpenCode additionally exposes `webfetch`/`websearch`, `question`, `skill`, `subagent`, and Code-Mode `execute` beyond the contract minimum. One naming-convention gap for porting: OpenCode tool names are lowercase while Claude Code's are PascalCase — a compliance test must match capability, not string.

### Minimum compliance test

A candidate harness reads an existing 10-line file, appends 3 lines via Edit (not Write), globs the directory, greps for a token, runs `ls` via shell — all five calls succeed and return expected results.

## 2. Hook event model

### Requirement

A harness SHOULD expose lifecycle hook points so external processes can observe and optionally veto agent actions. The minimal event set:

- **SessionStart** — fires when a new session begins; payload includes working dir, session ID, harness identity.
- **UserPromptSubmit** — fires when the user sends input; can inject additional context.
- **PreToolUse** — fires before any tool call; can block or modify.
- **PostToolUse** — fires after any tool call; observes result.

Harnesses MAY add more events (Stop, PreCompact, SubagentStop, etc.), but the four above are the contract minimum.

### Current harness mapping

| Harness | SessionStart | UserPromptSubmit | PreToolUse | PostToolUse |
|---------|--------------|------------------|-----------|-------------|
| Claude Code | ✓ (settings.json hooks) | ✓ | ✓ | ✓ |
| OpenCode (docs, 2026-12-23) | partial — plugin `setup`/session lifecycle (no named event) | ✓ — `session.hook("prompt")` | ✓ — `tool.hook("execute.before")` + `shell.hook("create.before")` + `permission.hook("evaluate")` | ✓ — `tool.hook("execute.after")` |
| Gemini CLI | (TBD) | (TBD) | (TBD) | (TBD) |

All four minimum events have OpenCode analogues (docs-verified via T051's hook table, opencode.ai/docs/build/plugins/server). **The divergence is form, not capability: OpenCode hooks are programmatic TS/JS plugin registrations, not declarative JSON config.** A Claude-Code `settings.json` guard does not port as a stanza — it ports as code. That is the largest porting-cost item in this contract.

### Minimum compliance test

A candidate harness fires all four events, and at least one of them (PreToolUse) accepts a veto decision that prevents the tool from running.

## 3. Skill invocation convention

### Requirement

A harness MUST allow user-defined "skills" (or "agents" / "commands" / "prompts") loaded from a directory of markdown files with YAML frontmatter. Each skill is:

- **Named** — invocable as `/<name>` or equivalent.
- **Free-text argument passthrough** — anything after the name is passed to the skill body.
- **Portable** — the same file, copied into a different harness's skill dir, produces equivalent behavior.

### Current harness mapping

| Harness | Skill dir | File format | Invocation | Arg passthrough |
|---------|-----------|-------------|-----------|------------------|
| Claude Code | `.claude/skills/` + `~/.claude/skills/` | markdown + frontmatter | `/<name> <args>` | yes |
| OpenCode (T051 audit, docs 2026-12-23) | `.opencode/skills` + `~/.config/opencode/skills` **plus native compat reads of `.claude/skills` + `.agents/skills`** | markdown + YAML frontmatter; `SKILL.md` exact-case | model-side: `skill` tool by exact ID; user-side: `@skill-id` mention | yes — free text around the mention (raw string) |
| Gemini CLI | (TBD) | (TBD) | (TBD) | (TBD) |

T051 load-bearing finding: **OpenCode reads `.claude/skills/` as a first-class compatibility source — skills port by copy, not translation.** The real porting cost is invocation-shape: `/name args` vs `@skill-id`/`skill` tool. This contract's §3 requirement is therefore interpreted abstractly ("invoke a named capability with free-text args") and both shapes comply. Remaining naming trap: this hub's repo-root `skills/*/skill.md` (lowercase) is discoverable by neither harness and would need renaming to `SKILL.md` under a recognized source root.

### Minimum compliance test

Drop a 10-line skill markdown file into the harness's skill dir; the skill is invocable by name; invocation with args passes them through; behavior matches the reference implementation in Claude Code.

## 4. Memory / persistence contract

### Requirement

A harness MUST distinguish between:

- **Ephemeral session state** — in-context, cleared on session end.
- **Durable per-project state** — survives sessions, scoped to a working directory (e.g., `.claude/`, `.opencode/`).
- **Durable per-user state** — survives sessions, shared across projects (e.g., `~/.claude/`, `~/.opencode/`).

Auto-memory (remembered facts about the user, feedback, project context) is durable, scoped to the user. Session transcripts and scratch notes are ephemeral unless explicitly persisted via a skill or tool.

### Current harness mapping

| Harness | Ephemeral state | Per-project | Per-user (memory) |
|---------|----------------|-------------|-------------------|
| Claude Code | in-context | `.claude/` | `~/.claude/projects/<slug>/memory/` |
| OpenCode (docs, 2026-12-23) | in-context sessions owned by the shared background server (sessions survive client restarts) | project `AGENTS.md` + `.opencode/`; **reads `CLAUDE.md` as fallback in any dir without `AGENTS.md`** (and `~/.claude/CLAUDE.md` when no global equivalent) | `~/.config/opencode/AGENTS.md` (global instructions); no first-party auto-memory mechanism documented in V2 — durable per-user facts ride on the global instructions file or plugins |
| Gemini CLI | (TBD) | (TBD) | (TBD) |

§4's distinction (ephemeral vs durable per-project vs durable per-user) is satisfiable on OpenCode via AGENTS.md scoping (global → repo → workspace chain, CLAUDE.md compat). The gap is **auto-memory**: V2 docs describe no built-in remember-the-user mechanism, so a Claude-Code-style auto-memory Profile expectation needs either a plugin or the durable-instructions pattern. Auto-memory stays a SHOULD-level expectation, not a §4 MUST violation.

### Minimum compliance test

Session 1: save a fact via the harness's memory mechanism. End the session. Start session 2: the fact is recalled.

## 5. MCP integration

### Requirement

A harness MUST support the **Model Context Protocol** (MCP) for tool/resource extension:

- Reads a server manifest (typically `.mcp.json` at project root, or equivalent per-harness config).
- Supports `stdio` and `http` transports at minimum.
- Discovers tools from each server via MCP `tools/list`.
- Calls tools via MCP `tools/call`.
- Passes through any auth config the server declares.

### Current harness mapping

| Harness | Manifest | Transports | Auth passthrough |
|---------|----------|-----------|------------------|
| Claude Code | `.mcp.json` (project) + client config (user) | stdio, http | env vars |
| OpenCode (docs, 2026-12-23) | `mcp.servers` map in any `opencode.json(c)` (project + `~/.config/opencode` global + managed system dirs); `opencode mcp add` CLI writes it | `type: "local"` = stdio command; `type: "remote"` = Streamable HTTP | `{env:NAME}` substitution for `environment`/`headers` (shell `$NAME` deliberately not expanded); remote OAuth by default (`oauth: false` to disable) |
| Gemini CLI | (TBD) | (TBD) | (TBD) |

**§5 is fully mapped — both required transports present** (opencode.ai/docs/mcp-servers, fetched 2026-12-23). The research-wiki MCP server (`tools/mcp_server.py`, stdio) maps to an OpenCode `local` server entry with a `command` array; tool discovery/invocation use standard MCP `tools/list`/`tools/call`, so the existing server needs no harness-side change. V2-specific caveat: local MCP servers are fronted by Code Mode by default (`codemode: true`) — the §5 compliance test (`wiki_status` parity) must either set `codemode: false` on the server entry or account for the indirection when counting tools.

### Minimum compliance test

Configure the `research-wiki` MCP server. The candidate harness lists ≥20 tools from it. `wiki_status` returns the same response as Claude Code.

## 6. Cost tracking contract

### Requirement

A harness MUST expose, per tool call or per LLM call, at minimum:

- **Provider** (e.g., `openrouter`, `anthropic`, `local-ktransformers`).
- **Model id** (e.g., `moonshotai/kimi-k2.6`).
- **Prompt tokens + completion tokens**.
- **Estimated cost in USD** (may be 0.0 for local inference).

These fields SHOULD be available both in-session (for display) and in a durable log (for post-hoc rollup by tools like `aicp routing-report`).

### Current harness mapping

| Harness | Per-call cost | Durable log | Rollup API |
|---------|---------------|-------------|-----------|
| Claude Code | yes (status line) | yes (conversation JSONL) | via `/cost` |
| OpenCode (docs, 2026-12-23) | provider-side visible via the session API (cost fields on message parts) — no in-TUI cost requirement documented | sessions persist in the shared background server's storage (durable by construction; CLI exposes path/print/export surfaces) | **GAP (open):** no documented first-party rollup command equivalent to `aicp routing-report` consumption; the durable session store is the rollup substrate, but the extraction contract is unverified until T045 lands |
| Gemini CLI | (TBD) | (TBD) | (TBD) |

§6 stays **partially open for OpenCode** — recorded here rather than TBD-by-neglect: the durable-log requirement looks satisfiable via the background server's persisted sessions, but the five-field rollup path (provider / model / tokens in+out / USD) has no verified extraction command in the docs fetched 2026-12-23. T045 (binary install) + T056 (this section's fill pass) own closing it against the live binary.

### Minimum compliance test

Run a 100-token completion. Read the harness's log. Find an entry with all five fields. Compare the cost to the provider's dashboard for the same request.

## Compliance summary (T056 doc-pass 2026-12-23; live-binary scores still owed)

| Section | Claude Code | OpenCode | Gemini CLI |
|---------|-------------|----------|-----------|
| 1. Tool semantics | ✓ full | ✓ mapped (docs) — lowercase naming convention only | TBD |
| 2. Hook event model | ✓ full | ✓ mapped (docs) — programmatic plugins, not declarative config (porting cost) | TBD |
| 3. Skill invocation | ✓ full | ✓ mapped (T051) — compat `.claude/skills` read; `@skill-id` invocation shape | TBD |
| 4. Memory/persistence | ✓ full | ◐ mapped (docs) — AGENTS.md scoping ✓; no first-party auto-memory | TBD |
| 5. MCP integration | ✓ full | ✓ mapped (docs) — stdio + Streamable HTTP; Code-Mode indirection caveat | TBD |
| 6. Cost tracking | ✓ full | ◐ partial (docs) — durable session store ✓; rollup extraction unverified | TBD |

> [!warning] What "✓ mapped (docs)" does NOT mean
> Every mapped cell cites canonical opencode.ai V2 docs fetched 2026-12-23 (URLs in
> frontmatter sources) and the T051 audit. **None has been executed on this host** —
> the OpenCode binary is not installed (T045 draft, verified 2026-12-23). A
> docs-mapped row becomes a scored row only when the compliance suite runs against a
> live binary. Do not quote these rows as verified-parity claims.

## Compliance test suite (stub — fills in T056)

12 tests total, 2 per section. Each test produces a pass/fail artifact; aggregate to a one-line compliance score (e.g., "9/12 compliant — gaps in §3 skill arg passthrough, §6 durable log"). Candidate harness that scores 12/12 is **contract-compliant**; anything less is usable with noted gaps.

## Open questions

> [!question] Should the contract name specific tool schemas (JSON schema for Read, Edit, etc.), or stay at the "stable names + predictable contract" level?
> Leaning toward the latter for portability; the former creates a hard dependency on one harness's exact schema.

> [!question] How does the contract handle harness-specific capabilities (e.g., Claude Code's sub-agent dispatch, OpenCode's TUI rendering)?
> Out-of-scope extensions are fine; they don't affect contract compliance.

> [!question] What's the versioning story for the contract itself?
> Semantic versioning. Breaking changes to the minimum-compliance set bump major; new optional sections bump minor.

## Relationships

- PART OF: [[E009-harness-neutrality-and-opencode-parity|E009 — Harness Neutrality + OpenCode Parity]]
- BUILDS ON: [[2026-04-22-directive-post-anthropic-self-autonomous-plan|Post-Anthropic Directive]]
- REFERENCED BY: [[e009-m001-opencode-install-and-base-config|E009 M001 — OpenCode install]]
- REFERENCED BY: [[e009-m002-mcp-server-continuity|E009 M002 — MCP continuity]]
- REFERENCED BY: [[e009-m003-skill-portability|E009 M003 — Skill portability]]

## Backlinks

[[E009 — Harness Neutrality + OpenCode Parity]]
[[Post-Anthropic Directive]]
[[E009 M001 — OpenCode install]]
[[E009 M002 — MCP continuity]]
[[E009 M003 — Skill portability]]
