# Claude Cheat Sheet: A Complete Guide to Anthropic's AI

Source: https://www.eweek.com/news/claude-ai-anthropic-guide-2026/
Author: Aminu Abdullahi (eWeek), published Apr 7, 2026 · ~10 minute read
Captured: 2026-12-25 via browser-UA curl (direct fetch Cloudflare-blocked)
Type: article
Directive origin: raw/notes/2026-04-14-new-source-batch-ingestion-directive.md — Tier 4, source 15 of 17 ("an eWeek Claude guide")

---

## What is Claude?

Claude is a family of AI models developed by Anthropic for conversational, writing, research, coding, and analysis tasks. Like other large language models, Claude doesn't know things the way a person does — it's a transformer-based model trained to predict the most useful sequence of words given its input.

What sets it apart, according to Anthropic, is that it was designed from the start around "constitutional AI," a framework intended to make the model's responses more reliable and less harmful by baking in principles rather than relying entirely on human feedback.

The product in 2026 has grown well beyond a chat window: Claude can browse the web, control a computer's mouse and keyboard, analyze uploaded files, generate interactive charts directly in chat, and power an expanding ecosystem of workplace integrations.

## Who made Claude?

Claude is the flagship product of Anthropic, an AI safety company founded in 2021 by Dario Amodei, Daniela Amodei, and several colleagues who previously worked at OpenAI. The company describes its mission as building AI that is safe, beneficial, and understandable.

Anthropic has attracted significant investment from major technology players, with both Google and Amazon holding substantial financial stakes. The company employs more than 2,000 people and counts itself among the handful of organizations building "frontier models."

Controversy: In early 2026, a legal battle erupted with the Trump administration after contract negotiations for Pentagon AI soured. A federal judge ultimately blocked the government from banning federal agencies and contractors from using Claude, describing the move as unconstitutional retaliation against a company that had publicly disagreed with the government's contracting terms. The case is ongoing.

## Core capabilities at a glance

- **Chat:** Question answering, brainstorming, planning, drafting text in/out, across virtually any subject.
- **Write:** Emails, reports, summaries, scripts, social media posts, long-form content with adjustable tone/style.
- **Code:** Writing, debugging, explaining code across languages; building apps for non-developers. The dedicated Claude Code terminal tool handles larger codebases.
- **Deep research:** Crawls the web, gathers sources, returns cited structured reports on complex topics.
- **Analyze:** Upload spreadsheets, PDFs, images, charts, screenshots for interpretation/extraction/summarization.
- **Artifacts:** Live interactive content directly in chat — charts, diagrams, small functional web apps — without a side panel.
- **Computer:** Controls a computer's mouse, keyboard, and screen for multi-step tasks across applications; research preview for Pro and Max users on macOS.
- **Code review:** Claude Code's Code Review feature deploys multiple agents simultaneously to find bugs in a pull request and rank them by severity before merge.
- **Voice mode:** Real-time voice chat in the mobile apps, with a selection of AI voices.
- **MCP (Model Context Protocol):** A bridge that lets Claude connect directly to data in Slack, Google Drive, or GitHub to "read" conversations and files in real-time.
- **Skills:** Save "folders" of brand guidelines, tones, or instructions that Claude automatically applies to new projects.
- **Long-context handling:** Up to 20 files at a time for long legal documents or massive codebases.

**Claude Cowork** — Anthropic's enterprise productivity platform — allows companies to build private "plugin marketplaces" (customized versions of Claude trained on their workflows/terminology) for departments ranging from legal to investment banking. Claude can hand off tasks between Excel and PowerPoint in a single session, passing context without re-explanation.

## Where is Claude available?

- Web: claude.ai in any modern browser.
- Mobile: iOS and Android apps with voice chat and file upload.
- Desktop: macOS and Windows apps.
- IDEs: VS Code, Cursor, JetBrains integrations, plus the Claude Code terminal tool.
- Chrome: official extension for all paid subscribers.
- Enterprise cloud: Anthropic API, Amazon Bedrock, Google Cloud Vertex AI.

Cowork connectors: Google Workspace, DocuSign, FactSet, WordPress, LegalZoom; Excel/PowerPoint add-ins. Companies including Slack, S&P Global, and Apollo have built plugins for joint customers.

## How much does Claude cost?

Pricing runs free to $200/month for individuals, with separate business and enterprise tiers. At the $20 Pro price it is competitive with ChatGPT Plus and slightly cheaper annualized.

- Free ($0): Basic Sonnet access, daily rate limits, core features.
- Pro ($20/mo): All models including Opus, deep research, Claude Code, Cowork, higher limits, Projects & Artifacts.
- Max ($100 or $200/mo — 5× or 20× Pro usage): Priority access, early features, Chrome extension.
- Team ($25/user/mo, 5-seat min): Shared workspaces, admin controls. Premium tier $125/user/mo.

