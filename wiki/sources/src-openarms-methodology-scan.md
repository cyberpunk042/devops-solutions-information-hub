---
title: "OpenArms Methodology Scan — Deep Research Findings"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-04-09
updated: 2026-12-10
sources:
  - id: openarms-methodology-scan
    type: documentation
    url: "https://github.com/openarms/openarms"
tags:
  - openarms
  - methodology
  - agent-architecture
  - staged-development
  - auto-loop
  - skills-system
layer: 1
---

# Synthesis: OpenArms Methodology Scan — Deep Research Findings

## Summary

OpenArms is a privacy-first, augmented AI assistant gateway forked from OpenClaw, designed as a solo agent runtime with fleet orchestration capabilities. It embeds a full LLM wiki as its control surface, using YAML frontmatter as a state machine for task tracking without external boards. The methodology enforces a 5-stage protocol (document → design → scaffold → implement → test) with hard boundaries to prevent implementation-first thinking, and one-commit-per-stage discipline. The architecture centers around WebSocket-based gateway daemons with multi-agent routing, plugin-based extensibility for channels/providers, and skills-as-first-class-objects with self-declaring activation triggers and anti-triggers. The system preserves upstream OpenClaw compatibility via a patch-fork model where changes flow both ways.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | OpenArms repository (`/home/jfortin/openarms/`) |
> | Type | Documentation scan (CLAUDE.md, AGENTS.md, VISION.md, CONTRIBUTING.md, wiki/, docs/) |
> | Researcher | DevOps Solutions Research Wiki |
> | Scanned | 2026-04-09 |
> | Project home | https://github.com/openarms/openarms |
> | License | Not specified in source |

## Key Insights

> [!abstract] Architecture as control surface
> OpenArms' core innovation is treating the wiki as the **runtime control surface** — not just documentation. Task frontmatter fields (status, current_stage, stages_completed, readiness, artifacts) form a state machine. No external task board, no MCP tool orchestration needed — the agent reads and writes YAML files as the single source of truth.

> [!abstract] Staged development as anti-chaos mechanism
> The 5-stage protocol (document → design → scaffold → implement → test) with hard boundaries prevents scope creep at the architecture level. Agents are explicitly blocked from writing business logic until the scaffold stage. This is enforced via CLAUDE.md instructions (not MCP tool blocking), making it a "protocol-based" rather than "platform-based" enforcement.

> [!abstract] Skills with self-declaring routing
> Skills use a `description` field that encodes both **activation triggers** ("Use when: ...") and **exclusion zones** ("NOT for: ..."). This enables LLM-readable skill routing without vector search, optimized for agent skill-selection logic at runtime.

> [!abstract] Progressive boundary context
> Each major subsystem boundary has its own `AGENTS.md` co-located with the code (e.g., `src/plugin-sdk/AGENTS.md`, `src/channels/AGENTS.md`). Agents load only the boundary guide relevant to the code they're touching — progressive disclosure of context.

> [!abstract] Gate system with architecture policy isolation
> Three-tier verification: local dev gate (fast, no architecture checks), landing gate (push to main), CI gate (workflow-specific). Architecture policy is deliberately excluded from local dev gate to avoid developer friction, enforced only in CI.

## Platform Architecture

> [!abstract] Gateway-centric design
> A single long-lived gateway daemon owns all messaging surfaces (WhatsApp, Telegram, Discord, Slack, Signal, iMessage) and exposes a typed WebSocket API. Clients (macOS app, CLI, web admin) connect with one WS connection each. Nodes (mobile devices) connect with `role: node` for device capabilities (canvas, camera, screen recording).

### Wire Protocol

| Frame Type | Format | Purpose |
|------------|--------|---------|
| Connect | `{type:"connect"}` | Initial handshake |
| Request | `{type:"req", id, method, params}` | Synchronous call |
| Response | `{type:"res", id, ok, payload|error}` | Response to request |
| Event | `{type:"event", event, payload, seq?, stateVersion?}` | Asynchronous push |

