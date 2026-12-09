---
title: "Source — Claude Code Slash Commands — artemgetmann/claude-slash-commands"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: raw-article-artemgetmannclaude-slash-commands
    type: documentation
    url: https://github.com/artemgetmann/claude-slash-commands
    author: artemgetmann
    file: raw/articles/artemgetmannclaude-slash-commands.md
    description: "GitHub repository with Claude Code slash command templates — 66 lines of installation guides, usage examples, and command structure specifications."
tags:
  - claude-code
  - slash-commands
  - agent-extensions
  - prompt-engineering
  - tool-calls
  - cli-tools
  - command-templates
  - security
---

# Source — Claude Code Slash Commands — artemgetmann/claude-slash-commands

## Summary

A lightweight, open-source collection of Claude Code slash commands that demonstrates the practical application of the slash command extension mechanism. The repository provides three pre-built commands (`/add-command`, `/askgpt5-web-search`, `/system-prompt-editor`) with detailed installation instructions for both personal and project-specific deployment. Commands use markdown frontmatter for configuration, support structured arguments, and enforce security boundaries via `allowed-tools` restrictions. Confidence is high because this is a working, community-maintained implementation that documents the exact pattern used in production.

## Key Insights

1. **Two deployment models coexist.** Personal commands (`~/.claude/commands/`) apply across all projects, while project-specific commands (`.claude/commands/` in a repo) enable team sharing. This mirrors the configuration hierarchy used by Claude Code's native settings.

2. **Slash commands are markdown frontmatter documents.** Each command is a standalone `.md` file with a YAML frontmatter block (`allowed-tools`, `description`, `argument-hint`) followed by instructions. This keeps commands human-readable and version-controllable.

3. **Command arguments are passed as `$ARGUMENTS`.** The instruction template uses `Arguments: $ARGUMENTS` to receive user input, which can be parsed or used directly in bash commands.

4. **File references use `@path/to/file.js` syntax.** This is distinct from command arguments — it's a special Claude Code convention for attaching file content to the prompt.

5. **Security is enforced at the configuration level.** The `allowed-tools` frontmatter field restricts which tools a command can invoke, preventing accidental or malicious overreach. Bash commands (`!command`) are further restricted to the current project directory.

6. **The `/add-command` template is self-documenting.** It provides an interactive guide that walks the user through command creation, showing security restrictions and common patterns before generating the final `.md` file.

7. **External integrations require API keys.** Commands like `/askgpt5-web-search` that call third-party APIs (e.g., OpenAI) must be configured with the user's API key before they work.

## Deep Analysis

### Command Anatomy

A typical command file has this structure:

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

The frontmatter defines:
- **allowed-tools:** A comma-separated list of tool names, optionally with sub-resource constraints (e.g., `Bash(git:*)` allows `git` commands only).
- **description:** Shown in the command list when the user types `/`.
- **argument-hint:** A hint displayed to the user when they invoke the command.

The body contains the actual instructions the LLM follows, which may reference `$ARGUMENTS` for user input and `@path/to/file.js` for file attachments.

### Installation Patterns

**Personal commands:**
```bash
cp -r commands/* ~/.claude/commands/
```
This applies to all projects for the current user.

**Project-specific commands:**
```bash
mkdir -p .claude/commands/
cp -r commands/* .claude/commands/
```
This applies only within the current project directory and can be shared via git.

### Security Model

1. **Tool-level restrictions:** `allowed-tools` frontmatter enforces what tools can be used.
2. **Bash sandboxing:** Commands using `!command` (shell execution) are restricted to the current project directory only.
3. **File access:** The `@file` reference can access any path on the filesystem — operators must be careful not to grant excessive file access in `allowed-tools`.

### Command Types in This Repo

| Command | Purpose | External Dependency |
|---|---|---|
| `/add-command` | Interactive command generator | None |
| `/askgpt5-web-search` | GPT-5 web search | OpenAI API key |
| `/system-prompt-editor` | Edit global CLAUDE.md | None |

### Template for New Commands

To create a new command, run `/add-command`, which will:
1. Show the frontmatter structure
2. Explain security restrictions
3. Display common patterns (argument handling, file references, bash integration)
4. Generate the final `.md` file in the appropriate directory

## Open Questions

1. **How do command conflicts resolve?** If multiple projects define a command with the same name (e.g., `/test` in both personal and project directories), which takes precedence?
2. **Can commands invoke other commands?** Is there a mechanism for command composition (e.g., `/deploy` calling `/build` internally)?
3. **What is the maximum size of a command file?** Are there practical limits on the length of instructions that affect LLM performance?
4. **Are there best practices for command versioning?** Can commands be versioned independently of the main Claude Code version?

## Relationships

- RELATES TO: [[model-claude-code|Model — Claude Code]] — Core agent platform
- RELATES TO: [[src-7-levels-claude-code-rag|Source — The 7 Levels of Claude Code & RAG]] — Memory and context strategies
- RELATES TO: [[per-role-command-architecture|Per-Role Command Architecture]] — Organizational pattern for slash commands
- RELATES TO: [[claude-code-skills|Claude Code Skills]] — Skills vs commands distinction
- RELATES TO: [[src-claude-code-hooks-reference|Source — Claude Code Hooks Reference]] — Hook system for lifecycle interception

## Backlinks

[[model-claude-code|Model — Claude Code]]
[[src-7-levels-claude-code-rag|Source — The 7 Levels of Claude Code & RAG]]
[[per-role-command-architecture|Per-Role Command Architecture]]
[[claude-code-skills|Claude Code Skills]]
[[Source — Claude Code Hooks Reference]]
