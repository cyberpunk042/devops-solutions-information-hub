---
title: "AGENTS.md — AICP Universal Cross-Tool Agent Context"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-06
updated: 2026-12-06
sources:
  - id: devops-expert-local-ai-agents
    type: documentation
    url: /home/jfortin/devops-expert-local-ai/AGENTS.md
    file: raw/articles/devops-expert-local-ai-agents.md
    author: operator
    published: 2026-04-24
    ingested: 2026-04-24
tags:
  - devops-expert-local-ai
  - aicp
  - agent-context
  - methodology
  - second-brain
  - three-layer-architecture
---

# AGENTS.md — AICP Universal Cross-Tool Agent Context

## Summary

This file serves as the **universal layer** of AICP's three-layer agent context architecture (validated by ETH Zurich Feb 2026 research). Any AI agent — Claude Code, Codex CLI, Copilot, Cursor, Gemini, MCP clients — reads this first. Tool-specific overrides live in CLAUDE.md (Claude Code), CODEX.md, and similar `*.md` files. The AICP backend platform reached **Tier 4/4 STRUCTURAL** compliance as of 2026-04-17 with 61 modules, 94 test files, and 1,758 tests.

## Key Insights

### 1. Three-Layer Agent Context Architecture

AICP follows a standardized three-layer context model:
- **Layer 1 (universal):** AGENTS.md — reads first, contains cross-tool rules and stage gates
- **Layer 2 (tool-specific):** CLAUDE.md, CODEX.md, etc. — tool overrides and identity profile
- **Layer 3 (runtime):** Skills, hooks, and memory — loaded dynamically per session

The second brain (research wiki) holds methodology, standards, and validated lessons; this project's context files adopt what fits and evolve their own brain.

### 2. Sacrosanct Operator Directives

Two directives shape all agent behavior:
- "Make localAI functional and reliable, offloading work from Claude until independent operation is possible."
- "User is in control. Backends are tools, not masters."

### 3. Hard Rules (10 MANDATORY for every AI tool)

1. **Answer first, act second** — Question → direct answer before acting
2. **Ask before deciding** — Request user approval when no preference specified
3. **IaC only** — All changes reproducible via `make setup` or code changes
4. **No autonomous escalation** — Present options; wait for approval
5. **Do not repeat failed approaches** — Find a different path
6. **One step at a time** — Plan → "go" → execute
7. **User is in control** — User decides what gets built, when, and how
8. **No silent assumptions** — Unclear → ask
9. **Preserve working state** — No destructive commands without explicit instruction
10. **Stay in scope** — No refactoring beyond the current task

### 4. Stage Gates (9 Stage Pipeline)

| Stage | Readiness | ALLOWED | FORBIDDEN |
|-------|-----------|---------|-----------|
| **document** | 0–25 | wiki/**/*.md, docs/**/*.md | aicp/, tests/, config/profiles/ |
| **design** | 25–50 | wiki/decisions/**/*.md, wiki/domains/**/*.md, ADRs | aicp/, tests/, config/profiles/ |
| **scaffold** | 50–80 | Type aliases, Protocols, YAML configs, pytest stubs | Business logic, real assertions |
| **implement** | 80–95 | aicp/**/*.py business logic | Test modifications |
| **test** | 95–100 | tests/test_*.py, integration tests | Source modifications |

**Never skip stages.** "Continue" = advance within current stage.

### 5. Methodology Models (9 Chains via Gateway)

| Model | Chain | When |
|-------|-------|------|
| feature-development | document → design → scaffold → implement → test | New capability |
| bug-fix | document → implement → test | Fix something broken |
| hotfix | implement → test | Urgent fix, design known |
| research | document → design | Investigate, no implementation |
| refactor | document → scaffold → implement → test | Restructure existing code |
| integration | scaffold → implement → test | Wire up pre-designed pieces |
| documentation | document | Knowledge artifacts only |
| knowledge-evolution | document → implement | Promote existing content/code |
| project-lifecycle | scaffold → foundation → infrastructure → features | SFIF for whole projects |

### 6. Quality Gates (Per Stage)

- **document/design**: `ruff check --select F,E aicp/ tests/` (syntax + undefined names)
- **scaffold**: ruff check + ruff format --check
- **implement**: ruff check + format + `pytest tests/ -x --tb=short` (fail fast)
- **test**: ruff check + format + full `pytest tests/` + test count drift check

Three-layer defense: structural prevention (≈98% compliance), teaching (≈60%), review (100% when engaged).

### 7. Operational Commands

```bash
pytest tests/                          # full suite (1,758 tests)
ruff check aicp/ tests/                # lint
make profile-use PROFILE=fast          # writes .env + restarts containers
make kb-sync                           # sync docs/kb/ to LocalAI
aicp --health-report                   # trend report
python3 -m tools.gateway status        # identity + SDLC profile
python3 -m tools.gateway compliance    # adoption tier
```

### 8. Where to Find Things

| Need | Path |
|------|------|
| Tool-specific behavior (Claude Code) | CLAUDE.md |
| Mission + roadmap | CLAUDE.md `## The Mission` |
| Architecture | CLAUDE.md `## Architecture` |
| Backend/router internals | aicp/core/ |
| Operational profiles (9) | config/profiles/ |
| Model configs (14) | config/models/ |
| Skills (78, conditional) | .claude/skills/ |
| Knowledge wiki | wiki/ |
| Second brain (canonical methodology) | `python3 -m tools.gateway` |

## Relationships

- [[AICP]] — the backend AI platform that implements this context
- [[devops-expert-local-ai-claude]] — tool-specific CLAUDE.md override
- [[Second Brain]] — shared knowledge system holding methodology and validated lessons
- [[Three-Layer Agent Context Architecture]] — foundational pattern for this design

---

*Source synthesized from `raw/articles/devops-expert-local-ai-agents.md` (201 lines). Ingested 2026-04-24.*