Idempotency keys required for side-effecting methods (send, agent). TypeBox schemas define the protocol → JSON Schema → language-specific models (codegen pipeline).

### Hook Points

**Internal (Gateway) hooks — triggered by commands/lifecycle:**
- `agent:bootstrap`, `/new`, `/reset`, `/stop`

**Plugin hooks (agent + gateway lifecycle):**
- `before_model_resolve`, `before_prompt_build`, `agent_end`
- `before_compaction` / `after_compaction`
- `before_tool_call` / `after_tool_call`
- `message_received` / `message_sending` / `message_sent`
- `session_start` / `session_end`
- `gateway_start` / `gateway_stop`

**Decision semantics:** `{ block: true }` is terminal and stops lower-priority handlers. `{ block: false }` is a no-op.

## Wiki Pattern — Embedded LLM Knowledge Base

The wiki is embedded at `wiki/` with the same structure as the devops-solutions-research-wiki (adapted):

### Directory Structure

```
wiki/
  config/          — methodology.yaml, schema.yaml, agent-directive.md, modes.yaml
  domains/         — vision/, architecture/, capabilities/, ecosystem/
  backlog/         — epics/ (E001-E008), modules/, tasks/ (T001-T022+)
  log/             — operator directives (sacrosanct), session notes, findings
  agent-directive.md — what a solo agent reads when spawned
```

### Schema (`wiki/config/schema.yaml`)

**Frontmatter fields:**

Required: `title`, `type`, `domain`, `status`, `created`, `updated`, `tags`

Optional: `confidence`, `maturity`, `priority`, `epic`, `module`, `assignee`, `estimate`, `sources`, `depends_on`, `blocked_by`

Task-specific required: `task_type`, `current_stage`, `readiness` (0-100), `stages_completed`, `artifacts`

**Page types:**
- Knowledge: `concept`, `reference`, `decision`, `deep-dive`, `comparison`, `pattern`, `lesson`, `index`
- Backlog: `epic`, `module`, `task`, `note`

**Relationship verbs:** BUILDS_ON, ENABLES, BLOCKS, BLOCKED_BY, DEPENDS_ON, RELATES_TO, FEEDS_INTO, DERIVED_FROM, SUPERSEDES, IMPLEMENTS, EXTENDS, CONSTRAINS, PART_OF, PARENT_OF, COMPARES_TO, CONTRADICTS

**Quality gates:** Summary min 20 words, deep analysis min 80 words, min 1 relationship, max 70% concept overlap, stale threshold 30 days.

## Methodology System — Staged Development Protocol

### The 5 Stages

| Stage | Readiness Range | What Agent Does | What Agent Produces | What Agent Must NOT Do |
|-------|----------------|-----------------|---------------------|------------------------|
| **Document** | 0–25% | Read code, understand the problem | Wiki page, gap analysis | Write implementation code |
| **Design** | 25–50% | Make decisions, define config shape | Design doc, type sketches in documentation | Write src/ files |
| **Scaffold** | 50–80% | Create the skeleton | Types, .env.example entries, empty test files | Implement business logic |
| **Implement** | 80–95% | Write the logic | Working implementation, passing compile + lint | Skip type checks |
| **Test** | 95–100% | Prove it works | Passing test suite, no regressions | Leave broken tests |

### Task Types and Required Stages

| task_type | Required Stages |
|-----------|----------------|
| `docs` | document |
| `spike` | document, design |
| `task` | scaffold, implement, test |
| `bug` | document, implement, test |
| `refactor` | document, scaffold, implement, test |
| `epic/module` | document, design, scaffold, implement, test |

**ONE COMMIT PER STAGE.** Format: `feat(wiki): T0XX stage-name — short description`

### Execution Modes (Autonomy Spectrum)

