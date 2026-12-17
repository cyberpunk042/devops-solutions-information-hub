---
title: Gemma 4 + SearXNG = 100% FREE & PRIVATE OpenClaw (Full Setup)
type: source-synthesis
domain: tooling
status: synthesized
confidence: high
created: '2026-04-08'
updated: '2026-12-11'
sources:
  - id: T0CKsU0hQx4
    type: youtube-transcript
    url: https://www.youtube.com/watch?v=T0CKsU0hQx4
    file: raw/transcripts/gemma-4-searxng-100-free-amp-private-openclaw-full-setup.txt
tags:
  - gemma-4
  - searxng
  - privacy
  - self-hosted
  - ollama
  - openclaw
---

# Gemma 4 + SearXNG = 100% FREE & PRIVATE OpenClaw (Full Setup)

Source [[wikilink:src-gemma-4-searxng-100-free-amp-private-openclaw-full-setup.md]]

This note synthesizes a YouTube transcript explaining how to run OpenClaw completely free and 100% privately using Google's Gemma 4 models and the self-hosted SearXNG web search provider.

## Summary

The video demonstrates a full-stack setup: Gemma 4 models via Ollama for local LLM inference, combined with SearXNG for private, self-hosted web search. Both components run entirely on the user's machine with no data leaving the device.

### Gemma 4 models

Google released four open-source Gemma 4 models:
- **Mobile-optimized**: E2B (7.2 GB) and E4B (9.6 GB) — support text, image, video, and audio
- **Desktop-optimized**: 26B (256K context) and 31B (256K context) — support text and image only

The E4B mobile model demonstrated strong tool-calling ability for multi-step agentic tasks (web search → summarization → report generation → ClickUp/email integration), even with prolonged sessions.

### Setup steps

1. **Install Ollama** on the host device.
2. **Pull Gemma models** via `ollama pull gemma:4b` (or other variants).
3. **Configure OpenClaw** to use Ollama locally (`openclaw space configure` → Model → Ollama).
4. **Install Docker** for containerized deployment.
5. **Deploy SearXNG** via Docker command.
6. **Configure SearXNG** to use JSON format (default is HTML, but OpenClaw expects JSON).
7. **Restart services** to flush configuration changes.

### Alternative: Cloud tier

Ollama offers a $20/month cloud plan supporting larger models (Kimmy K2.5, GLM 5, MiniMax M2.7) for users lacking local resources.

## Key Insights

- **Mobile-first potential**: Even small E4B/E2B models demonstrate capable tool calling, enabling agentic workflows on resource-constrained devices.
- **Zero-leak privacy**: Full stack (LLM inference + web search) runs entirely locally; no data leaves the machine.
- **Ollama-native integration**: No custom coding required—Ollama integrates directly with OpenClaw.
- **SearXNG JSON hack**: Manually editing `settings.yaml` to add JSON format enables compatibility with OpenClaw's expected output.

## Relationships

- RELATES TO: [[openclaw-command-center|OpenClaw Command Center]]
- RELATES TO: [[claude-code-now-has-eyes-playwright-mcp-integration|Claude Code Now Has Eyes | Playwright MCP Integration]]
- RELATES TO: [[obsidian-claude-code-the-second-brain-setup-that-actually-works|Obsidian + Claude Code: The Second Brain Setup That Actually Works]]

## Backlinks

[[openclaw-command-center|OpenClaw Command Center]]
[[src-claude-code-now-has-eyes-playwright-mcp-integration.txt|Claude Code Now Has Eyes | Playwright MCP Integration]]
[[src-obsidian-claude-code-the-second-brain-setup-that-actually-works|Obsidian + Claude Code: The Second Brain Setup That Actually Works]]
