---
title: "Synthesis — Operator Directive (2026-04-17): The Open-Model Ingestion Triad — AirLLM + NVMe disk-offload question, the gpt-oss 'Open Models Now Compete' push, and the 'I don't know where to look' meta-question that forged the Open-Model Evaluation Framework"
aliases:
  - "Synthesis — Open-Model Ingestion Triad Directive (2026-04-17)"
  - "Operator Directive — AirLLM / gpt-oss / Evaluation-Framework Triad (2026-04-17)"
type: source-synthesis
layer: 1
domain: cross-domain
status: synthesized
confidence: high
maturity: seed
created: 2026-12-20
updated: 2026-12-20
sources:
  - id: 2026-04-17-directive-airllm-ingest-nvme-question
    type: directive
    file: raw/notes/2026-04-17-directive-airllm-ingest-nvme-question.md
    title: "Operator directive — 2026-04-17 — Ingest AirLLM + the NVMe-SSD-as-VRAM question (verbatim)"
    description: "Verbatim operator directive captured 2026-04-17: pastes https://github.com/lyogavin/airllm and https://datasharepro.in/airllm/, states that 19 GB VRAM is now ACTUAL hardware (not planned), and asks the emergent question 'if the best solution is not to use my nvme ssd space?!' — i.e., should the $0 local-inference path stream model weights from disk instead of fitting them in VRAM? The note records a 7-step action plan (fetch both sources with pipeline fetch, multi-pass ingestion, depth verification against the real repo README and a real code example not just the marketing article, cross-reference Model — Local AI / hardware-upgrade memory / $0-target subsystem / AICP project profile, answer the NVMe question explicitly, update project_hardware_upgrade memory, pipeline post)."
    ingested: 2026-04-17
  - id: 2026-04-17-directive-open-models-gpt-oss-push
    type: directive
    file: raw/notes/2026-04-17-directive-open-models-gpt-oss-push.md
    title: "Operator directive — 2026-04-17 — 'Isn't there a fact that the open models are now competing? About gpt-oss?' + continue (verbatim)"
    description: "Verbatim operator follow-on directive the same day: pushes back on the AirLLM synthesis positioning disk-offload too narrowly as 'batch tier only', names gpt-oss (OpenAI's Apache-2.0 open-weight MoE release, 20b + 120b) as the watershed not yet addressed, and orders 'continue' — don't pause, expand the ingestion. The note enumerates the required corrections: a dedicated gpt-oss source-synthesis, a landscape-level 'Open Models Now Compete' reframe (DeepSeek V3/R1, Qwen3, Llama 4, Mistral, gpt-oss, Hermes), the MoE-vs-dense latency-math correction for the AirLLM table (stream only the ACTIVE experts, not the full weight set), and the strategic inversion that gpt-oss-120b's ~5B active params per token may make AirLLM disk-offload interactive-viable rather than batch-only. 6-step action plan ending in pipeline post."
    ingested: 2026-04-17
  - id: 2026-04-17-directive-evaluation-framework-for-models
    type: directive
    file: raw/notes/2026-04-17-directive-evaluation-framework-for-models.md
    title: "Operator directive — 2026-04-17 — Model-evaluation framework + Qwopus v3: 'At some point I dont know here to look and what to expect of what I see' (verbatim)"
    description: "Verbatim operator directive the same day: pastes three Qwopus sources (the decrypt.co potato-PC article, the Jackrong/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled model card, and the Qwopus3.5-27B-v3-GGUF page) and then states the meta-problem: 'At some point I dont know here to look and what to expect of what I see'. The note correctly identifies the second half as the load-bearing gap — the operator is lost in the flood of open-model announcements and each ingestion (AirLLM, gpt-oss, Qwopus) has been ad-hoc. It specifies the required wiki artifact: a reusable reference guide codifying where to look (authoritative sources, not marketing), what to extract in standard order (size, active params, license, quantization, context, benchmarks, agentic features, deployment maturity), what to be suspicious of (red flags, aspirational claims, latency-math traps), how to slot a candidate into the routing table, and when to ignore vs integrate. 5-step action plan: fetch the three sources, verify/update the Qwopus synthesis, build the evaluation framework page, update Model — Local AI to point at it, pipeline post."
    ingested: 2026-04-17
