---
title: "Plannotator — Interactive Plan & Code Review for AI Coding Agents"
aliases:
  - "Plannotator — backnotprop"
  - "plannotator GitHub repo"
  - "AI Coding Agent Plan Review UI"
type: source-synthesis
domain: tools-and-platforms
status: draft
confidence: high
maturity: seed
priority: P3
created: 2026-12-05
updated: 2026-12-05
last_reviewed: 2026-12-05
sources:
  - id: raw-article-backnotpropplannotator
    type: article
    url: https://github.com/backnotprop/plannotator
    file: raw/articles/backnotpropplannotator.md
    description: "README for Plannotator — interactive plan/code-review UI for Claude Code, Copilot CLI, Gemini CLI, OpenCode, Pi, Codex."
tags: [plannotator, ai-agent-ui, plan-review, code-review, annotation, claude-code, copilot-cli, gemini-cli, opencode, pi, codex]
---

# Plannotator — Interactive Plan & Code Review for AI Coding Agents

**Source:** https://github.com/backnotprop/plannotator  
**Author:** backnotprop  
**License:** Apache-2.0 / MIT (dual)  
**Type:** CLI + browser-based UI tool  
**Integration targets:** Claude Code, Copilot CLI, Gemini CLI, OpenCode, Pi, Codex  

---

## Summary

**Plannotator** is an interactive plan and code-review tool for AI coding agents. It provides a visual UI to mark up, refine, and share agent plans or code diffs, then feed structured feedback back into the agent loop. Key capabilities:

- **Visual plan review** with inline annotations and plan-diff visualization.
- **Code review** via `/plannotator-review` slash command (git diffs or remote PRs).
- **Flexible annotation** for any markdown file or the agent's last message.
- **Private sharing** of plans and annotations — small plans use URL hash (zero-server), large plans use AES-256-GCM encrypted short links with auto-delete.
- **Zero-knowledge sharing** (server sees only ciphertext).

Plannotator integrates with multiple agent CLIs via hooks or slash commands, and plans flow back to the agent automatically on approval.

---

## Key Insights

- **Visual plan review** with inline annotations and plan-diff visualization is the core workflow — plan opens in browser, user annotates, and structured feedback returns to the agent.
- **Code review** is provided via slash commands (`/plannotator-review` or `!plannotator review`) that support git diffs or remote PR URLs, allowing annotation packaging and AI queries.
- **Flexible annotation commands** (`/plannotator-annotate`, `/plannotator-last`) let users annotate any markdown file or the agent's last message with structured feedback.
- **Private sharing** of plans and annotations uses two modes: small plans in URL hash (zero-server), large plans via AES-256-GCM encrypted short links with auto-delete after 7 days.
- **Zero-knowledge architecture** — server stores only ciphertext; decryption key lives only in the shared URL. This mirrors PrivateBin and is fully open-source and self-hostable.
- **Multi-agent integration** via hooks or slash commands across Claude Code, Copilot CLI, Gemini CLI, OpenCode, Pi, and Codex — plans flow back to the agent automatically on approval.

---

## Core Features

### Visual Plan Review

- Built-in hook activates when the agent finishes planning.
- Plan opens in browser UI; user can **approve** (agent proceeds) or **request changes** (annotations sent back as structured feedback).
- **Plan Diff** view shows what changed when the agent revises a plan.

### Code Review

- `/plannotator-review` (or `!plannotator review` in Codex) reviews current changes or remote PR URLs.
- Package annotations and ask the AI about specific code sections.

### Annotation Commands

| Command | Description |
|---|---|
| `/plannotator-annotate <file.md>` | Annotate any markdown file and send feedback to the agent |
| `/plannotator-last` | Annotate the agent's last response with structured feedback |

---

## Sharing & Collaboration

Plannotator supports private sharing of plans, annotations, and feedback.

- **Small plans** — encoded entirely in the URL hash. No server involved, nothing stored.
- **Large plans** — use a short-link service with **end-to-end encryption** (AES-256-GCM). Server stores only ciphertext; decryption key lives only in the shared URL. Pastes auto-delete after 7 days.

This design mirrors [PrivateBin](https://privatebin.info/) — zero-knowledge storage, fully open-source, self-hostable.

---

## Installation

### Generic (all targets)

**macOS / Linux / WSL:**
```bash
curl -fsSL https://plannotator.ai/install.sh | bash
```

**Windows PowerShell:**
```powershell
irm https://plannotator.ai/install.ps1 | iex
```

Version pinning or provenance verification (SLSA) supported via `--version vX.Y.Z`.

### Per-Agent Setup

| Agent | Setup command(s) |
|---|---|
| **Claude Code** | `/plugin marketplace add backnotprop/plannotator` |
| **Copilot CLI** | `/plugin marketplace add backnotprop/plannotator` + `/plugin install plannotator-copilot@plannotator` |
| **Gemini CLI** | Auto-configures if `~/.gemini` exists; requires ≥0.36.0 |
| **OpenCode** | Add `"plugin": ["@plannotator/opencode@latest"]` to `opencode.json` |
| **Pi** | `pi install npm:@plannotator/pi-extension` |
| **Codex** | No extra setup; use `!plannotator` commands |

Restart the agent after install.

---

## How It Works (Workflow)

1. **Agent finishes planning** → Plannotator hook triggers.
2. **Browser UI opens** with the plan rendered.
3. **User reviews & annotates** (delete, insert, replace, comment) and approves or requests changes.
4. **Feedback delivery** — on approval, agent proceeds; on requested changes, annotations are sent back as structured feedback to the agent.

The same flow applies to code review, except diffs are shown instead of plans.

---

## License

© 2025–2026 backnotprop  
Dual-licensed under Apache-2.0 or MIT (at your option).

---

## Relationships

- RELATES TO: [[claude-code-plugin-marketplace|Claude Code Plugin Marketplace]] — Integration Path
- RELATES TO: [[copilot-cli|Copilot CLI Integration]]
- RELATES TO: [[gemini-cli|Gemini CLI Integration]]
- RELATES TO: [[opencode|OpenCode Integration]]
- RELATES TO: [[pi-extension|Pi Extension Integration]]
- RELATES TO: [[codex|Codex Integration]]

---

## Backlinks

[[Claude Code Plugin Marketplace]]
[[Copilot CLI Integration]]
[[Gemini CLI Integration]]
[[OpenCode Integration]]
[[Pi Extension Integration]]
[[Codex Integration]]
