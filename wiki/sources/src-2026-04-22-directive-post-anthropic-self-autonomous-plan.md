---
title: "Synthesis — Post-Anthropic Self-Autonomous Stack Directive (2026-04-22): Harness-Neutral, Vendor-Neutral 5-Day Plan to Break Anthropic/Claude Dependence Before the 2026-04-27 Subscription Transition"
aliases:
  - "Synthesis — Post-Anthropic Self-Autonomous Stack Directive"
  - "Post-Anthropic Directive 2026-04-22"
  - "Self-Autonomous Stack Plan Directive"
type: source-synthesis
domain: ai-infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: directive-post-anthropic-2026-04-22
    type: note
    file: raw/notes/2026-04-22-directive-post-anthropic-self-autonomous-plan.md
    description: "Verbatim operator directive log (2026-04-22) — the thorough, self-contained plan authorizing the Post-Anthropic milestone: stay on Claude Code for now, build harness-neutral + vendor-neutral stack, no future dependence on Anthropic/Claude/Opus, K2.6 + open-weight models as primary, planning artifact structured milestone → epics → modules → tasks for a fresh AI to pick up cold. Contains corrected hardware facts, the 2026-04-22 model landscape, Day-0 OpenRouter proof points, and four strategic north-stars."
tags:
  - operator-directive
  - post-anthropic
  - harness-neutrality
  - vendor-neutrality
  - anti-vendor-lock-in
  - kimi-k2-6
  - openrouter
  - self-autonomous-stack
  - source-synthesis
  - "2026-04-22"
relationships:
  - verb: DRIVES
    targets:
      - "[[post-anthropic-self-autonomous-stack|Milestone: Post-Anthropic Self-Autonomous AI Stack]]"
  - verb: RELATES_TO
    targets:
      - "[[Harness Contract — Invariants for a Harness-Neutral Ecosystem|Harness Contract]]"
  - verb: COMPLEMENTS
    targets:
      - "[[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|Anti-vendor lock-in is an empirical claim when every stack layer has paper evidence]]"
---

# Synthesis — Post-Anthropic Self-Autonomous Stack Directive (2026-04-22)

## Summary

A verbatim operator-directive log captured 2026-04-22 — five days before the
operator's Claude Code subscription transitions — authorizing a **thorough,
self-contained planning artifact** so the operator can later work through it with a
"different AI" cold. The directive's core commitments: (1) **stay on Claude Code for
now** — no hurried harness migration; (2) build a **harness-neutral** stack where
Claude Code, OpenCode, and any future harness are merely *consumers* of the
wiki + MCP + pipeline; (3) **no dependence on Anthropic / Claude / Opus going
forward** — Kimi K2.6 and open-weight alternatives become primary; (4) the plan must
be hierarchical (milestone → epics → modules → tasks) and carry all ingested context
so a fresh agent can execute from it without prior session state. The note also
records corrected hardware facts (the operator's 1.9 TB RAID 0 is **2× SATA SSDs,
NOT NVMe** — slower than the NVMe VHDX at `/dev/sdd` — and the operator separately
plans NVMe RAID 0 additions), the 2026-04-22 model landscape, and Day-0 proof points
from an OpenRouter setup completed the same day.

## Directive Intent and Authorized Artifacts

The operator's stated urgency ("I DONT WANT TO HAVE TO DEAL WITH ANTHROPIC AND
CLAUDE AND OPUS IN THE FUTURE… This is not negotiable") authorized creation of:

- A master **milestone** page targeting 2026-04-27 and beyond — landed as
  `wiki/backlog/milestones/post-anthropic-self-autonomous-stack.md`
  (P0, later extended through 2026-05-04 with additional acceptance criteria).
- **Six epics** (E007–E012) covering: OpenRouter deadline de-risk, local K2.6
  offline frontier tier, harness neutrality + OpenCode parity, storage/hardware
  enablement (64 GB RAM + `/dev/sdd` + tiering), AICP routing integration, and the
  custom-model library (Unsloth LoRAs).
- Critical-path module and Day 1–3 task pages, gated by the pipeline's 0-validation-
  error post-chain.

## Hardware Facts (Corrected, 2026-04-22)

| Disk | Hardware | Role |
|---|---|---|
| Disk 0 | WD_BLACK SN770 931 GB Gen4 NVMe | Hosts WSL VHDX (`/dev/sdd`, ~5–7 GB/s) — preferred model-weights home |
| Disk 1 | Intel RAID 0 "Raid0SSDStorage" 1.9 TB — **2× SATA, not NVMe** (~0.8–1.0 GB/s) | Slower than `/dev/sdd`; not preferred for weights |
| Disk 2 | Intel RAID 0 "Volume1" 466 GB | Windows OS — off-limits |
| Disk 3 | Sabrent 4 TB USB | 1–4 GB/s depending on USB bus |
| Disk 4 | Generic PCIe 233 GB | Docker — off-limits |

VRAM: 19 GB (post 2026-04-17 upgrade); RAM 32 GB → 64 GB arriving 2026-04-23. The
operator explicitly corrected an earlier mischaracterization: the 1.9 TB array is SATA
RAID 0, **not** NVMe; a separate NVMe RAID 0 plan exists but is out of scope for the
5-day plan. `/mnt/d` (9P from Windows) caps at 1–2 GB/s — do not use for hot weights.

