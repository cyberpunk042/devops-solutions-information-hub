---
title: "Source — NotebookLM Claude Code Skill — PleasePrompto"
type: source-synthesis
domain: ai-agents
subdomain: tools
status: synthesized
confidence: high
maturity: seed
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: pleaseprompto-notebooklm-skill
    type: article
    url: https://github.com/PleasePrompto/notebooklm-skill
    file: raw/articles/pleasepromptonotebooklm-skill.md
    description: "GitHub repository for the NotebookLM Claude Code Skill, a local implementation that lets Claude Code chat directly with Google NotebookLM for source-grounded, citation-backed answers."
    author: PleasePrompto
    published: 2026-04-08
    ingested: 2026-04-08
tags:
  - notebooklm
  - claude-code-skill
  - browser-automation
  - source-grounded
  - google-notebooklm
  - 2026
  - source-synthesis
---

# Source — NotebookLM Claude Code Skill — PleasePrompto

**GitHub:** https://github.com/PleasePrompto/notebooklm-skill  
**Ingested:** 2026-04-08  
**Type:** Claude Code Skill (Python, local automation)  
**License:** Apache-2.0 (per repository)

---

## Summary

The **NotebookLM Claude Code Skill** is a local implementation that lets local Claude Code installations query Google NotebookLM directly from the CLI, bypassing the copy-paste dance between browser and editor. It runs as a Python-based Claude Skill (not an MCP server) and uses Chrome-based browser automation via Patchright to interact with NotebookLM, retrieve answers, and feed them back into Claude Code's conversation.

Key features:
- **Source-grounded responses** — answers only from uploaded documents in NotebookLM, drastically reducing hallucinations
- **Direct integration** — Claude asks and receives answers programmatically, no manual switching
- **Smart library management** — save NotebookLM links with tags and descriptions, auto-select the right notebook
- **Self-contained** — isolated Python environment (`.venv`) auto-created on first use

---

## Key Insights

1. **Source-Grounded Answers via Google NotebookLM** — The skill's core value is bypassing local RAG's token consumption and hallucination risks by leveraging Google NotebookLM's pre-processed, source-grounded synthesis. Instead of reading multiple documentation files repeatedly (burning thousands of tokens), Claude asks NotebookLM which reads uploaded documents once, synthesizes answers with citations, and returns them with minimal token overhead.

2. **Local Implementation via Claude Code Skills** — This skill runs as a Python-based Claude Skill (not MCP), making it compatible with local Claude Code installations only. The web UI runs skills in a sandbox without network access, which this skill requires for browser automation. Installation is a simple git clone to `~/.claude/skills/` with no global dependencies.

3. **Chrome-Based Browser Automation with Patchright** — The skill uses Patchright (Playwright-based) to automate real Chrome (not Chromium) for maximum reliability, consistent browser fingerprinting, and better anti-detection with Google services. Each question opens a fresh browser, asks the question, gets the answer, adds a follow-up prompt to encourage comprehensive queries, then closes immediately.

4. **Stateless Session Model with Smart Library Management** — Unlike the MCP server's persistent sessions, this skill uses a stateless model: each question is independent. However, the notebook library persists across sessions. The "Is that ALL you need to know?" follow-up prompt encourages Claude to ask comprehensive follow-ups when needed, bridging the gap in multi-step research.

5. **Security by Isolation** — All data — notebook library (`library.json`), authentication info (`auth_info.json`), and browser state — is stored locally within the skill directory (`~/.claude/skills/notebooklm/data/`). The `.gitignore` excludes this directory, preventing accidental commits. Users are advised to use a dedicated Google account for automation rather than their primary account.

6. **Direct Integration vs. Manual Copy-Paste** — The manual workflow: NotebookLM in browser → Copy answer → Paste in Claude → Copy next question → Back to browser... The skill workflow: Claude researches directly → Gets answers instantly → Writes correct code. The time saved compounds across research sessions, especially for complex multi-document queries.

