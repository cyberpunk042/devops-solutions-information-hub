---
title: "Synthesis: notebooklm-py — Unofficial Google NotebookLM Python API"
type: source-synthesis
domain: tools-and-platforms
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: notebooklm-py-official-docs
    type: documentation
    url: "https://github.com/teng-lin/notebooklm-py"
tags:
  - google
  - notebooklm
  - python-api
  - agent-skills
  - cli
  - unofficial
layer: 1
---

# Synthesis: notebooklm-py — Unofficial Google NotebookLM Python API

## Summary

notebooklm-py is an unofficial Python API and agentic skill for Google NotebookLM that provides full programmatic access to NotebookLM's features—including capabilities not exposed in the web UI—via Python, CLI, and AI agents like Claude Code, Codex, and OpenClaw. Developed by teng-lin, the package supports macOS, Linux, and Windows, requires a browser for initial OAuth authentication, and is MIT licensed with 9.5K GitHub stars, 1.2K forks, and 655 commits as of March 2026 (v0.3.4 latest). Key capabilities include notebook management, source ingestion (URL, file, text), web research with auto-import, multi-modal artifact generation (audio, video, cinematic-video, quiz, flashcards, slide-deck, infographic, mind-map, data-table, report), structured downloads in multiple formats, programmatic sharing, and agent integration via skill installation to Claude Code, Codex, and OpenClaw directories.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | teng-lin/notebooklm-py GitHub repository |
> | Type | documentation (README + code) |
> | Maintainer | teng-lin |
> | License | MIT |
> | Project home | https://github.com/teng-lin/notebooklm-py |
> | Ingested | 2026-04-08 |

## Key Insights

1. **Unofficial but comprehensive API surface** — While not an official Google product, the package exposes NotebookLM's full feature set programmatically, including capabilities absent from the web UI (batch artifact downloads, structured export formats, programmatic sharing). This makes it valuable for automation, integration with other tools, and custom workflows that exceed manual web interaction.

2. **Multi-modal generation pipeline** — The package supports generation of 10+ artifact types: audio (4 formats, 3 lengths, 50+ languages), video (3 formats, 9 styles), cinematic-video, quiz, flashcards, slide-deck, infographic, mind-map, data-table, and report. All support optional wait-for-completion polling and download in multiple formats (JSON, Markdown, HTML, PDF, PPTX, PNG, CSV). This creates a unified interface for NotebookLM's generative capabilities regardless of output modality.

3. **Agent-ready by design** — The `notebooklm skill install` command directly installs to `~/.claude/skills/notebooklm` and `~~/.agents/skills/notebooklm`, and the package also supports `npx skills add teng-lin/notebooklm-py` via the open skills ecosystem. This first-class agent integration means it's not just a CLI library—it's designed as a first-class component in the agentic workflow.

4. **Programmatic sharing and persistence** — Unlike the web UI's manual sharing UI, notebooklm-py provides `notebooklm share status` and client.sharing methods for programmatic permission and link management. Chat history can be saved directly to notebook notes with `notebooklm ask "<question>" [--save-as-note]`, enabling persistent conversation histories that outlive the current session.

5. **Structured export formats** — Quiz, flashcards, slide-deck, infographic, and mind-map outputs can be downloaded in machine-readable formats (JSON, Markdown, HTML, PPTX, PDF, PNG, CSV, JSON). This enables downstream processing, batch automation, and integration with other tools that consume structured data rather than rendered UI.

> [!warning] Unofficial status may affect API stability
> Source statement: "Unofficial Python API". While the package has substantial adoption (9.5K stars) and comprehensive coverage, it is not an official Google product and therefore may not receive the same stability guarantees or feature-parity cadence as official APIs. Users should be prepared for potential breaking changes or delayed feature support when compared to Google's official interfaces.

## Deep Analysis

### API architecture

The client follows a namespace-based pattern:

- `client.notebooks` — CRUD operations for notebooks (create, list, get, rename, delete)
- `client.sources` — Source management (add_url, add_text, add_file, list, delete) with support for web research (`start_fast_research`, `start_deep_research`) that auto-imports results
- `client.chat` — Interactive chat (`ask`, `get_history`)
- `client.artifacts` — Generation and download of all 10+ artifact types, with `wait_for_completion` polling for long-running operations
- `client.research` — Programmatic web research with auto-import
- `client.notes` — Notebook note management
- `client.sharing` — Share management (permissions, links)

