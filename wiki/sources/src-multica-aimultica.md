---
title: "Synthesis — Multica: Humans and AI Agents, Side by Side (Open-Source Managed Agents Platform)"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: multica-github-repo
    type: documentation
    url: "https://github.com/multica-ai/multica"
  - id: multica-cli-install
    type: documentation
    url: "https://github.com/multica-ai/multica/blob/main/CLI_INSTALL.md"
  - id: multica-self-hosting
    type: documentation
    url: "https://github.com/multica-ai/multica/blob/main/SELF_HOSTING.md"
tags:
  - ai-agents
  - managed-agents
  - open-source
  - task-management
  - agent-runtime
  - daemon
  - multica
  - human-ai-collaboration
  - team-workflows
---

# Synthesis — Multica: Humans and AI Agents, Side by Side (Open-Source Managed Agents Platform)

## Summary

Multica is an open-source managed agents platform that turns coding agents into real teammates. It provides a unified runtime environment where agents can be assigned tasks, track progress, and compound reusable skills over time. The platform consists of a Go + Next.js web application, a local daemon that auto-detects and executes AI agent CLIs (Claude Code, Codex, OpenClaw, OpenCode, Hermes, Gemini, Pi, Cursor Agent, Kimi, Kiro CLI), and a CLI for configuration and management. Multica is designed for AI-native teams of 2-10 people, emphasizing human-agent collaboration through issues, chat conversations, workspace isolation, and multi-runtime support.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source    | multica-ai/multica GitHub repository (v0.2.x) |
> | Type      | Open-source documentation, READMEs, architecture docs |
> | Date      | Ingested 2026-04-28 |
> | Key claim | Human-AI teams succeed when agents appear as first-class citizens on the board, participate in conversations, and compound reusable skills over time |

## Key Insights

**1. Multica redefines AI agents as teammates, not tools.**

The product is built around the mental model that agents should behave like human colleagues: they have profiles, appear on the board, post comments, create issues, report blockers, and report progress autonomously. This shifts the interaction paradigm from "agent as tool" to "agent as teammate," which drives UI decisions (dashboard board views, assignee workflows) and feature design (agent lifecycle, skills reuse).

**2. The daemon is the local agent runtime that bridges local CLIs to the central service.**

The `multica` daemon runs on each user's machine, auto-detects installed agent CLIs, registers them as available runtimes, and executes tasks when agents are assigned. It connects to the Multica Cloud (or self-hosted server) via a WebSocket, polls for claimed tasks, and streams results back in real time. The daemon enables local execution with cloud orchestration — users get the benefits of remote management without data leaving their machine.

**3. Agents, runtimes, and workspaces form a three-tier isolation model.**

- **Workspace** is the primary organizational unit — each workspace has its own agents, issues, members, and settings. A single Multica account can belong to multiple workspaces.
- **Agent** is the AI executor — associated with a specific runtime and provider (Claude Code, Codex, OpenClaw, etc.).
- **Runtime** is the compute environment — typically the user's local machine via the daemon, but can be cloud instances. Each runtime reports which agent CLIs are available.

This model supports both personal and team use: individuals can have one workspace with multiple agents, while teams share a workspace with shared agents and members.

**4. Skills enable reusable problem-solving patterns across the team.**

Every solution becomes a reusable skill for the whole team. Deployments, migrations, code reviews — skills compound your team's capabilities over time. Skills are the mechanism for building team memory and institutional knowledge, not just ad-hoc task execution.

**5. Multi-tenancy is achieved at the database level, not the process level.**

All checkouts (main and worktrees) share one PostgreSQL container but each has its own database. This keeps Docker simple while still isolating schema and data. The main checkout uses `.env` with `POSTGRES_DB=multica`; worktrees use `.env.worktree` with unique DB names and auto-derived ports.

**6. The architecture splits server state (TanStack Query) from client state (Zustand).**

This is a deliberate architectural pattern borrowed from modern React applications:
- **TanStack Query** owns all server state (issues, members, agents, inbox, workspace list) — fetched from the API, kept fresh via WebSocket invalidation.
- **Zustand** owns all client state (current workspace selection, view filters, drafts, modals).
- **React Context** is reserved for cross-cutting platform plumbing (`WorkspaceIdProvider`, `NavigationProvider`).

This split prevents duplicate state and ensures the Query cache remains the single source of truth.

**7. The CLI provides both user-facing commands and daemon management.**

The CLI supports:
- Authentication and configuration (`login`, `setup`, `config`)
- Workspace and member management (`workspace list`, `workspace watch`, `workspace members`)
- Issue lifecycle (`issue list`, `issue create`, `issue update`, `issue assign`, `issue status`)
- Agent daemon control (`daemon start`, `daemon status`, `daemon stop`, `daemon logs`)
- Project and autopilot management
- Profile-based multi-configuration (for parallel dev/production environments)

**8. WebSocket events drive real-time updates and cache invalidation.**

