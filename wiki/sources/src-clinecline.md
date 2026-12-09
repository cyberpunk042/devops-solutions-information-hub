---
title: Cline AI Agent for CLI and Editor Automation
source_id: src-clinecline
raw_path: raw/articles/clinecline.md
ingest_date: 2026-12-05
authors: null
publish_date: 2026-04-15
type: source-synthesis
url: https://github.com/cline/cline
domain: ecosystem-projects
status: draft
confidence: high
created: 2026-12-05
updated: 2026-12-05
sources:
  - id: cline-repo-2026
    type: documentation
    url: https://github.com/cline/cline
tags:
  - ai-agent
  - cli
  - editor
  - claude
  - mcp
maturity: growing
---

# Cline AI Agent for CLI and Editor Automation

**Cline** is an AI assistant extension that combines command-line and editor capabilities to perform autonomous software development tasks with human-in-the-loop oversight. It runs as a VS Code extension (or via CLI) and leverages Claude Sonnet's agentic coding to break down complex tasks, execute terminal commands, read/edit files, launch a headless browser, and extend itself via the Model Context Protocol (MCP).

---

## Summary

Cline is a human-in-the-loop autonomous coding agent that runs as a VS Code extension or CLI tool. It integrates terminal execution, file editing, browser automation, and MCP tool extension to handle complex software development workflows while requiring explicit approval for each file change or command. The agent analyzes project structure, executes tasks step-by-step, monitors errors in real time, and provides checkpoints for rollback and comparison.

---

## Key Insights

- **Safety by design**: Every file change and terminal command requires explicit operator approval via GUI, avoiding unsafe autonomous actions.
- **Multi-modal execution**: Combines CLI, editor, and headless browser automation in a single workflow, enabling full-stack development tasks.
- **MCP extensibility**: Users can extend Cline's capabilities by asking it to "add a tool", which creates and installs custom MCP servers.
- **Context management**: Smart file reading, regex searches, and AST analysis keep context size manageable for large codebases.
- **Enterprise-ready**: Supports SSO, audit trails, private networking, and self-hosted deployments for team and organizational use.

---

## Relationships

- [[claude-agent-sdk-and-managed-agents]] — Cline builds on Claude's agent SDK patterns and managed agents.
- [[model-context-protocol]] — MCP enables tool extension and custom server integration.
- [[anthropic-effective-harnesses-long-running-agents]] — Cline exemplifies long-running agent patterns with human oversight.
- [[obsidian-notebooklm]] — Similar in spirit to AI-assisted knowledge work but focused on coding tasks.

---

## Core Capabilities

### Human-in-the-Loop Safety
- Every file change and terminal command requires explicit operator approval through a GUI panel.
- Checkpoint system snapshots the workspace at each step, allowing diff comparison and rollback.
- Operators can restore to any checkpoint via `Restore Task and Workspace` or `Restore Workspace Only`.

### Task Execution
1. **Intake** – Accept natural-language tasks with optional images (for mockup-to-app or bug reproduction).
2. **Discovery** – Analyze file structure, run regex searches, and selectively read relevant files to avoid context overflow.
3. **Execution** – Perform operations step-by-step, monitoring linter/compiler errors and terminal output, reacting in real time.
4. **Delivery** – Present final result with a ready-to-run terminal command.

### File Editing
- Direct creation and editing within the editor, showing a diff view.
- Operator can edit or revert changes directly in the diff view or provide chat feedback.
- All changes recorded in file Timeline for easy auditing and rollback.
- Monitors linter/compiler errors to proactively fix missing imports and syntax issues.

### Terminal Execution
- Executes commands in VS Code's integrated terminal (v1.93+ shell integration).
- Supports long-running processes with "Proceed While Running" to continue the task while the command runs in the background.
- Receives real-time terminal output, enabling reaction to build failures or server issues.

### Browser Use
- Leverages Claude Sonnet's **Computer Use** capability to launch a headless browser.
- Perform clicks, typing, and scrolling; capture screenshots and console logs.
- Enables interactive debugging, end-to-end testing, and visual bug fixes without manual copy-paste.

### Tool Extension via MCP
- Ask Cline to "add a tool" and it creates and installs a custom MCP server.
- Examples: fetch Jira tickets, manage AWS EC2 instances, pull PagerDuty incidents.
- Custom tools become available in future tasks.

### Context Injection
- `@url` – Fetch and convert a URL to markdown.
- `@problems` – Add workspace errors/warnings for Cline to address.
- `@file` – Inject a file's contents without separate read approval.
- `@folder` – Add entire folder contents for faster context loading.

---

## Supported APIs and Models

- **Providers:** OpenRouter, Anthropic, OpenAI, Google Gemini, AWS Bedrock, Azure, GCP Vertex, Cerebras, Groq.
- **Local models:** Configure any OpenAI-compatible endpoint or use LM Studio/Ollama.
- **Model fetching:** OpenRouter users get automatic updates with the latest model list.
- **Usage tracking:** Total tokens and cost reported at every step.

---

## Enterprise and Ecosystem

- **Enterprise tier** adds SSO (SAML/OIDC), global policies, audit trails, VPC/private link, and self-hosted/on-prem deployments.
- **CLI version** (`npm install -g cline`) supports headless CI/automation workflows.
- **Subagents** and **Skills** (reusable agent instructions) extend autonomy and reusability.
- **Hooks** system injects custom logic into Cline's workflow.

---

## Technical Notes

- **Repository:** https://github.com/cline/cline
- **License:** Apache 2.0 © 2026 Cline Bot Inc.
- **Community:** Discord, Reddit r/cline, Feature Requests GitHub Discussions.

---

*Synthesized from raw/articles/clinecline.md (2026-04-15 ingest).*
