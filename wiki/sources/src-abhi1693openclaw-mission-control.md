---
title: "OpenClaw Mission Control — Centralized Operations Platform"
aliases:
  - "OpenClaw Mission Control — Centralized Operations Platform"
  - "abhi1693/openclaw-mission-control"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: abhi1693openclaw-mission-control
    type: documentation
    file: raw/articles/abhi1693openclaw-mission-control.md
    ingested: 2026-05-15
    url: "https://github.com/abhi1693/openclaw-mission-control"
tags:
  - openclaw
  - mission-control
  - orchestration
  - governance
  - gateway
  - agent-management
  - api-platform
  - docker-compose
---

# OpenClaw Mission Control — Centralized Operations Platform

## Summary

OpenClaw Mission Control is the centralized operations and governance platform for running OpenClaw across teams and organizations. It provides unified visibility, approval controls, and gateway-aware orchestration through a single interface for work orchestration, agent and gateway management, approval-driven governance, and API-backed automation.

---

## Platform Overview

Mission Control serves as the day-to-day operations surface for OpenClaw, consolidating planning, execution, review, and audit activities into one system.

### Core operational areas

- **Work orchestration**: manage organizations, board groups, boards, tasks, and tags
- **Agent operations**: create, inspect, and manage agent lifecycle from a unified control surface
- **Governance and approvals**: route sensitive actions through explicit approval flows
- **Gateway management**: connect and operate gateway integrations for distributed environments
- **Activity visibility**: review a timeline of system actions for debugging and accountability
- **API-first model**: support both web workflows and automation clients from the same platform

### What makes Mission Control different

- **Operations-first design**: built for running agent work reliably, not just creating tasks
- **Governance built in**: approvals, auth modes, and clear control boundaries are first-class
- **Gateway-aware orchestration**: built to operate both local and connected runtime environments
- **Unified UI and API model**: operators and automation act on the same objects and lifecycle
- **Team-scale structure**: organizations, board groups, boards, tasks, tags, and users in one system of record

---

## Use Cases

| Use case | Description |
|----------|-------------|
| Multi-team agent operations | Run multiple boards and board groups across organizations from a single control plane |
| Human-in-the-loop execution | Require approvals before sensitive actions and keep decision trails attached to work |
| Distributed runtime control | Connect gateways and operate remote execution environments without changing operator workflow |
| Audit and incident review | Use activity history to reconstruct what happened, when, and who initiated it |
| API-backed process integration | Connect internal workflows and automation clients to the same operational model used in the UI |

---

## Who It Is For

- Platform teams running OpenClaw in self-hosted or internal environments
- Operations and engineering teams that need clear approval and auditability controls
- Organizations that want API-accessible operations without losing a usable web UI

---

## Get Started

### Option A: One-command production-style bootstrap

```bash
curl -fsSL https://raw.githubusercontent.com/abhi1693/openclaw-mission-control/master/install.sh | bash
```

If you already cloned the repo:

```bash
./install.sh
```

The installer is interactive and will:
- Ask for deployment mode (`docker` or `local`)
- Install missing system dependencies when possible
- Generate and configure environment files
- Bootstrap and start the selected deployment mode

### Option B: Manual setup

#### Prerequisites

- **Supported platforms**: Linux and macOS. On macOS, Docker mode requires Docker Desktop; local mode requires Homebrew and Node.js 22+.
- Docker Engine
- Docker Compose v2 (`docker compose`)

#### 1. Configure environment

```bash
cp .env.example .env
```

Before startup:
- Set `LOCAL_AUTH_TOKEN` to a non-placeholder value (minimum 50 characters) when `AUTH_MODE=local`
- Ensure `BASE_URL` matches the public backend origin if not using `http://localhost:8000`
- `NEXT_PUBLIC_API_URL=auto` (default) resolves to `http(s)://<current-host>:8000`

#### 2. Start Mission Control

```bash
docker compose -f compose.yml --env-file .env up -d --build
```

For iterating on the UI with automatic rebuilds:

```bash
docker compose -f compose.yml --env-file .env up --build --watch
```

Notes:
- Compose Watch requires Docker Compose **2.22.0+**
- After pulling new changes: `docker compose -f compose.yml --env-file .env up -d --build --force-recreate`
- For a fully clean rebuild: `docker compose -f compose.yml --env-file .env build --no-cache --pull`

#### 3. Open the application

- Mission Control UI: http://localhost:3000
- Backend health: http://localhost:8000/healthz

#### 4. Stop the stack

```bash
docker compose -f compose.yml --env-file .env down
```

---

## Authentication

Mission Control supports two authentication modes:

| Mode | Description |
|------|-------------|
| `local` | Shared bearer token mode (default for self-hosted use) |
| `clerk` | Clerk JWT mode |

Environment templates:
- Root: `.env.example`
- Backend: `backend/.env.example`
- Frontend: `frontend/.env.example`

---

## API Reference

### Health endpoints

| Endpoint | Purpose |
|----------|---------|
| `GET /healthz` | Liveness |
| `GET /readyz` | Readiness |

### OpenAPI / Swagger

- OpenAPI schema: `GET /openapi.json`
- Swagger UI: `GET /docs`

### Authentication

All protected endpoints expect a bearer token:

```http
Authorization: Bearer <token>
```

For autonomous agents:

```http
X-Agent-Token: <agent-token>
```