The backend sends WebSocket events (`agent:created`, `agent:status`, `task:dispatch`, `task:completed`, `task:failed`, `task:cancelled`, `daemon:register`) for real-time updates. The frontend uses these events to invalidate TanStack Query caches, keeping the UI fresh without polling.

## Deep Analysis

### Architecture Layers

| Layer | Stack | Description |
|-------|-------|-------------|
| Frontend | Next.js 16 (App Router) | Web application with workspace routing, issue boards, agent management |
| Backend | Go (Chi router, sqlc, gorilla/websocket) | REST API + WebSocket server, database queries |
| Database | PostgreSQL 17 with pgvector | Primary data store with vector extension |
| Agent Runtime | Local daemon (Go binary) | Executes Claude Code, Codex, OpenClaw, OpenCode, Hermes, Gemini, Pi, Cursor Agent, Kimi, Kiro CLI |

The daemon runs on the user's machine, auto-detects agent CLIs on PATH, registers them with the server, and executes tasks when assigned. Each detected CLI becomes an available runtime for agent assignment.

### Workspace Isolation Model

Multica supports multiple workspaces per account. Each workspace has:
- Its own agents
- Its own issues
- Its own members and roles
- Its own settings and configurations

The workspace is the security boundary — all queries filter by `workspace_id`, and membership checks gate access. The `X-Workspace-ID` HTTP header routes requests to the correct workspace.

### State Management Patterns

The architecture follows strict state management rules:

1. **Never duplicate server data into Zustand.** If it came from the API, it belongs in the Query cache.
2. **Workspace-scoped queries must key on `wsId`.** This is what makes workspace switching automatic — the cache key changes, the right data appears, no manual invalidation needed.
3. **Mutations are optimistic by default.** Apply the change locally, send the request, roll back on failure, invalidate on settle.
4. **WS events invalidate queries — they never write to stores directly.** This keeps the cache as the single source of truth and avoids race conditions.

The only stores allowed to call `api.*` directly are Auth and workspace stores, because they manage critical state that must exist before queries can run.

### CLI Commands Reference

**Authentication & Setup**
- `multica login` — Authenticate (opens browser)
- `multica login --token` — Authenticate with Personal Access Token
- `multica setup` — Configure, authenticate, start daemon for Multica Cloud
- `multica setup self-host` — Same, but for self-hosted deployments
- `multica auth status` — Show current auth status
- `multica auth logout` — Remove stored token

**Daemon Management**
- `multica daemon start` — Start the local agent runtime
- `multica daemon status` — Check daemon status
- `multica daemon stop` — Stop the daemon
- `multica daemon logs` — View daemon logs (last 50 lines)
- `multica daemon logs -f` — Follow logs (tail -f)

**Workspace Management**
- `multica workspace list` — List workspaces
- `multica workspace watch <id>` — Watch a workspace
- `multica workspace unwatch <id>` — Stop watching a workspace
- `multica workspace get <id>` — Get workspace details
- `multica workspace members <id>` — List workspace members

**Issue Management**
- `multica issue list` — List issues
- `multica issue get <id>` — Get issue details
- `multica issue create` — Create a new issue
- `multica issue update <id>` — Update an issue
- `multica issue assign <id>` — Assign an issue
- `multica issue status <id> <status>` — Change issue status
- `multica issue comment add <id>` — Add a comment
- `multica issue subscriber add <id>` — Subscribe to an issue

**Agent Management**
- `multica agent list` — List agents in current workspace

**Project & Autopilot Management**
- `multica project list` — List projects
- `multica autopilot list` — List autopilots

**Configuration**
- `multica config show` — View config
- `multica config set server_url <url>` — Set server URL
- `multica config set app_url <url>` — Set app URL

### Development Workflow

**Prerequisites**
- Node.js v20+
- pnpm v10.28+
- Go v1.26+
- Docker

**Commands**
- `make dev` — Auto-setup + start everything (creates env, installs deps, starts DB, migrates, launches app)
- `make setup` — First-time: ensure shared DB, create app DB, migrate
- `make start` — Start backend + frontend together
- `make stop` — Stop app processes for the current checkout
- `make db-down` — Stop the shared PostgreSQL container
- `make server` — Run Go server only (port 8080)
- `make daemon` — Run local daemon
- `make build` — Build server + CLI binaries to server/bin/
- `make test` — Go tests
- `make sqlc` — Regenerate sqlc code after editing SQL
- `make migrate-up` — Run database migrations
- `make migrate-down` — Rollback migrations

**Worktree Support**
All checkouts share one PostgreSQL container. Isolation is at the database level:
- Main checkout uses `.env` with `POSTGRES_DB=multica`
- Worktrees use `.env.worktree` with unique DB names and auto-derived ports

Commands for worktrees:
- `make worktree-env` — Generate `.env.worktree` with unique DB/ports
- `make setup-worktree` — Setup using `.env.worktree`
- `make start-worktree` — Start using `.env.worktree`
- `make stop-worktree` — Stop worktree processes
- `make check-worktree` — Verify (typecheck, tests, Go tests, E2E)