This organization mirrors NotebookLM's conceptual model while exposing async Python methods that mirror the web UI's actions. The `--wait` and `--json` flags on CLI commands enable both synchronous workflows and structured output consumption.

### Agent integration pattern

The skill installation mechanism (`notebooklm skill install`) copies the package's agent skill definitions to the standard skill directories used by Claude Code, Codex, and OpenClaw. This means agents can invoke NotebookLM capabilities as first-class tools without requiring the user to manually configure API keys or endpoints—the skill handles authentication via the stored `~/.notebooklm/profiles/default/storage_state.json` file (or `NOTEBOOKLM_AUTH_JSON` environment variable for CI/CD).

This pattern aligns with the broader agent-skills ecosystem specification (agentskills.io), which notebooklm-py appears to follow given its compatibility with multiple agentic runtimes. The package serves as a bridge between Google's closed NotebookLM product and the open agentic tooling ecosystem.

### Use cases enabled

- **Automation pipelines** — Generate flashcards from lecture notes, create quiz batches, produce slide decks from meeting notes—all via script without web UI interaction
- **Custom UI development** — Build bespoke interfaces (e.g., web dashboards, terminal tools) that leverage NotebookLM's generative capabilities without exposing the full NotebookLM web app
- **Multi-step research** — Use `start_deep_research` to automatically gather sources, then chain generation commands to produce reports, mind maps, or data tables from the research
- **Content production workflows** — Turn voice notes (via Rambler-style input) into polished text, then generate structured outputs (quiz, flashcards, reports) from the cleaned content
- **Batch export** — Download all generated content in preferred formats for archival, sharing, or downstream processing

### Operational considerations

- **Authentication** — Initial login opens a browser for Google OAuth; credentials are stored locally (not in the package). The `NOTEBOOKLM_AUTH_JSON` environment variable supports headless/CI scenarios.
- **Platform support** — Tested on macOS, Linux, Windows; requires a browser for initial auth but subsequent operations are browser-independent.
- **Rate limits** — The source documentation does not mention rate limits; users should monitor for API throttling in high-volume automation scenarios.
- **Version stability** — v0.3.4 (March 2026) is the latest at time of ingestion; users should track the GitHub repo for updates, especially given the unofficial status.

## Open Questions

- What is the official Google stance on the notebooklm-py project? Is it acknowledged or discouraged?
- Does Google provide any official API that may eventually replace or deprecate notebooklm-py?
- Are there any features in the official NotebookLM web UI that are missing from the Python API?
- How frequently does the package track new NotebookLM features? Is there a known lag?
- Are there any usage quotas or billing implications for automating NotebookLM via this unofficial API?

## Operational scaffold notes for integration

These notes feed into decisions about integrating notebooklm-py into a workflow:

- **Authentication management** — For team usage, consider a shared `NOTEBOOKLM_AUTH_JSON` environment variable or a centralized credential store rather than individual browser-based logins.
- **Error handling for generation** — Long-running generation tasks (`--wait`) should have timeouts configured to prevent indefinite blocking; the package's polling mechanism may need wrapping for production robustness.
- **Structured output consumption** — For downstream automation, prefer formats that are machine-readable (JSON, CSV) over rendered formats (PDF, PPTX) when possible.
- **Skill version pinning** — Since this is an unofficial package, consider pinning to a specific version in CI/CD pipelines to avoid unexpected breakage from updates.

## Relationships

- DERIVED FROM: [[notebooklm-py-official-docs|Synthesis: notebooklm-py — Unofficial Google NotebookLM Python API]]
- FEEDS INTO: [[notebooklm-ecosystem|NotebookLM Ecosystem]]
- RELATES TO: [[llm-wiki-pattern|LLM Wiki Pattern]]
- IMPLEMENTS: [[agent-skills-specification|Agent Skills Specification]]

## Backlinks

[[src-notebooklm-py-official-docs|Synthesis: notebooklm-py — Unofficial Google NotebookLM Python API]]
[[NotebookLM Ecosystem]]
[[llm-wiki-pattern|LLM Wiki Pattern]]
[[Agent Skills Specification]]