## Model Landscape at Directive Time (2026-04-22)

- **Kimi K2.6** (Moonshot, released 2026-04-20, modified MIT): 1T-total/32B-active
  MoE, 384 experts, MLA attention, 256K context, native INT4 QAT; leads Opus 4.6 and
  GPT-5.4 on HLE-Full (54.0) and SWE-Bench Pro (58.6). OpenRouter pricing $0.80 in /
  $3.50 out per M tokens. GGUF sizes: Q2 = 340 GB, Q4 = 584 GB, Q8 = 595 GB.
- **Cost correction**: K2.6 via OpenRouter is **~6–7× cheaper** than Opus 4.6 via the
  OpenRouter Bedrock route on the operator's workloads — not the 20× suggested by
  initial list-price estimates. GPT-5.4 (~$15 out/M) kept as specialty fallback.
- **Local tier**: gpt-oss 20b/120b (Apache 2.0; 20b fits 19 GB VRAM natively), Qwopus
  27B v3 GGUF (Opus-distilled, Q4 fits VRAM), Qwen3-8B (current local default),
  AirLLM (layer-wise inference for oversized models), Unsloth (2× faster LoRA
  fine-tuning, ~70% less VRAM).

## Day-0 Proof Points (Same-Day OpenRouter Enablement)

The directive doubles as a verified status record: OpenRouter account live; wrapper
script `tools/claude_openrouter.sh` with `or-claude*` functions; curl smoke tests
passed for K2.6 ($0.00047/call), Opus 4.6 ($0.000635), and GPT-5.4 ($0.00027);
K2.6 thinking blocks preserved; the OpenRouter "Anthropic Skin"
(`ANTHROPIC_BASE_URL=https://openrouter.ai/api` without `/v1`, empty
`ANTHROPIC_API_KEY`) confirmed functional. The interactive Claude Code CLI →
OpenRouter → K2.6 session test was pending operator execution.

## Strategic North-Stars

1. **Harness-neutral consumer contract** — harnesses consume the stack; the project
   never depends on a specific harness.
2. **Vendor-neutral inference routing** — K2.6 via OpenRouter primary; Opus reserved
   for edge cases; local (K2.6 Q2, gpt-oss, Qwen3) for $0 and privacy.
3. **Consumer-property doctrine** — execution mode / SDLC profile / harness are
   consumer-declared, not project-declared.
4. **Declarations aspirational until verified** — benchmark-leadership and capability
   claims stay flagged until validated on the operator's actual workloads.

## Key Insights

- **The deadline was the forcing function**: a 5-day window (2026-04-22 → 2026-04-27)
  converted "reduce Anthropic dependence" from a standing intention into a P0 milestone
  with dated acceptance criteria — including making the subscription transition itself
  an acceptance test ("the 2026-04-27 transition was a non-event").
- **Plan-as-handoff is the design constraint**: the artifact must be self-contained
  enough for a *different, fresh AI* to execute cold — hierarchical (milestone → epics
  → modules → tasks), carrying ingested context, with verbatim directives preserved as
  sacrosanct.
- **Corrected hardware facts prevent a costly wrong path**: the 1.9 TB RAID 0 is SATA
  (not NVMe) and is *slower* than the NVMe VHDX at `/dev/sdd` — exactly the class of
  assumption error the companion K2.6 wrong-path postmortem later showed to be
  expensive. The directive front-loads verified facts (bandwidths, VRAM, disk roles,
  off-limits disks).
- **Cost claims were corrected downward before planning on them**: ~6×–7× (not 20×)
  savings for K2.6 vs Opus on real workloads — an instance of north-star #4
  ("declarations aspirational until verified").
- **Day-0 proof before planning**: OpenRouter + Anthropic-Skin routing was smoke-tested
  the same day, so the de-risk epic started from verified plumbing, not hypotheses.

## Relationships

- [[post-anthropic-self-autonomous-stack|Milestone: Post-Anthropic Self-Autonomous AI Stack]]
  — the milestone this directive authorized; its acceptance criteria were later
  extended through 2026-05-04.
- [[Harness Contract — Invariants for a Harness-Neutral Ecosystem|Harness Contract]] —
  the spine standard that operationalizes north-star #1 (harnesses as consumers).
- [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|Anti-vendor lock-in is an empirical claim…]] —
  the later synthesized lesson these north-stars prefigure.
- [[src-aicp-postmortem-2026-04-24-k26-local-wrong-path|AICP Postmortem — K2.6 Wrong Path]] —
  the two-days-later counter-example: unverified hardware/path assumptions on the same
  workstation.

## Synthesis Notes

This note is directive-derived material, not an external article. Its downstream
impact is already visible in the vault: the milestone it authorized carries acceptance
criteria extended through 2026-05-04 (3-layer Multica+harness+AICP composability,
RTX 4090 local tier, trust/compression layer, and the custom-tailored model-group
mission). The four north-stars are the directive's most durable contribution — they
prefigure both the Harness Contract spine standard and the anti-vendor-lock-in lesson.
Per pipeline policy, no maturity promotion is claimed here; this page stays
`source-synthesis` at seed maturity for human review.