```
full-autonomous ──── autonomous ──── semi-autonomous ──── plan ──── custom
```

- `full-autonomous`: Skips document stage on tasks, no human review, backlog-empty end condition
- `autonomous` (default): All stages enforced, no stops, continues until end condition
- `semi-autonomous`: Pauses after each task for human review
- `document-only` / `design-only` / `scaffold-only`: Stop after that stage
- `plan`: Alias for design-only
- `custom`: Ephemeral, per-run configuration

### End Conditions

- `backlog-empty`: No tasks in draft/active/in-progress status
- `stage-reached`: Current task reaches specified stage
- `time-limit`: Agent has worked N hours
- `cost-limit`: Agent has spent $N on API calls
- `task-count`: Agent has completed N tasks

## The Infinite Auto-Loop Pattern

The auto-loop is the core execution model for solo autonomous agents. It is self-hosting: the agent uses this methodology to build the features that make the methodology better.

### Loop Steps

1. Read CLAUDE.md → methodology.yaml → agent-directive.md → backlog/_index.md
2. Pick highest priority task (filter: epic/module scope, priority, dependencies; skip: done/archived/blocked)
3. Determine next required stage from methodology.yaml task_types
4. Read stage protocol from methodology.yaml
5. Execute ONLY that stage — produce ONLY the artifacts for that stage
6. Update task frontmatter (current_stage, stages_completed, readiness, artifacts, status)
7. Git: stage and commit ALL changed files — ONE COMMIT PER STAGE
8. VERIFY: re-read task file, confirm frontmatter is correct
9. If more stages remain, go to step 3
10. When all stages complete: set status "done", readiness 100
11. Update backlog index (move task to Completed)
12. Write completion log entry to wiki/log/
13. Check end condition — if not met, loop back to step 1
14. Final: commit remaining, print summary

### Stage Boundaries (Critical)

- Document stage: wiki pages ONLY — no src/ files
- Design stage: design docs ONLY — no src/ files
- Scaffold stage: types + empty tests — NO business logic

**Prohibited:**
- Paraphrase operator directives — quote verbatim
- Break OpenClaw upstream compatibility
- Skip stages without explicit mode permission
- Mark task "done" with incomplete stages
- Check "Done When" boxes without verifying the actual artifact exists
- Commit code that doesn't compile or lint

## Agent Directive Template

This is the document a solo agent reads when spawned. It contains:

1. Sacrosanct operator directives (verbatim)
2. Work loop (14-step numbered procedure)
3. Stage enforcement rules (mandatory table)
4. Task frontmatter requirements (YAML template)
5. Git management rules (one commit per stage, push policy, conventional format)
6. Methodology stages summary table
7. Mode configuration (env vars `OPENARMS_AGENT_MODE`, `OPENARMS_AGENT_END_CONDITION`)
8. Task selection algorithm (filter → sort by priority → skip blocked → prefer unblocked deps → resume in-progress)
9. Quality gates per stage (what must be verified before advancing)
10. Absolute prohibitions list
11. Reporting format (what to include in wiki/log/ entries)

**Push policy:** In local workspace (default), do NOT push. Operator pushes when ready. In isolated workspace, push only if `OPENARMS_AGENT_PUSH=true`.

## Automation Subsystem

### Background Tasks

Task lifecycle: `queued → running → (succeeded | failed | timed_out | cancelled | lost)`

Task sources:
- ACP runs → runtime: `acp`, notify: `done_only`
- Subagent spawns → runtime: `subagent`, notify: `done_only`
- Cron jobs → runtime: `cron`, notify: `silent`
- CLI operations → runtime: `cli`, notify: `done_only`

**NOT tasks:** Heartbeat turns, normal interactive chat, direct /command responses.

**Storage:** SQLite at `$OPENARMS_STATE_DIR/tasks/runs.sqlite`. Sweeper every 60s. 7-day retention.

