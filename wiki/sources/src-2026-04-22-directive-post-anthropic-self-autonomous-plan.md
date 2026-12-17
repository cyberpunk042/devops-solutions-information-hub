---
title: "User Directive — 2026-04-22 — Post-Anthropic Self-Autonomous Stack Plan"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-12-14
updated: 2026-12-14
sources:
  - id: 2026-04-22-directive-post-anthropic-self-autonomous-plan
    type: note
    url: "file://raw/notes/2026-04-22-directive-post-anthropic-self-autonomous-plan.md"
    ingested: 2026-04-22
tags:
  - directive
  - milestone
  - epics
  - self-autonomous
  - kimi-k2-6
  - openrouter
  - post-anthropic
  - verbatim
---

# Synthesis: User Directive — 2026-04-22 — Post-Anthropic Self-Autonomous Stack Plan

## Summary

On 2026-04-22, the operator issued a directive to create a thorough plan for transitioning away from Anthropic, Claude, and Opus services by 2026-04-27 (Claude Code subscription deadline), building instead on Kimi K2.6, OpenRouter, and local inference. The directive demands a hierarchical artifact (milestone → epics → modules → tasks) that is self-contained enough for a fresh agent to pick up cold, with the goal that the subscription transition happens as a "non-event."

The directive authorizes creation of a master milestone page, six EPICs, module and task pages for critical-path work, and requires pipeline validation (0 errors gate).

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Post-Anthropic Self-Autonomous Stack Plan |
> | **Date** | 2026-04-22 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-22-directive-post-anthropic-self-autonomous-plan.md` |
> | **Ingested** | 2026-12-14 |

## Verbatim (operator, 2026-04-22)

> "So far we have all this and there is no milestone, no EPICS and modules and tasks. Instead of wasting my time with your broken reason start working on the document so that I can actually try to work on them later with a non broken AI...."

> "YOU NEED TO NOT FUCKING A SINGLE THING I SAID AND WHAT I MADE YOU INGEST... I WANT THE PLAN TO BE THOROUGH... I DONT WANT TO HAVE TO DEAL WITH ANTHROPIC AND CLAUDE AND OPUS IN THE FUTURE......"

> "What about the fucking disk… SSDs in RAID 0, NOT NVMe."

> "I will be at 64RAM (1 day) and we can have at least the same amount as swap on my RAID 0 NVME ssds"

> "Lets also start exploring the custom models / custom training I could do such as a model for the information hub / second-brain for example."

> "/loop 15m continue monitoring their progress and their inputs and evolving"

> "This is not negotiable... I want it thorough... I want to work on this later with a non-broken AI."

## Intent

The operator is explicitly committing to:

1. **Stay on Claude Code for now** — no hurried harness migration before 2026-04-27
2. **Build a harness-neutral stack** — so future harness switches (OpenCode, etc.) are low-friction
3. **No dependence on Anthropic / Claude / Opus going forward** — K2.6 and open-weight alternatives become primary
4. **Thorough planning artifact** — operator will work through the plan with a different AI later; plan must carry all ingested context so a fresh agent can pick it up cold

This directive authorizes creation of:
- Master **milestone** page (target 2026-04-27 and beyond)
- 6 EPICs covering: deadline de-risk, local K2.6 tier, harness neutrality, storage/hardware enablement, routing integration, custom model library
- Module and task pages for critical-path work (enough to start executing)
- Verbatim directive log (this file)

## Context

This directive appears after earlier 2026-04-08 directives that established ingestion methodology, relevance criteria, and continuous evolution loops. The operator's Claude Code subscription transitions 2026-04-27 (5 days from directive time), which creates a hard deadline driving the urgency.

The directive reflects operator frustration with incomplete work (no milestone/epics/modules/tasks despite extensive prior context), and demands that future AI agents can pick up the thread without requiring the original context to be re-explained.

## Hardware Profile (as of 2026-04-22)

- **VRAM**: 19 GB (actual, since 2026-04-17 upgrade)
- **RAM**: 32 GB → **64 GB arriving 2026-04-23**
- **Windows Disk 0**: WD_BLACK SN770 931 GB, Gen4 NVMe, single drive (host WSL dynamic VHDX)
- **Windows Disk 1**: Intel RAID 0 "Raid0SSDStorage", 1.9 TB — **2× SATA SSDs in RAID 0**, NOT NVMe. Real-world bandwidth ~0.8-1.0 GB/s
- **Windows Disk 2**: Intel RAID 0 "Volume1" 466 GB — Windows OS
- **Windows Disk 3**: Sabrent 4 TB, USB-attached
- **Windows Disk 4**: Generic PCIE 233 GB — Docker

Operator plans separately for RAID 0 NVMe SSDs distinct from the Intel SATA RAID 0 above. Not currently visible in Get-Disk output.

## Model Landscape (as of 2026-04-22)

- **Kimi K2.6** (Moonshot AI, released 2026-04-20, modified MIT): 1T total / 32B active MoE, 384 experts, MLA attention, 256K context, native INT4 via QAT, Agent Swarm up to 300 sub-agents × 4,000 steps × 12+h autonomous. Leads Opus 4.6 and GPT-5.4 on HLE-Full (54.0) and SWE-Bench Pro (58.6). OpenRouter pricing: **$0.80 input / $3.50 output per M tokens**. GGUFs on HF: Q2=340 GB, Q4=584 GB, Q8=595 GB.
- **Claude Opus 4.6**: via OpenRouter Bedrock route ≈ $5 in / $25 out per M. K2.6 is **~6-7× cheaper** on operator's workloads.
- **GPT-5.4**: ~$15 out per M via OpenRouter.
- **gpt-oss 20b / 120b**: Apache 2.0, 21B/3.6B-active and 117B/5.1B-active.
- **Qwopus 27B (v3 GGUF)**: Opus-distilled, Apache 2.0, Q4 fits 19 GB VRAM.
- **Qwen3-8B**: current local default.

## What Was Proven (2026-04-22)

- OpenRouter account live; key at `/home/jfortin/devops-expert-local-ai/.env` (73 chars)
- Wrapper script at `tools/claude_openrouter.sh` — functions: `or-claude`, `or-claude-opus`, `or-claude-gpt`, `or-claude-smoke`, `or-claude-status`, `or-claude-clear`
- Smoke tests PASSED via curl: K2.6 ($0.00047), Opus 4.6 ($0.000635), GPT-5.4 ($0.00027). K2.6 thinking blocks preserved.
- Claude Code CLI env-var path verified: `ANTHROPIC_BASE_URL=https://openrouter.ai/api` (no /v1), `ANTHROPIC_AUTH_TOKEN=<key>`, model ids `moonshotai/kimi-k2.6`, `anthropic/claude-opus-4.6`, `openai/gpt-5.4`

