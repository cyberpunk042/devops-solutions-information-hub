---
id: src-cyberpunk042ocmc-backup
title: OpenClaw Mission Control (Backup)
slug: cyberpunk042ocmc-backup
source_url: https://github.com/cyberpunk042/ocmc-backup
ingested: 2026-05-15
type: source-synthesis
domain: ecosystem-projects
status: synthesized
confidence: high
created: 2026-12-07
updated: 2026-12-07
sources:
  - id: raw/articles/cyberpunk042ocmc-backup.md
    type: documentation
    file: raw/articles/cyberpunk042ocmc-backup.md
    description: "Minimal source card with GitHub URL only (no README captured)."
authors: cyberpunk042
abstract: "OpenClaw Mission Control is the centralized operations and governance platform for running OpenClaw across teams and organizations, with unified visibility, approval controls, and gateway-aware orchestration."
tags:
  - openclaw
  - mission-control
  - agent-orchestration
  - governance
  - approval-workflow
  - gateway-management
---

# OpenClaw Mission Control (Backup)

**Source:** https://github.com/cyberpunk042/ocmc-backup  
**Canonical:** https://github.com/abhi1693/openclaw-mission-control  
**Ingested:** 2026-05-15  
**Type:** source-synthesis  

## Key Insights

**1. Unified operations surface for agent work.**

Mission Control consolidates planning, execution, review, and audit into a single system rather than splitting work across multiple tools. This operations-first design enables reliable agent work with clear approval trails and auditability.

**2. Governance built as first-class features.**

Approvals, authentication modes, and clear control boundaries are not add-ons but integral parts of the platform. The dual-mode auth (`local` bearer token and `clerk` JWT) supports both self-hosted and external identity providers.

**3. Gateway-aware orchestration.**

The platform is built to operate both local and connected runtime environments. Gateways enable distributed execution without changing the operator workflow, supporting hybrid or fully distributed deployments.

**4. API-first with unified data model.**

The same objects and lifecycle used in the web UI are available via API, allowing operators and automation to act on identical data. This eliminates dual-track workflows and ensures consistency.

**5. Team-scale structure.**

Organizations, board groups, boards, tasks, tags, and users are all part of one system of record, enabling multi-team agent operations across self-hosted or internal environments.

## Summary

This repository is a backup of the OpenClaw Mission Control repository originally hosted at `https://github.com/abhi1693/openclaw-mission-control`. Mission Control is the centralized operations and governance platform for running [[project:OpenClaw]] across teams and organizations.

## Functionality

Mission Control provides a single interface for:

- **Work orchestration**: manage organizations, board groups, boards, tasks, and tags.
- **Agent operations**: create, inspect, and manage agent lifecycle.
- **Governance and approvals**: route sensitive actions through explicit approval flows.
- **Gateway management**: connect and operate gateway integrations for distributed environments.
- **Activity visibility**: review a timeline of system actions for debugging and accountability.
- **API-first model**: support both web workflows and automation clients.

## Architecture

- **Backend**: FastAPI service (`backend/app/`), with API routes, data models, schemas, and service logic.
- **Frontend**: Next.js application (`frontend/src/app/`).
- **Deployments**: Supports Docker Compose or local development mode.
- **Migrations**: Alembic (`backend/migrations/`).
- **Tests**: pytest (`backend/tests/`), vitest + Testing Library (`frontend/`).

## Development

- `make setup`: install/sync backend and frontend dependencies.
- `make check`: closest CI parity run (lint, typecheck, tests/coverage, frontend build).
- `make api-gen`: regenerate frontend API client.
- Fast local loop:
  - `docker compose -f compose.yml --env-file .env up -d db`
  - `cd backend && uv run uvicorn app.main:app --reload --port 8000`
  - `cd frontend && npm run dev`

## Authentication

- `local`: shared bearer token mode (default for self-hosted).
- `clerk`: Clerk JWT mode.

## Documentation

Complete guides for deployment, production, troubleshooting, and testing are in the `/docs` directory.

## License

MIT License.

## Relationships

| Page | Relationship |
|------|--------------|
| [[project:OpenClaw Gateway]] | Runtime orchestration and distributed execution |
| [[project:OpenClaw Agent]] | Autonomous execution units managed by Mission Control |
| [[project:OpenClaw DevOps Solution]] | Context for OpenClaw tooling and ecosystem |

## See Also

- [[project:OpenClaw Gateway]] — Distributed runtime orchestration.
- [[project:OpenClaw Agent]] — Autonomous execution units.
- [[project:OpenClaw Mission Control]] — Project home page (canonical).
- [[project:OpenClaw DevOps Solution]] — Context for OpenClaw tooling.

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->