**Notification policies:** `done_only` (default), `state_changes`, `silent`

### ClawFlow

Flow = job-level wrapper above tasks. One flow ID for the whole job. Linear execution model: create flow → run task → wait → resume → next task or finish. Does NOT own branching/business logic (that belongs in authoring layers: Lobster, acpx, TypeScript helpers, bundled skills).

## Multi-Agent Routing

### Agent Isolation Model

Each agent is a fully isolated "brain" with its own:
- Workspace (files, AGENTS.md/SOUL.md/USER.md, persona rules)
- State directory (`agentDir`) for auth profiles, model registry, per-agent config
- Session store (`~/.openarms/agents/<agentId>/sessions/`)
- Auth profiles (NOT shared — never reuse `agentDir` across agents)
- Skills (per-agent via workspace `skills/`, shared via `~/.openarms/skills`)

### Routing Rules (Deterministic, Most-Specific Wins)

1. `peer` match (exact DM/group/channel id)
2. `parentPeer` match (thread inheritance)
3. `guildId + roles` (Discord role routing)
4. `guildId` (Discord)
5. `teamId` (Slack)
6. `accountId` match for channel
7. Channel-level match (`accountId: "*"`)
8. Fallback to default agent

## Skills System

### Skill File Structure (`SKILL.md`)

```yaml
---
name: github
description: "GitHub operations via gh CLI: issues, PRs, CI runs..."
metadata:
  {
    "openarms":
      {
        "emoji": "🐙",
        "requires": { "bins": ["gh"] },
        "install": [
          {
            "id": "brew",
            "kind": "brew",
            "formula": "gh",
            "bins": ["gh"],
            "label": "Install GitHub CLI (brew)"
          }
        ]
      }
  }
---
```

**Frontmatter fields:**
- `name`: skill identifier
- `description`: capability summary + WHEN TO USE / NOT TO USE signals
- `metadata.openarms.emoji`: display emoji
- `metadata.openarms.requires`: binary requirements (`bins` or `anyBins`)
- `metadata.openarms.install`: installation steps with `id`, `kind` (brew/apt/node), `package/formula`, `bins`, `label`

### Sample Skills Directory (50+ skills)

1password, apple-notes, apple-reminders, bear-notes, blogwatcher, blucli, bluebubbles, camsnap, canvas, clawflow, clawflow-inbox-triage, clawhub, coding-agent, discord, eightctl, gemini, gh-issues, github, gog, goplaces, healthcheck, himalaya, imsg, mcporter, model-usage, nano-pdf, node-connect, notion, openai-whisper, openai-whisper-api, openhue, oracle, ordercli, peekaboo, sag, session-logs, sherpa-onnx-tts, skill-creator, slack, songsee, sonoscli, spotify-player, summarize, things-mac, tmux, trello, video-frames, voice-call, wacli, weather, xurl

**Policy:** New skills should be published to ClawHub first (`clawhub.ai`), not added to core.

## Plugin Architecture Pattern

### Plugin Contract

All plugins access core exclusively through `openarms/plugin-sdk/*`. Three plugin categories:

1. **Channel plugins** — add new messaging surfaces
2. **Provider plugins** — add new AI model providers
3. **Bundled plugins** — workspace packages shipped with OpenArms (Matrix, Zalo, Voice Call, etc.)

**Naming convention:** Plugin id anchored across:
- `openarms.plugin.json:id`
- Default workspace folder name
- Package names (`@openarms/<id>` or approved suffix forms: `-provider`, `-plugin`, `-speech`, `-sandbox`, `-media-understanding`)
- `openarms.install.npmSpec` = package name
- `openarms.channel.id` = plugin id

**Install constraint:** `npm install --omit=dev` in plugin dir. Runtime deps in `dependencies`. No `workspace:*` in `dependencies`.

**Boundary rule:** Plugin production code MUST NOT import `src/**`, `src/plugin-sdk-internal/**`, or another extension's `src/**` directly.