Agent authentication is rate-limited to **20 requests per 60 seconds per IP**.

### Security headers (all responses)

| Header | Default |
|--------|---------|
| `X-Content-Type-Options` | `nosniff` |
| `X-Frame-Options` | `DENY` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | disabled |

---

## Project Status

Mission Control is under active development.

- Features and APIs may change between releases
- Validate and harden your configuration before production use

---

## Contributing

Issues and pull requests are welcome.

- [Contributing guide](./CONTRIBUTING.md)
- [Open issues](https://github.com/abhi1693/openclaw-mission-control/issues)

### Local checks (CI parity)

```bash
make check
```

---

## Project Structure

- `backend/`: FastAPI service (routes in `backend/app/api/`, models in `backend/app/models/`, schemas in `backend/app/schemas/`, services in `backend/app/services/`)
- `backend/migrations/`: Alembic migrations
- `backend/tests/`: pytest suite
- `backend/templates/`: Jinja2 templates for gateway agent provisioning
- `frontend/`: Next.js app
- `frontend/src/app/`: Routes
- `frontend/src/components/`: Shared components
- `frontend/src/lib/`: Utilities
- `frontend/src/api/generated/`: Generated API client
- `docs/`: Contributor and operations docs

---

## Key Configuration

### Security

- Never commit secrets
- Set strong `LOCAL_AUTH_TOKEN` (≥ 50 chars) for `AUTH_MODE=local`
- Use TLS certificates for production deployments

### Gateway integration

- URL: `ws://127.0.0.1:18789` (or your host/IP with explicit port)
- Token: provide if gateway requires token auth
- Device pairing: enabled by default
- Workspace root: align with `agents.defaults.workspace` when possible

### Rate limiting

Per-IP rate limits on sensitive endpoints:

| Endpoint | Limit | Window |
|----------|-------|--------|
| Agent authentication | 20 requests | 60 seconds |
| Webhook ingest | 60 requests | 60 seconds |

---

## Backlinks

- **SOURCE_OF**: OpenClaw gateway configuration and operation
- **EVIDENCE_FOR**: OpenClaw governance patterns and approval workflows
- **EVIDENCE_FOR**: Gateway agent lifecycle management

---

## Relationships

- **CONTAINS**: `backend/templates/` — Jinja2 templates for gateway agent provisioning
- **CONTAINS**: `backend/app/api/v1/` — REST API routes
- **CONTAINS**: `frontend/src/app/` — Next.js routes
- **DEPENDS_ON**: Docker Compose for deployment
- **DEPENDS_ON**: PostgreSQL for data persistence
- **DEPENDS_ON**: Redis for queue worker and rate limiting

---

## Key Insights

1. **Unified operations surface**: Mission Control consolidates planning, execution, review, and audit into one system, eliminating the need to split work across multiple tools.

2. **Gateway-aware architecture**: Built from the ground up to operate both local and connected runtime environments, making it suitable for distributed OpenClaw deployments.

3. **API-first design**: Both web UI and automation clients act on the same objects and lifecycle, enabling consistent operations regardless of access method.

4. **Governance built in**: Approvals, auth modes, and control boundaries are first-class features, not afterthoughts.

5. **Template-driven agent provisioning**: Agent workspace files (`AGENTS.md`, `TOOLS.md`, `HEARTBEAT.md`, etc.) are rendered from Jinja2 templates, ensuring consistency and reducing manual configuration errors.

---

## Quick Reference

### Common Commands

| Action | Command |
|--------|---------|
| Start stack | `docker compose -f compose.yml --env-file .env up -d --build` |
| Watch for UI changes | `docker compose -f compose.yml --env-file .env up --build --watch` |
| Health check | `curl -f http://localhost:8000/healthz` |
| Full clean rebuild | `docker compose -f compose.yml --env-file .env build --no-cache --pull && docker compose -f compose.yml --env-file .env up -d --force-recreate` |
| CI parity check | `make check` |
| Backend test | `make backend-test` |
| Backend coverage | `make backend-coverage` |

### Environment Variables

| Variable | Purpose |
|----------|---------|
| `AUTH_MODE` | `local` or `clerk` |
| `LOCAL_AUTH_TOKEN` | Shared bearer token (≥ 50 chars) |
| `BASE_URL` | Public backend origin |
| `NEXT_PUBLIC_API_URL` | Public frontend API URL (`auto` resolves to backend host) |
| `RATE_LIMIT_BACKEND` | `memory` or `redis` |
| `WEBHOOK_MAX_PAYLOAD_BYTES` | Max webhook payload size (default 1 MiB) |

---

## Notes

- The project follows Conventional Commits (`feat:`, `fix:`, `docs:`, `test(core):`, etc.)
- PRs must follow branch hygiene (branch from latest `origin/master`)
- The backend uses Black + isort + flake8 + mypy; frontend uses ESLint + Prettier
- Migration policy: one Alembic migration per PR (enforced by CI)
- Container images run as non-root user (`appuser:appgroup`) for security hardening

---

## Backlinks

- [[openclaw-gateway-config]] (OpenClaw gateway configuration reference)
- [[aicp-hardware-build-scenarios]] (AICP hardware build scenarios)
- [[session-2026-04-24-handoff]] (AICP session handoff notes)
- [[postmortem-2026-04-24-k26-local-wrong-path]] (AICP postmortem notes)