7. **Comparison to Local RAG Tradeoffs** — Local RAG requires hours of setup (embeddings, chunking, vector DB) and still suffers from retrieval gaps and hallucination on missing information. NotebookLM requires only 5 minutes to set up but provides expert synthesis across 50+ documents with citation-backed answers and zero infrastructure to maintain.

---

## Core Paradigm

### The Problem

When Claude Code tries to "search through my local documentation":
- **Massive token consumption** — reading multiple files repeatedly
- **Inaccurate retrieval** — keyword searches miss context and connections
- **Hallucinations** — fills gaps with plausible-sounding APIs
- **Manual copy-paste** — constant switching between NotebookLM browser and editor

### The Solution

This skill lets Claude Code chat directly with **NotebookLM** — Google's source-grounded knowledge base powered by Gemini 2.5 — that provides intelligent, synthesized answers exclusively from uploaded documents.

```
Your Task → Claude asks NotebookLM → Gemini synthesizes answer → Claude writes correct code
```

No more copy-paste: Claude asks questions directly and gets answers straight back in the CLI.

---

## Why NotebookLM, Not Local RAG?

| Approach | Token Cost | Setup Time | Hallucinations | Answer Quality |
|----------|------------|------------|----------------|----------------|
| Feed docs to Claude | Very high | Instant | Yes | Variable retrieval |
| Web search | Medium | Instant | High | Hit or miss |
| Local RAG | Medium-High | Hours (embeddings, chunking) | Medium | Depends on setup |
| **NotebookLM Skill** | **Minimal** | **5 minutes** | **Minimal** — source-grounded only | **Expert synthesis** |

### What Makes NotebookLM Superior?

1. **Pre-processed by Gemini** — upload docs once, get instant expert knowledge
2. **Natural language Q&A** — not just retrieval — actual understanding and synthesis
3. **Multi-source correlation** — connects information across 50+ documents
4. **Citation-backed** — every answer includes source references
5. **No infrastructure** — no vector DBs, embeddings, or chunking strategies needed

---

## Architecture

```
~/.claude/skills/notebooklm/
├── SKILL.md              # Instructions for Claude
├── scripts/              # Python automation scripts
│   ├── ask_question.py   # Query NotebookLM
│   ├── notebook_manager.py # Library management
│   └── auth_manager.py   # Google authentication
├── .venv/                # Isolated Python environment (auto-created)
└── data/                 # Local notebook library
```

When NotebookLM is mentioned or a notebook URL sent:
1. Loads the skill instructions
2. Runs the appropriate Python script
3. Opens a browser, asks your question
4. Returns the answer directly to Claude
5. Uses that knowledge to help with your task

### Key Differences from MCP Server

| Feature | This Skill | MCP Server |
|---------|------------|------------|
| **Protocol** | Claude Skills | Model Context Protocol |
| **Installation** | Clone to `~/.claude/skills` | `claude mcp add ...` |
| **Sessions** | Fresh browser each question | Persistent chat sessions |
| **Compatibility** | Claude Code only (local) | Claude Code, Codex, Cursor, etc. |
| **Language** | Python | TypeScript |
| **Distribution** | Git clone | npm package |

---

## Installation

### The simplest installation ever:

```bash
# 1. Create skills directory (if it doesn't exist)
mkdir -p ~/.claude/skills

# 2. Clone this repository
cd ~/.claude/skills
git clone https://github.com/PleasePrompto/notebooklm-skill notebooklm

# 3. That's it! Open Claude Code and say:
"What are my skills?"
```

When first used, it automatically:
- Creates an isolated Python environment (`.venv`)
- Installs all dependencies including **Google Chrome**
- Sets up browser automation with Chrome (not Chromium) for maximum reliability
- Everything stays contained in the skill folder

**Note:** The setup uses real Chrome instead of Chromium for cross-platform reliability, consistent browser fingerprinting, and better anti-detection with Google services.

