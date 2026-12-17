---
title: "Claude Code + Playwright CLI: Automate QA with Less Tokens"
type: source-synthesis
domain: tools
status: synthesized
confidence: high
created: "2026-04-08"
updated: "2026-12-10"
sources:
  - id: claude-code-playwright-cli-automate-qa-with-less-tokens
    type: video-transcript
    url: "https://www.youtube.com/watch?v=nN5R9DFYsXY"
    file: raw/transcripts/claude-code-playwright-cli-automate-qa-with-less-tokens.txt
    description: "YouTube transcript demonstrating Claude Code + Playwright CLI for automated QA testing with reduced token consumption vs MCP approach."
    ingested: 2026-04-08
tags:
  - "claude-code"
  - "playwright"
  - "qa-automation"
  - "mcp"
  - "cli"
  - "token-optimization"
---

# Claude Code + Playwright CLI: Automate QA with Less Tokens

[[wikilink:source-synthesis]]

## Summary

This transcript synthesizes a YouTube tutorial demonstrating how to use Claude Code with Playwright CLI to automate quality assurance testing with reduced token consumption and higher accuracy compared to the Playwright MCP approach. The key insight is that CLI-based automation stores page snapshots on disk (as summary YAML files) instead of dumping full page data into the context window on every step, dramatically improving efficiency and accuracy for known-page scenarios.

## Key Insights

- **Playwright CLI vs MCP**: CLI-based automation stores compact YAML summaries to disk per step; full page content is only loaded when the agent needs to inspect specific elements. MCP dumps the full accessibility tree on every step into the context window, consuming many tokens.
- **Token Efficiency**: CLI dramatically reduces token consumption, leading to higher accuracy, especially for workflows where the expected page layout is known.
- **Accuracy Trade-off**: MCP ("autopilot") is better for unknown flows since the agent sees every step. CLI is faster and more accurate for known pages but may miss subtle UI changes that appear between steps.
- **Six-Phase QA Workflow**: Set up DB → Run server → Provision → Log in → Test → Clean up & report. Each phase is orchestrated via a Claude Skill.
- **Report-Driven Automation**: The tool produces rich verification reports (status, reproduction steps, screenshots, YAML layouts) that can be passed to sub-agents for automatic fixes.

## Relationships

- [[playwright]] — browser automation tool
- [[claude-code]] — AI coding assistant
- [[mcp]] — Model Context Protocol (the protocol Playwright originally used)
- [[qa-automation]] — automated quality assurance
- [[skill-chaining]] — embedding skills into larger automation workflows

## References

- YouTube video: <https://www.youtube.com/watch?v=nN5R9DFYsXY>
- Playwright CLI documentation
- Testbrite MCP (sponsor, mentioned in transcript)