API pricing (as of April 2026), token-based:
- Claude Opus 4.6: $5/M input, $25/M output.
- Sonnet 4.6: $3/M in, $15/M out.
- Haiku 4.5: $1/M in, $5/M out (budget option).
- Prompt caching cuts costs up to 90% for repeated contexts; batch processing offers 50% off async jobs.

Claude Code's Code Review carries a separate cost — typically $15–$25 per pull request depending on change size — available only to Team and Enterprise accounts.

## Which AI models power Claude?

Three model lines:
- **Claude Opus 4.6 (Flagship):** Complex agentic workflows, deep coding, large codebases, strategic reasoning, long-running tasks.
- **Claude Sonnet 4.6 (Default):** Default for free/Pro users; balances speed with strong coding, computer use, and knowledge work.
- **Claude Haiku 4.5 (Efficient):** High-volume API use where cost efficiency matters more than maximum capability.

Opus 4.6 and Sonnet 4.6 were both released Feb 2026, sharing a focus on agentic tasks. A future model codenamed "Mythos" is reportedly under development, expected to surpass Opus 4.6, with no confirmed release date as of writing.

## What's new in Claude in 2026?

**Computer use:** Claude navigates a computer on your behalf — clicking, typing, opening apps, running tests. It first reaches for direct connectors (Slack, Google Calendar) and drops to screen control only when no connector exists. Requires explicit permission before entering each new application; stoppable at any time. Pro/Max on macOS, via Claude Cowork and Claude Code.

**Interactive visualizations in chat:** Interactive charts/diagrams generated inside the chat window (not a side panel), on by default for free users, adjustable on the fly.

**Code Review in Claude Code:** Dispatches a team of agents to inspect a code change simultaneously; agents cross-check findings to filter false positives, then rank issues by severity, returning a single high-signal summary plus inline line-attached notes. Anthropic internally says it raised the share of code submissions getting substantive review comments from 16% to 54%. $15–$25/PR, Team/Enterprise plans.

**Cowork expands:** Private plugin marketplaces; new connectors (Google Workspace, DocuSign, FactSet, WordPress, LegalZoom); single-workflow Excel↔PowerPoint handoff passing context between both.

## Privacy, data, and security

- Claude now trains on user conversations **by default** (a change from its earlier stance); users can opt out via settings; "Incognito chats" (temporary mode) available.
- SOC 2 and ISO 27001 certifications. Enterprise: customer-managed encryption keys, audit logs, admin controls; isolation controls and private cloud configurations by tier.
- Anthropic's Threat Intelligence Report flagged criminal misuse: a criminal operation used Claude Code for large-scale data theft against hospitals, emergency services, and government agencies. North Korean IT operatives used Claude-generated resumes and coding assistance to obtain remote jobs at American companies, funneling salaries back to Pyongyang; Anthropic banned the accounts and added safety measures.
- Conversations can be subpoenaed and produced in legal proceedings.

## Competitors

- ChatGPT (OpenAI): market leader by usage; GPT-5 family covers reasoning, coding, image gen, computer use, real-time web search.
- Gemini (Google): strong multimodal; deeply integrated into Workspace, Android, Search.
- Microsoft Copilot: runs on OpenAI models; built into Windows, Edge, Teams, Office 365.
- Perplexity AI: citation-first research; weaker on creative tasks; no image generation.
- Meta AI (Llama): open-weight across Facebook/Instagram/WhatsApp; popular for self-hosting.
- xAI Grok: real-time social intelligence integrated with X; bundled with X Premium.
- DeepSeek (China): strong reasoning at low/no cost; data-privacy concerns.

For coding, Claude Code is a serious competitor to Cursor and GitHub Copilot. OpenAI, Anthropic, and Google have reportedly collaborated against unauthorized model "distillation" by Chinese AI labs.

## Criticisms, limitations, open questions

- Accuracy: confident incorrect output is possible; fact-check mission-critical results.
- Features: no image or video generation (gap vs ChatGPT/Gemini).
- Web search: slower than competitors; less detailed sourcing than ChatGPT's hover-citation.
- Privacy: training opt-out rather than opt-in.
- Misuse: documented criminal use per Anthropic's own threat reports.
- Legal: ongoing federal Pentagon-contract dispute creates regulatory/reputational uncertainty.

## Getting started

Sign up free at claude.ai; write specific prompts (format, audience, length); for complex problems ask it to work step-by-step. Manage privacy in Settings > data controls (chat history off, memory toggle). Developers: console.anthropic.com for API keys; Claude Code available on Pro and above.

Quick-start checklist (verbatim from article):
- Visit claude.ai and sign up for free.
- Install the iOS or Android app for voice chat.
- Upgrade to Pro for deep research, Opus access, and Claude Code.
- Connect Google Drive or Slack via Claude Cowork for workplace workflows.
- Adjust memory and data settings in Settings > Personalization.