---

## Quick Start

### 1. Check your skills

Say in Claude Code:
```
"What skills do I have?"
```

Claude will list your available skills including NotebookLM.

### 2. Authenticate with Google (one-time)

```
"Set up NotebookLM authentication"
```
*A Chrome window opens → log in with your Google account*

### 3. Create your knowledge base

Go to [notebooklm.google.com](https://notebooklm.google.com) → Create notebook → Upload your docs:
- 📄 PDFs, Google Docs, markdown files
- 🔗 Websites, GitHub repos
- 🎥 YouTube videos
- 📚 Multiple sources per notebook

Share: **⚙️ Share → Anyone with link → Copy**

### 4. Add to your library

**Option A: Smart Add (Claude figures it out)**
```
"Query this notebook about its content and add it to my library: [your-link]"
```
Claude automatically queries the notebook to discover its content, then adds it with appropriate metadata.

**Option B: Manual add**
```
"Add this NotebookLM to my library: [your-link]"
```
Claude asks for a name and topics, then saves it for future use.

### 5. Start researching

```
"What does my React docs say about hooks?"
```

Claude automatically selects the right notebook and gets the answer directly from NotebookLM.

---

## Core Features

### **Source-Grounded Responses**
NotebookLM significantly reduces hallucinations by answering exclusively from uploaded documents. If information isn't available, it indicates uncertainty rather than inventing content.

### **Direct Integration**
No copy-paste between browser and editor. Claude asks and receives answers programmatically.

### **Smart Library Management**
Save NotebookLM links with tags and descriptions. Claude auto-selects the right notebook for your task.

### **Automatic Authentication**
One-time Google login, then authentication persists across sessions.

### **Self-Contained**
Everything runs in the skill folder with an isolated Python environment. No global installations.

### **Human-Like Automation**
Uses realistic typing speeds and interaction patterns to avoid detection.

---

## Common Commands

| What you say | What happens |
|--------------|--------------|
| *"Set up NotebookLM authentication"* | Opens Chrome for Google login |
| *"Add [link] to my NotebookLM library"* | Saves notebook with metadata |
| *"Show my NotebookLM notebooks"* | Lists all saved notebooks |
| *"Ask my API docs about [topic]"* | Queries the relevant notebook |
| *"Use the React notebook"* | Sets active notebook |
| *"Clear NotebookLM data"* | Fresh start (keeps library) |

---

## Technical Details

### Core Technology
- **Patchright**: Browser automation library (Playwright-based)
- **Python**: Implementation language for this skill
- **Stealth techniques**: Human-like typing and interaction patterns

Note: The MCP server uses the same Patchright library but via TypeScript/npm ecosystem.

### Dependencies
- **patchright==1.55.2**: Browser automation
- **python-dotenv==1.0.0**: Environment configuration
- Automatically installed in `.venv` on first use

### Data Storage

All data is stored locally within the skill directory:

```
~/.claude/skills/notebooklm/data/
├── library.json       - Your notebook library with metadata
├── auth_info.json     - Authentication status info
└── browser_state/     - Browser cookies and session data
```

**Important Security Note:**
- The `data/` directory contains sensitive authentication data and personal notebooks
- It's automatically excluded from git via `.gitignore`
- NEVER manually commit or share the contents of the `data/` directory

### Session Model

Unlike the MCP server, this skill uses a **stateless model**:
- Each question opens a fresh browser
- Asks the question, gets the answer
- Adds a follow-up prompt to encourage Claude to ask more questions
- Closes the browser immediately

This means:
- No persistent chat context
- Each question is independent
- But your notebook library persists
- **Follow-up mechanism**: Each answer includes "Is that ALL you need to know?" to prompt Claude to ask comprehensive follow-ups

For multi-step research, Claude automatically asks follow-up questions when needed.

---

## Real-World Examples

### Example 1: Workshop Manual Query

**User asks**: "Check my Suzuki GSR 600 workshop manual for brake fluid type, engine oil specs, and rear axle torque."

**Claude automatically**:
- Authenticates with NotebookLM
- Asks comprehensive questions about each specification
- Follows up when prompted "Is that ALL you need to know?"
- Provides accurate specifications: DOT 4 brake fluid, SAE 10W-40 oil, 100 N·m rear axle torque

### Example 2: Building Without Hallucinations

**You**: "I need to build an n8n workflow for Gmail spam filtering. Use my n8n notebook."

**Claude's internal process**:
```
→ Loads NotebookLM skill
→ Activates n8n notebook
→ Asks comprehensive questions with follow-ups
→ Synthesizes complete answer from multiple queries
```

**Result**: Working workflow on first try, no debugging hallucinated APIs.

---

## Limitations

### Skill-Specific
- **Local Claude Code only** — Does not work in web UI (sandbox restrictions)
- **No session persistence** — Each question is independent
- **No follow-up context** — Can't reference "the previous answer"

### NotebookLM
- **Rate limits** — Free tier has daily query limits
- **Manual upload** — You must upload docs to NotebookLM first
- **Share requirement** — Notebooks must be shared publicly

---

## Installation & Troubleshooting

### Skill not found
```bash
# Make sure it's in the right location
ls ~/.claude/skills/notebooklm/
# Should show: SKILL.md, scripts/, etc.
```

### Authentication issues
Say: `"Reset NotebookLM authentication"`

### Browser crashes
Say: `"Clear NotebookLM browser data"`

### Dependencies issues
```bash
# Manual reinstall if needed
cd ~/.claude/skills/notebooklm
rm -rf .venv
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

---

## Security & Disclaimer

### Browser automation
While humanization features (realistic typing speeds, natural delays, mouse movements) are included to make automation behave naturally, there's no guarantee Google won't detect or flag automated usage. It's recommended to use a dedicated Google account for automation rather than your primary account.

### CLI tools and AI agents
CLI tools like Claude Code, Codex, and similar AI-powered assistants are powerful but can make mistakes. Always:
- Review changes before committing or deploying
- Test in safe environments first
- Keep backups of important work
- Remember: AI agents are assistants, not infallible oracles

### Liability
This tool is shared in the hope it helps others, but the author can't take responsibility for any issues, data loss, or account problems that might occur. Use at your own discretion and judgment.

---

## Credits

This skill is inspired by the **NotebookLM MCP Server** and provides an alternative implementation as a Claude Code Skill:
- Both use Patchright for browser automation (TypeScript for MCP, Python for Skill)
- Skill version runs directly in Claude Code without MCP protocol
- Stateless design optimized for skill architecture

If you need:
- **Persistent sessions** → Use the [MCP Server](https://github.com/PleasePrompto/notebooklm-mcp)
- **Multiple tool support** (Codex, Cursor) → Use the [MCP Server](https://github.com/PleasePrompto/notebooklm-mcp)
- **Quick Claude Code integration** → Use this skill

---

## Relationships

- RELATES TO: [[model-claude-code|Model — Claude Code]] (Skill runs inside local Claude Code)
- RELATES TO: [[model-google-notebooklm|Model — Google NotebookLM]] (Skill is an interface to NotebookLM)
- RELATES TO: [[pattern-persistent-memory|Pattern — Persistent Memory]] (NotebookLM provides persistent knowledge base)
- RELATES TO: [[pattern-agent-context-lifecycle|Pattern — Agent Context Lifecycle]] (Skill automates the research stage)
- FEEDS INTO: [[tools-integration-claude-code|Tools Integration — Claude Code]] (NotebookLM Skill is a prominent Claude Code integration)

---

## Backlinks

[[model-claude-code|Model — Claude Code]]
[[Model — Google NotebookLM]]
[[Pattern — Persistent Memory]]
[[Pattern — Agent Context Lifecycle]]
[[Tools Integration — Claude Code]]
