---
title: "Claude Code + Playwright CLI: Automate QA with Less Tokens"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
created: '2026-04-08'
updated: '2026-12-14'
sources:
  - id: raw/transcripts/claude-code-playwright-cli-automate-qa-with-less-tokens.txt
    type: file
    file: raw/transcripts/claude-code-playwright-cli-automate-qa-with-less-tokens.txt
tags:
  - claude-code
  - playwright
  - cli
  - mcp
  - qa-automation
  - token-optimization
---

# Claude Code + Playwright CLI: Automate QA with Less Tokens

**Source**: [[https://www.youtube.com/watch?v=nN5R9DFYsXY]]

**Ingested**: 2026-04-08  
**Type**: youtube-transcript

---

## Summary

This transcript compares Playwright CLI vs. Playwright MCP (Model-View-Controller Protocol) for browser automation with Claude Code. The core insight is that MCP dumps full page data (accessibility tree) into the context window on every step, causing massive token bloat and accuracy degradation, while CLI writes sticky-note summaries to disk and only reads them when needed, dramatically reducing token consumption and improving accuracy for predictable workflows.

---

## Key Insights

- **MCP token bloat**: Every page navigation in MCP dumps the full accessibility tree (often 1000+ lines of HTML/JSON) into context; 10-step workflows can cost 10× that in tokens.
- **CLI efficiency**: CLI writes YAML page maps (~200 lines) to disk; only read when Claude needs to find specific elements, keeping context window lean.
- **Accuracy trade-offs**: MCP (autopilot) is better for unknown pages or complex debugging flows; CLI excels when you know what to expect (e.g., login forms, known UI patterns).
- **Cost reduction**: CLI reduces token consumption because Claude doesn't need to re-read the entire page on every step; context hygiene matters more than raw power.

---

## Architecture Comparison

### Playwright MCP

| Aspect | Description |
|---|---|
| **Page data flow** | Full accessibility tree dumped to context window on every navigation/action |
| **Context impact** | High — page content competes with code and instructions for token budget |
| **Accuracy** | Higher for unknown pages (full visibility) |
| **Token cost** | High — scales linearly with steps (full page per step) |
| **Best use case** | Debugging unknown UIs, complex multi-path flows |

### Playwright CLI

| Aspect | Description |
|---|---|
| **Page data flow** | Write YAML summary (layout + reference elements) to disk; only read when element lookup is needed |
| **Context impact** | Low — context window holds instructions + plan, not full page state |
| **Accuracy** | High for predictable workflows; may miss subtle UI changes |
| **Token cost** | Low — only reads page when element lookup required |
| **Best use case** | Regression testing, known forms, production verification |

---

## Core Workflow (6 Phases)

1. **Setup** — Provision database, run server, provision test user
2. **Test** — Log in, navigate, perform actions (upload, clicks, form fills)
3. **Verify** — Check conditions (Jira ticket status, bug reproduction)
4. **Clean** — Reset database to initial state
5. **Report** — Generate summary report (screenshots, reproduction steps, recommendations)
6. **Feedback** — Pass report to sub-agent for fix or human review

---

## Key Technical Details

- **Viewport**: Both MCP and CLI use headless mode (no visible browser).
- **Page representation**: CLI uses YAML layout files (~200 lines) instead of HTML accessibility tree (often 1000+ lines).
- **Element targeting**: CLI references elements by `data-ref` attributes in YAML; MCP uses full DOM.
- **Screenshot capture**: Both capture screenshots at each step for documentation.
- **Error handling**: CLI may miss subtle UI changes if not reading full page; MCP sees everything but at high cost.

---

## Token Consumption Example

| Approach | Per-step tokens | 10-step total | Notes |
|---|---|---|---|
| MCP | ~18,000 | ~180,000 | Full page on every step |
| CLI | ~3,000 (when reading page) | ~30,000+ (variable) | Only read when element lookup needed |

The transcript shows a 10-step verification that consumes ~40% of the session with MCP vs. significantly less with CLI (exact numbers vary by page complexity and Claude's need to read page content).

---

## Skill Creator Approach

The creator used the Skill Creator tool to build both MCP and CLI skills by:
1. Passing the official Playwright CLI documentation
2. Adding CLI patterns and best practices
3. Defining dependencies (install Playwright CLI globally)

Both skills are available in the school community for download and production use.

---

## Embedded QA in Bigger Workflows

The transcript proposes embedding QA workflows between research, planning, implementation, and review phases:

```
[Read Ticket] → [Research] → [Plan] → [QA Verify (bug exists?)] → [Implement] → [QA Verify (bug fixed?)] → [Review]
```

This creates a closed-loop automation: AI verifies the bug exists before fixing, then verifies the fix after implementation.

---

## Relationships

- [[tools-and-platforms:claude-code]]
- [[tools-and-platforms:playwright]]
- [[tools-and-platforms:skill-creator]]
- [[tools-and-platforms:sub-agent]]
- [[tools-and-platforms:token-optimization]]
- [[tools-and-platforms:context-hygiene]]

## Backlinks

[[src-18-claude-code-token-hacks-in-18-minutes.txt|18 Claude Code Token Hacks in 18 Minutes]]
[[src-claude-code-superpowers-the-end-of-vibe-coding-full-tutorial.txt|Claude Code Superpowers: The End of Vibe Coding (Full Tutorial)]]