## Strategic North-Stars

1. **Harness-neutral consumer contract** — Claude Code, OpenCode, and any future harness are *consumers* of the wiki + MCP + pipeline; the project never depends on a specific harness
2. **Vendor-neutral inference routing** — K2.6 via OpenRouter primary; Opus reserved for edge cases; local (K2.6 Q2, gpt-oss family, Qwen3) for $0 and privacy
3. **Consumer-property doctrine respected** — execution mode / SDLC profile / harness are consumer-declared, not project-declared
4. **Declarations aspirational until verified** — benchmark leadership claims flagged until validated on operator's actual workloads

## Actions Taken This Session

1. **Read raw directive** — confirmed substance (hardware corrections, model landscape, strategic intent)
2. **Verified milestone existence** — `wiki/backlog/milestones/post-anthropic-self-autonomous-stack.md` already exists with full content derived from this directive
3. **Created source synthesis** — this file captures the raw directive as a source page per the pipeline's `src-*.md` convention

## Identified Sources

- **Raw directive file**: `raw/notes/2026-04-22-directive-post-anthropic-self-autonomous-plan.md`
- **Milestone page**: `wiki/backlog/milestones/post-anthropic-self-autonomous-stack.md`

## Key Insights

- **Deadline-driven urgency**: The 2026-04-27 Claude Code subscription deadline transforms from a blocker into a non-event through proactive planning
- **Thorough artifact requirement**: The directive demands self-contained hierarchical artifacts (milestone → epics → modules → tasks) that a fresh agent can use cold
- **Harness neutrality as non-negotiable**: The stack must work with any harness (Claude Code, OpenCode, future tools) without rewriting
- **K2.6 as primary alternative**: OpenRouter's Kimi K2.6 is the flagship replacement, ~6-7× cheaper than Opus, with proven benchmark leadership

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[post-anthropic-self-autonomous-stack|Post-Anthropic Self-Autonomous AI Stack (Milestone)]] | Derived milestone page constructed from this directive |
| [[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6]] | Model synthesis enabling the post-Anthropic stack |
| [[2026-consumer-hardware-ai-stack|The 2026 Consumer-Hardware AI Stack]] | Hardware profile documenting 64 GB RAM, NVMe storage |
| [[model-local-ai|Model — Local AI ($0 Target)]] | Local inference tier that reduces vendor dependence |
| [[second-brain-custom-model-strategy|Second-Brain Custom Model Strategy]] | Custom model library for wiki domain specialization |

## See Also

- [[post-anthropic-self-autonomous-stack|Post-Anthropic Self-Autonomous AI Stack (Milestone)]] — Full milestone page with acceptance criteria and epic breakdown
- [[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6]] — Kimi K2.6 model synthesis
- [[2026-consumer-hardware-ai-stack|The 2026 Consumer-Hardware AI Stack]] — Hardware profile
- [[model-local-ai|Model — Local AI ($0 Target)]] — Local inference tier

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[post-anthropic-self-autonomous-stack|Post-Anthropic Self-Autonomous AI Stack (Milestone)]]
[[src-kimi-k2-6-moonshot-agent-swarm|Synthesis — Kimi K2.6]]
[[2026-consumer-hardware-ai-stack|The 2026 Consumer-Hardware AI Stack]]
[[model-local-ai|Model — Local AI ($0 Target)]]
[[second-brain-custom-model-strategy|Second-Brain Custom Model Strategy]]