tags:
  - operator-directive
  - sacrosanct
  - verbatim
  - airllm
  - nvme
  - disk-offload
  - gpt-oss
  - open-weight
  - moe
  - qwopus
  - evaluation-framework
  - open-model-landscape
  - provenance-restoration
  - source-synthesis
relationships:
  - verb: DERIVED FROM
    targets:
      - "[[src-airllm-layer-wise-inference-nvme-ssd-offload|Synthesis — AirLLM: Layer-Wise Inference with NVMe SSD Offload]]"
      - "[[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)]]"
      - "[[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Synthesis — Qwopus — Claude Opus 4.6 Reasoning Distilled into Local Qwen 27B]]"
      - "[[open-model-evaluation-framework|Open-Model Evaluation Framework — How to Look at a New Model Announcement]]"
  - verb: FEEDS INTO
    targets:
      - "[[model-local-ai|Model — Local AI ($0 Target)]]"
      - "[[local-llm-quantization|Local LLM Quantization]]"
  - verb: RELATES TO
    targets:
      - "[[src-2026-04-17-directive-unsloth-lora-feasibility|Synthesis — Operator Directive (2026-04-17): Unsloth + LoRA Feasibility]]"
      - "[[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Are Aspirational Until Infrastructure Verifies Them]]"
---

# Synthesis — Operator Directive (2026-04-17): The Open-Model Ingestion Triad

## Summary

This synthesis covers the **three verbatim operator directive notes of 2026-04-17** that jointly commissioned the hub's entire open-model ingestion arc — the same-day sibling of the already-synthesized Unsloth/LoRA-feasibility directive ([[src-2026-04-17-directive-unsloth-lora-feasibility|Unsloth directive synthesis]]). Read together they form one progression: **(1)** the operator pastes AirLLM (lyogavin/airllm + the datasharepro.in review), records that **19 GB VRAM is now actual hardware** (previously only planned), and asks the emergent question of whether the $0 local-inference path should use **NVMe SSD space** instead of VRAM-bound models; **(2)** later the same day the operator pushes back that the AirLLM framing was too narrow ("batch tier only"), names **gpt-oss** — OpenAI's Apache-2.0 open-weight MoE release — as the watershed that proves "the open models are now competing," and orders the MoE-aware latency math corrected (stream only the *active* experts per token, not the full weight set, which may make disk-offload interactive-viable rather than batch-only); **(3)** and the capstone is the meta-question — pasting three Qwopus sources and admitting *"At some point I dont know here to look and what to expect of what I see"* — which the note correctly diagnoses as a **framework gap, not an ingestion request**: after AirLLM, gpt-oss, and Qwopus were each handled ad-hoc, the operator asked for a stable, reusable evaluation framework so future model announcements are "not individually exhausting." All three directives' deliverables materialized the same day and are verified on disk: the [[src-airllm-layer-wise-inference-nvme-ssd-offload|AirLLM synthesis]] (with its "MoE Changes the Math — gpt-oss Correction" section that inverts the batch-only verdict: gpt-oss-120b at ~2.5–3 GB of active weights streams at 0.35–0.5 s/tok, agent-viable), the [[src-gpt-oss-openai-open-weight-moe|gpt-oss synthesis]], the updated [[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Qwopus synthesis]] (created 2026-04-15, updated 2026-12-18), the [[open-model-evaluation-framework|Open-Model Evaluation Framework]] spine reference (created 2026-04-17 — the 5-stage Identify → Size & Fit → Capability → Deployment → Slot checklist with the authoritative-source trust order and Principle-4 red-flag mapping), and the four "NEW 2026-04-17" sections in [[model-local-ai|Model — Local AI ($0 Target)]]: Fine-Tuning as a $0-Target Tier, How to Evaluate a New Model Announcement, Open-Model Landscape — 2025-2026 Competitive Parity, and Disk-Offload as a New Routing Tier — AirLLM. The three directive notes, however, existed in `raw/notes/` with **no matching `wiki/sources/src-*` page and no `file:` reference anywhere in `wiki/`** — verified by vault-wide grep before writing — so, exactly as with the Unsloth directive sibling, this synthesis restores the origin-provenance chain for the arc's three commissioning questions. The raw notes are L0-sacrosanct: their `status: in-progress` fields are not amended here.

## Reference Card

