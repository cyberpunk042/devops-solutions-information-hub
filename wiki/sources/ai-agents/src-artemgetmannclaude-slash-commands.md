---
title: "Synthesis — artemgetmann/claude-slash-commands: A Three-Command Collection and the Claude Code Custom-Command Contract (Frontmatter, $ARGUMENTS, @file, Project-Bash Sandboxing)"
aliases:
  - "Synthesis — artemgetmann claude-slash-commands"
  - "claude-slash-commands three-command collection"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-27
updated: 2026-12-27
sources:
  - id: artemgetmann-claude-slash-commands
    type: documentation
    url: https://github.com/artemgetmann/claude-slash-commands
    file: raw/articles/artemgetmannclaude-slash-commands.md
    title: "artemgetmann/claude-slash-commands (README)"
    ingested: 2026-04-09
tags:
  - claude-code
  - slash-commands
  - custom-commands
  - prompt-engineering
  - claude-md
  - security
relationships:
  - verb: RELATES_TO
    targets:
      - "[[claude-code]]"
      - "[[claude-code-best-practices]]"
      - "[[claude-code-skills]]"
  - verb: COMPLEMENTS
    targets:
      - "[[claude-code-context-management]]"
---

# Synthesis — artemgetmann/claude-slash-commands

**Source:** README of https://github.com/artemgetmann/claude-slash-commands
(`raw/articles/artemgetmannclaude-slash-commands.md`, ingested 2026-04-09). This is a
small repository README, not a long-form article — the synthesis covers its complete
content, which is dense in Claude Code custom-command mechanics despite its size.

## Summary

`artemgetmann/claude-slash-commands` is a minimal collection of three Claude Code
custom slash commands, distributed as markdown files meant to be copied into a
commands directory. Its real value is as a compact worked example of the **Claude
Code custom-command contract**: where commands live, how their markdown frontmatter
configures tool permissions, and how `$ARGUMENTS` / `@file` / `!bash` constructs
behave — including the project's explicit security model for each.

## The three commands

1. **`/add-command [command-name] [description]`** — an interactive guide for
   *creating new* slash commands. It teaches the command structure, the security
   restrictions, and common patterns, with examples for commands that take
   arguments, reference files, and integrate bash. This is meta: a command whose
   purpose is to scaffold other commands.
2. **`/askgpt5-web-search [your question]`** — queries GPT-5 with web browsing for
   real-time information (current events, stock prices, recent news). Requires
   OpenAI API key configuration — a pattern for cross-provider delegation from
   inside Claude Code rather than staying within Anthropic models.
3. **`/system-prompt-editor [edit|show|backup]`** — views, edits, and backs up the
   global `CLAUDE.md` system prompt that controls Claude's behavior across *all*
   projects. This treats the CLAUDE.md as an editable, versionable artifact with
   backup discipline — relevant to any fleet that maintains CLAUDE.md files as
   Layer-2 context (cf. AICP's gateway-parseable CLAUDE.md pattern).

## Installation model — personal vs project scope

The README draws the canonical two-scope split:

- **Personal (all projects):** `cp -r commands/* ~/.claude/commands/` — commands
  become available everywhere for that user.
- **Project-specific (team-shared):** copy into the repo's `.claude/commands/` —
  the commands then travel with the repository and are shared with the team via
  version control.

After installation, commands are invoked with the `/` prefix.

## The custom-command contract (the durable content)

All commands are markdown files with YAML frontmatter:

```markdown
---
allowed-tools: Read, Edit, Write, Bash(git:*)
description: Brief description of what this command does
argument-hint: [required-arg] [optional-arg]
---

# Command instructions here
Arguments: $ARGUMENTS
File reference: @path/to/file.js
```

Key mechanics worth carrying forward:

- **`allowed-tools`** declares the exact tool surface the command may use, with
  argument-scoped Bash patterns (`Bash(git:*)` allows only git subcommands).
  Permission-minimalism is expressed declaratively in the command file itself.
- **`argument-hint`** documents required vs optional arguments.
- **`$ARGUMENTS`** is the substitution point for user-supplied input.
- **`@path/to/file`** references inject file contents into the command's context.

## Security model as stated by the repo

The README's security notes are the sharpest takeaway — the three constructs have
*different* blast radii:

- **Bash (`!command`) is restricted to the current project directory** — sandboxed
  to the working project.
- **File references (`@file`) can access any path** — notably *not* confined to the
  project directory, so a command's `@` references are the wider trust surface.
- **`allowed-tools` frontmatter** is the control point for limiting what tools a
  command may invoke at all.

The asymmetry (sandboxed bash, unsandboxed `@file`) is worth remembering when
reviewing or authoring custom commands in a fleet context: the file-reference
conduit deserves the same scrutiny as tool permissions.

## Why it matters for this vault

The repo is tiny, but it is a clean specimen of the custom-command layer that
sits alongside skills and hooks in Claude Code (see relationships). Three ideas
generalize: (1) commands as versioned, shareable markdown artifacts; (2)
declarative least-privilege via `allowed-tools`; (3) the distinction between
personal-scope and team-scope command directories. It complements the
[[claude-code-best-practices]] and [[claude-code-skills]] pages by covering the
slash-command mechanism the other pages reference at a higher level.

## Key Insights

1. **Custom commands are declarative artifacts** — markdown + frontmatter
   (`allowed-tools`, `description`, `argument-hint`), versioned and copyable like
   code, not hidden config.
2. **Least privilege is expressed in the command file itself** — `Bash(git:*)`
   style argument-scoped tool patterns per command.
3. **The security model is asymmetric**: `!bash` is sandboxed to the project
   directory, but `@file` references can reach *any* path — the file-reference
   conduit is the wider trust surface and deserves review-grade scrutiny.
4. **Two-scope distribution**: `~/.claude/commands/` (personal, all projects) vs
   `.claude/commands/` (project, team-shared via version control).
5. **Meta-tooling pattern**: `/add-command` is a command that scaffolds new
   commands — self-documenting tooling as a design idiom.
6. **Cross-provider delegation from inside Claude Code**: `/askgpt5-web-search`
   shows the pattern of routing a sub-question to another provider (GPT-5 + web)
   mid-session.
7. **CLAUDE.md as an editable, backed-up artifact**: `/system-prompt-editor`
   treats the global system prompt as first-class config with view/edit/backup
   verbs.

## Relationships

- RELATES_TO [[claude-code]] — the platform whose custom-command mechanism this
  repo documents.
- RELATES_TO [[claude-code-best-practices]] and [[claude-code-skills]] — this
  source covers the slash-command layer those pages reference at a higher level.
- COMPLEMENTS [[claude-code-context-management]] — `/system-prompt-editor`
  operates directly on CLAUDE.md context management.

---

*Faithful synthesis of the full raw file (66 lines, README content). No content
beyond the source. Transcript-independent; article/documentation tier.*