---
title: Ground-truth probe — Deterministic Shell, LLM Core live instance (sovereign-os agent loop)
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-26
updated: 2026-12-26
sources:
  - id: probe-2026-12-26-read-only
    type: observation
    project: sovereign-os
    path: docs/sdd/712-server-side-agentic-tool-use.md
    description: "Read-only probe of ai-workstation 2026-12-26: repo files, docs/sdd, systemd unit env, running processes."
tags: [ground-truth, sovereign-os, agent-loop, gatewayd, deterministic-shell, evolution-agent, probe]
---

## Summary

Read-only ground-truth probe (2026-12-26, evolution-agent run) supporting the
2026-12-26 layered refresh of
[[deterministic-shell-llm-core|Deterministic Shell, LLM Core]]. No sovereign-os
file was mutated.

## Findings

1. **Retired ecosystem absent (confirmed).** `~/OpenFleet`, `~/openfleet`,
   `~/OpenArms`, `~/openarms`, `~/AICP`, `~/devops-expert-local-ai` all
   `No such file or directory` on ai-workstation. OpenArms deprecation: operator
   directive 2026-12-21, verbatim (sacrosanct,
   `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
   *"the second-brain / devops-information-hub is outdated, it still talk about
   openarms but that is deprecated, an old idea no longer needed"*.

2. **Agent loop crates exist.** `crates/sovereign-agent-loop/src/lib.rs`: ReAct
   control loop (`AgentLoop` + `Responder` trait + `ToolRegistry` dispatch +
   `ScriptedResponder` for tests; every step recorded). `crates/sovereign-agent-runtime/`
   binary drives `sovereign-llm` through the loop (real engine, random weights) plus
   a scripted demo.

3. **Server-side agentic path (SDD-712).** `crates/sovereign-gatewayd/src/agentic.rs`:
   `GatewayResponder` wraps the daemon's `GatewayServer`, re-sending the growing
   transcript to `generate_chat` per step (SDD-206 safety spine screens every step).
   `run_agent` → `run_loop` composes `AgentLoop` (step cap + repeat-guard) with
   `builtin_registry`/`builtin_specs` and the SDD-711 `tool_specs_to_prompt` preamble.
   Journal logs every step's raw reply + tool outcome. Operator chose Option A
   2026-07-14, verbatim: *"go with A"*.

4. **Tool catalog (SDD-713).** Registered: `upper`, `lower`, `reverse`,
   `wordcount`, `charcount` (pure), `calc`, `time`, plus `recall` (Cortex memory)
   and `search` (corpus) when handles are supplied. Slice-1 tools pure by design
   (root-adjacent daemon, no sandbox needed); `builtin_tools()`/`builtin_specs()`
   lockstep asserted by a test.

5. **Live gating on this host.** `systemctl show sovereign-gatewayd -p Environment`
   carries `SOVEREIGN_GATEWAY_AGENTIC=1` (default OFF; consciously enabled here) with
   `SOVEREIGN_GATEWAY_MODEL=/mnt/vault/models/smollm2-1.7b-instruct`; process
   `/usr/local/bin/sovereign-gatewayd --http` running (PID 4226 at probe time).
   Two-gate posture: per-request `"sovereign_agentic": true` opt-in AND the env
   kill-switch.

6. **Design frontier (SDD-718, scoping).** Autonomy is a harness build: both-tiered
   harness decision (in-daemon self-loop vs OpenClaw full harness with sub-agents,
   SDD-705), hanging SDDs 719 (`/goal` lock) and 720 (permission modes in the loop).
   Operator directive 2026-07-16, verbatim: *"I want it like Claude Opus and able to
   set the Auto mode and just in general have it work multiple query and launch
   sub-agents and continue and do real round, real iterations … I want one properly
   able to think and delegate."*

## Action taken

Layered dated banner + new frontmatter source + updated/last_reviewed → 2026-12-26
on `wiki/patterns/03_validated/architecture/deterministic-shell-llm-core.md`.
Historical OpenFleet/AICP instance text retained verbatim (adding ≠ discarding).