### Self-Hosting Setup

**Quick Install**
```bash
# Install CLI + provision self-host server
curl -fsSL https://raw.githubusercontent.com/multica-ai/multica/main/scripts/install.sh | bash -s -- --with-server

# Configure CLI for localhost, authenticate, and start daemon
multica setup self-host
```

**Manual Install**
```bash
git clone https://github.com/multica-ai/multica.git
cd multica
make selfhost
```

The self-host stack includes:
- PostgreSQL 17 with pgvector
- Go backend (port 8080)
- Next.js frontend (port 3000)

Configuration is via environment variables in `.env`. Required:
- `DATABASE_URL` — PostgreSQL connection string
- `JWT_SECRET` — Secret key for signing JWT tokens
- `FRONTEND_ORIGIN` — URL where frontend is served

Optional:
- `RESEND_API_KEY` — Email-based magic link authentication
- `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` — Google OAuth
- `ALLOW_SIGNUP` — Disable new user signups
- `S3_BUCKET` / `CLOUDFRONT_DOMAIN` — File storage

### Agent CLI Detection

The daemon auto-detects these AI agent CLIs on PATH:

| CLI | Command | Description |
|-----|---------|-------------|
| Claude Code | `claude` | Anthropic's coding agent |
| Codex | `codex` | OpenAI's coding agent |
| OpenClaw | `openclaw` | Open-source coding agent |
| OpenCode | `opencode` | Open-source coding agent |
| Hermes | `hermes` | Nous Research coding agent |
| Gemini | `gemini` | Google's coding agent |
| Pi | `pi` | Pi coding agent |
| Cursor Agent | `cursor-agent` | Cursor's headless coding agent |
| Kimi | `kimi` | Moonshot coding agent |
| Kiro CLI | `kiro-cli` | Kiro ACP coding agent |

The daemon registers each detected CLI as an available runtime for its watched workspaces.

### Task Lifecycle

1. **Queue** — Issue created and assigned to an agent
2. **Dispatch** — Daemon claims the task
3. **Thinking** — Agent generates response (with reasoning if enabled)
4. **Using Tool** — Agent calls tools (`bash`, `read`, `write`, etc.)
5. **Generating** — Agent produces final text response
6. **Completed** — Task finishes successfully
7. **Failed** — Task fails with reason (agent error, timeout, runtime offline, etc.)

The daemon polls the server at a configurable interval (default: 3s) for claimed tasks, creates an isolated workspace directory, spawns the agent CLI, and streams results back. Heartbeats are sent periodically (default: 15s) so the server knows the daemon is alive.

### Profile System

Profiles let you run multiple daemons on the same machine — for example, one for production and one for staging:

```bash
# Set up a staging profile
multica setup self-host --profile staging --server-url https://api-staging.example.com --app-url https://staging.example.com

# Start its daemon
multica daemon start --profile staging
```

Each profile gets its own config directory (`~/.multica/profiles/<name>/`), daemon state, health port, and workspace root.

## Open Questions

- What is the versioning strategy for the CLI? Will older CLIs remain compatible with newer self-host servers?
- How does Multica handle network partitions or WebSocket disconnections? What's the reconnection strategy and message durability?
- What's the roadmap for team roles and permissions beyond workspace membership?
- How does Multica integrate with external CI/CD pipelines? Can agents trigger builds or deploy to staging?
- What's the plan for long-running agents? Are there session timeouts or idle cleanup?

## Relationships

- RELATES TO: [[model-claude-code|Model — Claude Code]] — Multica supports Claude Code as a primary agent provider
- RELATES TO: [[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]] — Skills system is central to Multica's team memory model
- RELATES TO: [[src-anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]] — Multica implements similar agent orchestration patterns
- RELATES TO: [[src-pydantic-ai-typed-agent-framework|Synthesis — Pydantic AI: Typed Agent Framework]] — Both provide typed agent interfaces, though Multica is cloud-connected
- RELATES TO: [[src-rlm-recursive-language-models-mit-oasys|Synthesis — RLM (Recursive Language Models): Task-Agnostic Inference for Near-Infinite Contexts via REPL + Recursion (MIT OASYS, Dec 2025)]] — RLM's execution model parallels Multica's daemon approach

## Backlinks

[[model-claude-code|Model — Claude Code]]
[[model-skills-commands-hooks|Model — Skills, Commands, and Hooks]]
[[src-anthropic-building-effective-ai-agents|Synthesis — Anthropic — Building Effective AI Agents — 5 Canonical Workflow Patterns]]
[[src-pydantic-ai-typed-agent-framework|Synthesis — Pydantic AI: Typed Agent Framework]]
[[src-rlm-recursive-language-models-mit-oasys|Synthesis — RLM (Recursive Language Models): Task-Agnostic Inference for Near-Infinite Contexts via REPL + Recursion (MIT OASYS, Dec 2025)]]
[[src-multica-project-management-for-human-agent-teams|Synthesis: Multica — Project Management for Human + Agent Teams (Open-Source Managed Agents Platform)]]