> [!info] The triad at a glance
>
> | # | Raw file | Core ask | Deliverable (verified on disk) |
> |---|---|---|---|
> | 1 | `raw/notes/2026-04-17-directive-airllm-ingest-nvme-question.md` (33 lines) | "I wonder if the best solution is not to use my nvme ssd space!?" — 19 GB VRAM now actual; can disk-offload carry the $0 target? | [[src-airllm-layer-wise-inference-nvme-ssd-offload\|AirLLM synthesis]] — NVMe capacity + read bandwidth, not VRAM, bound the effective model size |
> | 2 | `raw/notes/2026-04-17-directive-open-models-gpt-oss-push.md` (35 lines) | "isn't there a fact that the open models are now competing? about gpt-oss?" + "continue" | [[src-gpt-oss-openai-open-weight-moe\|gpt-oss synthesis]] + the MoE latency-math correction inside the AirLLM synthesis + the "Open-Model Landscape" section in [[model-local-ai\|Model — Local AI]] |
> | 3 | `raw/notes/2026-04-17-directive-evaluation-framework-for-models.md` (41 lines) | "At some point I dont know here to look and what to expect of what I see" — build the stable framework | [[open-model-evaluation-framework\|Open-Model Evaluation Framework]] (spine reference, created 2026-04-17) + "How to Evaluate a New Model Announcement" section in [[model-local-ai\|Model — Local AI]] |

## Key Insights

> [!tip] Directive #3 is the load-bearing one — it converted three ingestions into a reusable framework
> The note's own analysis is exact: "The second half of the message is a framework gap, not just an ingestion request." Pasting the Qwopus sources was the vehicle; the payload was the admission that per-model ad-hoc synthesis does not scale ("each time with ad-hoc synthesis"). The specified artifact — where to look, what to extract in standard order, what to be suspicious of, how to slot into the routing table, when to ignore vs integrate — maps one-to-one onto the framework page that shipped the same day: the authoritative-source trust order (arXiv/model card → GitHub README → HF card → official blog → tech journalism → social, with "do NOT trust specific numbers" on the last tier), the red-flag columns per field (anonymous-only creators, >12-month-stale releases, undisclosed base models), and the ~20-minute-per-candidate decision budget. The operator's exhaustion was treated as a systems problem, and the fix was made durable as a spine reference rather than another synthesis.

> [!info] Directive #2's correction was arithmetic, not opinion — and it inverted a verdict
> The gpt-oss push identified a concrete math error before it was a landscape argument: the AirLLM latency derivation ("40 GB ÷ 7 GB/s = 5.7 s/tok") assumes **dense** models where every weight participates per token. MoE routing activates only a subset — so an MoE-aware offload engine streams the *active experts* only. The AirLLM synthesis now carries a dedicated warning section ("MoE Changes the Math — gpt-oss Correction (NEW)") with the corrected table: gpt-oss-120b (117B total, 5.1B active, MXFP4) moves from "overnight batch only" to ~2–3 tok/s, "agent-viable, tool-augmented workflows." The directive's strategic framing ("if a 120B MoE with 5B active ≈ same effective bandwidth as a 5B dense stream … the question has a real answer worth making explicit") is precisely what the correction landed as. This is the hub's declaration → fetch → verify → correct loop working as designed: the operator's push-back was a Principle-4 check applied to the hub's own synthesis.

> [!success] The NVMe question had a real answer because AirLLM's whole value proposition IS disk-offload
> Directive #1 asked whether to use NVMe SSD space for models; the note observed "AirLLM is exactly a library about this — layer-by-layer streaming of model weights from disk so 70B+ models run on low-VRAM GPUs," so the question was decision-shaped, not speculative. The delivered answer re-frames the hardware hierarchy: effective model size is bounded by **NVMe capacity and read bandwidth, not VRAM**, and the next upgrade that matters for the $0 target is a fast NVMe drive with room for layer shards plus the HF cache — not more VRAM. The 19-GB-VRAM-is-now-actual fact (flagged for the `project_hardware_upgrade` memory update) anchors every downstream latency table.

