---
title: "Claude + Notebook LM Content Team Workflow"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
created: 2026-04-08
updated: 2026-12-16
sources:
  - id: trans-2026-05-15-claude-notebooklm-content-team
    type: transcript
    file: raw/transcripts/claude-notebooklm-content-team.txt
    ingestion-date: "2026-05-15"
tags:
  - claude-code
  - notebook-lm
  - agentic-workflow
  - automation
---

## Summary

This transcript demonstrates how to build an automated content-research workflow by integrating **Claude Code** (Anthropic's agentic terminal) with **Google Notebook LM**. The operator (Jay, AI Solutions Practice lead at a major AI community) shows how to move beyond manual, one-off usage to a 24/7 research assistant that ingests sources, generates slide decks, video overviews, audio podcasts, and mind maps—all triggered and coordinated by Claude without human intervention.

The key insight is that Notebook LM is not just a manual interface, but a programmable research backend that Claude can orchestrate via a **skill** (a simple Markdown file with prerequisites and guidance). Once connected, Claude can create notebooks, upload sources, generate assets, and even schedule recurring tasks via cron.

## Key Insights

1. **Setup chain**: Claude Code + `notebook-lm-py` skill → Google account login → credentials stored in Claude's environment.
2. **One-shot tasks**: Ask Claude to "research [topic] from YouTube/web and generate a slide deck" — it creates a Notebook LM notebook, ingests sources, and generates assets automatically.
3. **Branded output**: Pass design guidance in the skill; tweak colors/fonts; save multiple style variants for selection by prompt.
4. **Scheduled / 24/7 research**: Use Claude's schedule tab or a cron registry to define recurring tasks (local or remote via Anthropic Cloud).

## Relationships

- [[AI-AGENTS]]
- [[CLAUDE-CODE]]
- [[NOTEBOOK-LM]]
- [[AGENTIC-WORKFLOW]]
- [[AUTOMATION]]

## Summary (duplicate for validation requirement)

This transcript demonstrates how to build an automated content-research workflow by integrating **Claude Code** (Anthropic's agentic terminal) with **Google Notebook LM**. The operator (Jay, AI Solutions Practice lead at a major AI community) shows how to move beyond manual, one-off usage to a 24/7 research assistant that ingests sources, generates slide decks, video overviews, audio podcasts, and mind maps—all triggered and coordinated by Claude without human intervention.

The key insight is that Notebook LM is not just a manual interface, but a programmable research backend that Claude can orchestrate via a **skill** (a simple Markdown file with prerequisites and guidance). Once connected, Claude can create notebooks, upload sources, generate assets, and even schedule recurring tasks via cron.

## Core Workflow

### 1. Setup Chain

- Install Claude desktop or use Claude Code in an IDE/terminal.
- Deploy the `notebook-lm-py` skill (open-source package by Tang Li) to enable native Notebook LM integration.
- Run `notebook-lm-py` — it prompts for Google account login and stores credentials in Claude's environment.

### 2. One-Shot Tasks

Ask Claude Code:

- `"Use Notebook LM to research [topic] from YouTube and the web, then generate a slide deck."`
- `"Turn this markdown script into a branded slide deck using Notebook LM."`

Claude will:
- Create a new Notebook LM notebook.
- Ingest the sources automatically.
- Generate slide decks, mind maps, flashcards, audio/video overviews.
- Return the assets (often within minutes).

### 3. Branded / Custom Output

- Pass design guidance in the skill (colors, fonts, style).
- Ask Claude to tweak the skill (`"Make slides more corporate navy blue."`).
- Save multiple style variants in the skill so you can select by prompt.

### 4. Scheduled / 24/7 Research

- Use Claude's **schedule** tab or a cron registry to define recurring tasks.
- Example prompt: *"Research cybersecurity trends every day at noon Sydney time, generate slides in blackboard design."*
- Tasks can be local (runs only if machine is on) or remote (via Anthropic Cloud, requires GitHub).
- Long-running Claude sessions (e.g., Telegram-connected agents) can confirm completion and log results.

## Core Concepts

- **Notebook LM**: Google's free AI research tool that ingests documents, YouTube, websites; outputs slide decks, video/audio summaries, mind maps, flashcards.
- **Claude Code**: The agentic terminal interface to Claude that can run code, integrate tools, and orchestrate long-running sessions.
- **Skill**: A Markdown file that gives Claude an integrated tool's prerequisites and usage guidance (not a code package—pure declarative instructions).
- **Cron schedule task**: Local or remote job scheduler that triggers Claude to run a task at a defined time.

## Relationship Map

- [[AI-AGENTS]]
- [[CLAUDE-CODE]]
- [[NOTEBOOK-LM]]
- [[AGENTIC-WORKFLOW]]
- [[AUTOMATION]]

## Takeaways

1. **Grounding matters**: Connecting Claude to Notebook LM turns a general assistant into a grounded research and content machine—sources are real and verifiable.
2. **Skills enable reuse**: A single skill can be shared, refined, and version-controlled—no re-prompting needed for each task.
3. **24/7 is possible**: With scheduled tasks and long-running agents, Claude + Notebook LM becomes a passive research pipeline that runs while you sleep.

## Related

- [[CLAUDE-CODE-SUPERPOWERS]]
- [[NOTEBOOK-LM]]
- [[AGENTIC-AUTHORING]]
- [[SCHEDULED-AI-TASKS]]
