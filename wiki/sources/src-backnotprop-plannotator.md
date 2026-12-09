---
id: src-backnotprop-plannotator
title: Plannotator — Interactive Plan & Code Review for AI Coding Agents
slug: backnotprop-plannotator
source_url: https://github.com/backnotprop/plannotator
ingested: 2026-04-09
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: raw/articles/backnotpropplannotator.md
    type: documentation
    file: raw/articles/backnotpropplannotator.md
tags:
  - agent-tool
  - plan-mode
  - code-review
  - cli-integration
authors: backnotprop
abstract: Plannotator is an interactive plan and code review tool for AI coding agents. It enables users to visually annotate and refine agent plans or code diffs, share for team collaboration, and seamlessly integrate with Claude Code, Copilot CLI, Gemini CLI, OpenCode, Pi, and Codex. Plans can be shared privately with end-to-end encryption, and the tool supports zero-knowledge storage similar to PrivateBin.
---

# Plannotator — Interactive Plan & Code Review for AI Coding Agents

**Source:** https://github.com/backnotprop/plannotator  
**Ingested:** 2026-04-09  
**Type:** source-synthesis  

---

Plannotator is a visual tool that enables users to annotate and refine AI coding agent plans or code diffs, share for team collaboration, and integrate with multiple agent CLI tools. When an agent finishes planning, Plannotator opens in the browser, lets the user add inline annotations (delete, insert, replace, comment), and sends structured feedback back to the agent upon approval.

## Summary

Plannotator is an interactive plan and code review tool for AI coding agents that works across multiple agent CLIs (Claude Code, Copilot CLI, Gemini CLI, OpenCode, Pi, and Codex). It provides a visual UI for annotating agent plans or code diffs, supports private sharing with end-to-end encryption (AES-256-GCM), and enables seamless feedback flow back into the agent loop.

## Key Features

| Feature | Description |
|---------|-------------|
| Visual Plan Review | Approve or deny agent plans with inline annotations |
| Plan Diff | Automatic detection of what changed when the agent revises a plan |
| Code Review | `/plannotator-review` slash command to view git diffs or remote PRs and package annotations for AI review |
| Annotate Any File | `/plannotator-annotate` to annotate any markdown file and send feedback to your agent |
| Annotate Last Message | `/plannotator-last` to annotate the agent's last response and send structured feedback |

## Sharing Plans

- **Small plans** are encoded entirely in the URL hash — no server, nothing stored.
- **Large plans** use a short-link service with **end-to-end encryption**. Plans are encrypted with AES-256-GCM in the browser before upload; the server stores only ciphertext. The decryption key lives only in the shared URL. Pastes auto-delete after 7 days.
- Zero-knowledge storage, similar to [[PrivateBin]].

## Install for Supported Agents

### Claude Code

```bash
curl -fsSL https://plannotator.ai/install.sh | bash
```

Then in Claude Code:

```
/plugin marketplace add backnotprop/plannotator
```

### Copilot CLI

```bash
curl -fsSL https://plannotator.ai/install.sh | bash
```

Then:

```
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator-copilot@plannotator
```

### Gemini CLI

Requires Gemini CLI 0.36.0 or later.

```
/plan                              # Enter plan mode — plans open in your browser
/plannotator-review                # Code review for current changes
/plannotator-review <pr-url>       # Review a GitHub pull request
/plannotator-annotate <file.md>    # Annotate a markdown file
```

### OpenCode

Add to `opencode.json`:

```json
{
  "plugin": ["@plannotator/opencode@latest"]
}
```

### Pi

```bash
pi install npm:@plannotator/pi-extension
```

Start Pi with `--plan` or toggle with `/plannotator` during a session.

### Codex

```
!plannotator review           # Code review for current changes
!plannotator review <pr-url>  # Review a GitHub pull request
!plannotator annotate file.md # Annotate a markdown file
!plannotator last             # Annotate the last agent message
```

## Implementation Notes

- Plans open in the browser via a web UI.
- Annotations are sent back as structured feedback to the agent loop.
- The installer supports macOS, Linux, WSL, and Windows PowerShell.
- SLSA provenance verification is supported from v0.17.2 onwards.

## Key Insights

- Plannotator externalizes the human-in-the-loop review step from the agent CLI into a browser-based visual interface.
- The zero-knowledge sharing model allows collaboration without exposing plan content to a central server.
- The tool integrates natively with multiple agent CLIs through slash commands or hooks, making it a versatile addition to existing agent workflows.

## Relationships

- [[claude-code]] — Plannotator integrates with Claude Code via plugin marketplace.
- [[PrivateBin]] — Plannotator's large plan sharing uses a similar zero-knowledge storage model.
- [[copilot-cli]] — Plannotator supports Copilot CLI via plugin install.
- [[gemini-cli]] — Plannotator requires Gemini CLI 0.36.0+ and offers plan mode integration.

## License

Copyright 2025-2026 backnotprop  
Dual-licensed under Apache-2.0 or MIT at your option.