> [!warning] Same provenance gap as the Unsloth sibling — now closed for all four 2026-04-17 directives
> Each of the three raw notes carries `status: in-progress` and was never updated after its deliverables landed; none had a `file:` reference anywhere in `wiki/` outside the logs (vault-wide grep verified 2026-12-20). The fourth directive of the day — Unsloth + LoRA feasibility — already received its provenance-restoration synthesis earlier the same day ([[src-2026-04-17-directive-unsloth-lora-feasibility|Unsloth directive synthesis]]). With this page, the full commissioning chain of the 2026-04-17 open-model arc (Unsloth, AirLLM, gpt-oss, evaluation framework) is restored to the sources layer. Per the L0-sacrosanct convention the raw files are not amended.

## Relationships

- DERIVED FROM: [[src-airllm-layer-wise-inference-nvme-ssd-offload|Synthesis — AirLLM: Layer-Wise Inference with NVMe SSD Offload]] — deliverable of directive #1, subsequently amended by directive #2's MoE-math correction (both now live in the same page).
- DERIVED FROM: [[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)]] — deliverable of directive #2's dedicated-synthesis requirement.
- DERIVED FROM: [[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Synthesis — Qwopus — Claude Opus 4.6 Reasoning Distilled into Local Qwen 27B]] — the three pasted sources of directive #3; synthesis verified/updated per its action plan step 2.
- DERIVED FROM: [[open-model-evaluation-framework|Open-Model Evaluation Framework — How to Look at a New Model Announcement]] — deliverable of directive #3, the "more important gap"; the framework's three worked examples are exactly the triad's subjects (gpt-oss, AirLLM, Qwopus).
- FEEDS INTO: [[model-local-ai|Model — Local AI ($0 Target)]] — all four "NEW 2026-04-17" sections (fine-tuning tier, evaluation process, open-model competitive parity, disk-offload routing tier) descend from these directives; the page now points at the framework as the bookmark-able artifact.
- FEEDS INTO: [[local-llm-quantization|Local LLM Quantization]] — the VRAM/NVMe/active-params math the directives forced is the quantitative substrate of the quantization domain page.
- RELATES TO: [[src-2026-04-17-directive-unsloth-lora-feasibility|Synthesis — Operator Directive (2026-04-17): Unsloth + LoRA Feasibility]] — the same-day fourth directive of the arc; together the two syntheses cover the full 2026-04-17 commissioning chain.
- RELATES TO: [[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Are Aspirational Until Infrastructure Verifies Them]] — directive #2 is this principle applied to the hub's own output (the "batch-only" verdict was a declaration until the MoE math verified otherwise); the framework page operationalizes it as its red-flag mapping.

## Provenance

- Raw sources: `raw/notes/2026-04-17-directive-airllm-ingest-nvme-question.md` (33 lines), `raw/notes/2026-04-17-directive-open-models-gpt-oss-push.md` (35 lines), `raw/notes/2026-04-17-directive-evaluation-framework-for-models.md` (41 lines) — all three read in full (`wc -l` verified before reading).
- Deliverable verification (all confirmed on disk 2026-12-20): AirLLM synthesis contains the "MoE Changes the Math — gpt-oss Correction (NEW)" section; gpt-oss synthesis created/updated 2026-04-17; Qwopus synthesis updated 2026-12-18; framework page created 2026-04-17 with the 5-stage flow; `model-local-ai.md` carries the four NEW 2026-04-17 sections.
- Synthesized 2026-12-20 by the unattended research-agent run. The three notes had no matching `wiki/sources/src-*` page and no `file:` reference anywhere in `wiki/` — verified by vault-wide grep before writing.
- No maturity promotion performed; source-synthesis only, per the research-agent's no-auto-promote rule.

## Backlinks

[[src-airllm-layer-wise-inference-nvme-ssd-offload|Synthesis — AirLLM: Layer-Wise Inference with NVMe SSD Offload]]
[[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss: OpenAI's Apache-2.0 Open-Weight MoE Models (20b + 120b)]]
[[src-qwopus-claude-opus-reasoning-distilled-qwen-27b|Synthesis — Qwopus — Claude Opus 4.6 Reasoning Distilled into Local Qwen 27B]]
[[open-model-evaluation-framework|Open-Model Evaluation Framework — How to Look at a New Model Announcement]]
[[model-local-ai|Model — Local AI ($0 Target)]]
[[local-llm-quantization|Local LLM Quantization]]
[[Synthesis — Operator Directive (2026-04-17): Unsloth + LoRA Feasibility]]
[[declarations-are-aspirational-until-infrastructure-verifies-them|Principle 4 — Declarations Are Aspirational Until Infrastructure Verifies Them]]