**MCP integration:** Via `mcporter` bridge (https://github.com/steipete/mcporter) rather than first-class MCP runtime in core.

## Operational Patterns

### The "Log as Sacrosanct Directive" Pattern

All operator directives are stored verbatim in `wiki/log/` and referenced by date. These are treated as primary source of truth — quoted, never paraphrased. CLAUDE.md explicitly says operator directives live at `wiki/log/2026-04-08-initial-vision.md` and must never be paraphrased, diluted, or overridden.

### The "Auto-Notification Pattern"

Long-running background tasks should append completion notification to the agent prompt:
```
When completely finished, run:
openarms system event --text "Done: [brief summary]" --mode now
```
This triggers immediate heartbeat wake instead of waiting for next scheduled interval.

### The "Skill Self-Declaration Pattern"

Each skill's frontmatter `description` field encodes:
1. What the skill does (capability)
2. WHEN to activate it (trigger conditions)
3. When NOT to use it (explicit anti-triggers)

### The "Progressive Boundary AGENTS.md" Pattern

Each major subsystem boundary has its own `AGENTS.md` file co-located with the code. This provides "progressive disclosure" of context — agents load only the boundary guide relevant to the code they're touching.

### The "Frontmatter as State Machine" Pattern

Task frontmatter fields form a state machine:
- `status` transitions: `draft → active → in-progress → done`
- `current_stage` + `stages_completed` track precise progress
- `readiness` (0-100) derived from stage completion
- `artifacts` lists concrete file evidence of work done

### The "Gate System" Pattern

Three verification levels with explicit semantics:
1. **Local dev gate**: `pnpm check` — fast loop, excludes architecture policy guards
2. **Landing gate**: `pnpm check + test + build` — for pushing to main
3. **CI gate**: workflow-specific — `check`, `check-additional` (architecture policy), `build-smoke`

## Cross-Project Ecosystem Relationships

OpenArms is one node in a 6-project ecosystem:

| Project | Role | Relationship |
|---------|------|--------------|
| OpenArms | Privacy-first AI gateway | Subject of this scan |
| OpenFleet | 10-agent orchestrator | OpenArms is the runtime; patches flow both ways |
| AICP (devops-expert-local-ai) | Local AI inference (78 skills, LocalAI) | OpenArms routes to AICP for local model execution |
| DSPD | Project management via Plane | OpenArms integrates for task tracking |
| Research Wiki (devops-solutions-research-wiki) | LLM knowledge spine | OpenArms wiki ADAPTED from Research Wiki pattern |
| Control Plane | Infrastructure visibility | OpenArms integrates for infra observability |

**Fork model:** OpenArms forks OpenClaw. 13 patches maintained in OpenFleet that also apply to OpenClaw/OpenArms. Must maintain upstream pull capability.

**Wiki adaptation:** The OpenArms wiki directly reuses the LLM wiki pattern from devops-solutions-research-wiki. Same: YAML frontmatter schema (adapted), typed relationships, domain/_index.md pattern, status lifecycle, quality gates. Different: backlog types added (epic/module/task), stage tracking fields, methodology integration.

## Relationships

- SOURCE_OF: `wiki/domains/architecture/auto-loop.md`
- SOURCE_OF: `wiki/domains/vision/openarms-identity.md`
- SOURCE_OF: `wiki/domains/ecosystem/openfleet-patch-parity.md`
- RELATES_TO: `wiki/sources/src-openfleet-readme.md`
- RELATES_TO: `wiki/sources/src-openfleet-claude.md`
- RELATES_TO: `wiki/sources/src-openfleet-docs-architecture.md`
- RELATES_TO: `wiki/sources/src-openfleet-agents.md`
- RELATES_TO: `wiki/sources/src-openfleet-methodology-scan.md`
- RELATES_TO: `wiki/sources/src-2026-04-08-initial-vision.md`
