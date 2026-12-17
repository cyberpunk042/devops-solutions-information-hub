---
title: "User Directive — 2026-04-22 — Ingest Kimi K2.6 + Hardware Update"
type: source-synthesis
domain: directives
status: synthesized
confidence: high
maturity: seed
created: 2026-04-22
updated: 2026-12-14
sources:
  - id: 2026-04-22-directive-kimi-k2-6-ingest
    type: note
    url: "file://raw/notes/2026-04-22-directive-kimi-k2-6-ingest.md"
    ingested: 2026-04-22
tags:
  - kimi
  - moonshot
  - hardware
  - swap
  - raid-nvme
  - verbatim
---

# Synthesis: User Directive — 2026-04-22 — Ingest Kimi K2.6 + Hardware Update

## Summary

On 2026-04-22, the operator issued a directive to research and ingest the Kimi K2.6 model from Moonshot AI, along with a hardware profile update that would enable local deployment with disk-offload. The directive notes emerging evidence that Kimi K2.6 may surpass Opus 4.6 and 5.4 in capability while remaining ~1/20th the cost, and that a hardware upgrade to 64 GB RAM plus RAID 0 NVMe SSDs (with ≥64 GB swap) will make local inference feasible in the near term.

## Source Reference

> [!info] Source card
>
> | Field | Value |
> |-------|-------|
> | **Title** | Ingest Kimi K2.6 + Hardware Update |
> | **Date** | 2026-04-22 |
> | **Type** | User directive note |
> | **File** | `raw/notes/2026-04-22-directive-kimi-k2-6-ingest.md` |
> | **Ingested** | 2026-12-14 |

## Verbatim

> I also hear about this KIMI thing that would even highly beat Opus 4.7 and 5.4 now...
> Lets do our research properly
>
> Soon I will be at 64RAM (1 day) and we can have at least the same amount as swap on my RAID 0 NVME ssds
>
> but yea continue

## Context

This directive appears in a sequence of 2026-04-22 operator directives focused on expanding the model roster and upgrading the workstation's AI stack. It follows earlier directives establishing ingestion methodology, relevance criteria, and continuous evolution loops.

The hardware upgrade (64 GB RAM + RAID 0 NVMe SSDs with ≥64 GB swap) positions the workstation to run large MoE models via disk-offload techniques (similar to AirLLM's layer-wise inference) once weights are available. This transforms Kimi K2.6 from a cloud-only candidate into a plausible local inference target within a 1-day horizon.

## Actions Taken This Session

1. **WebSearch × 4** — Benchmarks, architecture, GGUF availability, OpenRouter pricing
2. **WebFetch × 4** — Moonshot K2.6 blog, Unsloth GGUF page, OpenRouter K2.6 page, The Decoder article
3. **Synthesis** — Kimi K2.6 is a real, Opus-class agentic competitor at ~1/20th cost; MIT-licensed; open weights via Unsloth/ubergarm GGUF quants (340 GB Q2 → 2.05 TB BF16)
4. **Deployment path** — Primary via OpenRouter ($0.80/$3.50 per M tokens) today; local via KTransformers disk-offload on NVMe/swap once 64 GB RAM arrives
5. **Wiki capture** — `wiki/sources/src-kimi-k2-6-moonshot-agent-swarm.md` + Model—Local AI + 2026 Consumer-Hardware AI Stack + Second-Brain Custom Model Strategy updates

## Principles Applied

- **Principle 1 — Infrastructure > Instructions**: Kimi is captured in the wiki as a source synthesis, not as a chat response — future sessions inherit it through structured context
- **Principle 4 — Declarations Aspirational Until Verified**: "K2.6 beats Opus 4.6" is a vendor claim cross-validated by The Decoder and BuildFastWithAI, but independent production verification on operator workloads is PENDING. Captured as a growing-maturity synthesis with evidence trail
- **Memory rule — verbatim logging**: User's exact words preserved before any action; memory file added if not present

## Identified Source

- **OpenRouter**: https://openrouter.ai/models/moonshotai/kimi-k2-6
- **Moonshot K2.6 blog**: https://moonshot.ai/blog/kimi-k2-6
- **Unsloth GGUF**: https://huggingface.co/unsloth/Kimi-K2-6-32B-Instruct-GGUF
- **The Decoder article**: https://thedecoder.tech/moonshot-kimi-k2-6-beats-claude-opus-4-6-in-new-benchmarks

## Key Insights

- **Competitive capability at low cost**: Kimi K2.6 delivers Opus-class agentic coding performance at roughly 1/20th the price of frontier models like Claude Opus 4.7
- **Open-source nature**: Unlike most closed frontier models, Kimi K2.6 is open-weight, enabling quantization and local deployment without recurring cloud fees
- **Hardware readiness**: The upcoming 64 GB RAM + RAID 0 NVMe setup with ≥64 GB swap makes local inference via disk-offload feasible within days
- **Deployment timing**: Cloud via OpenRouter available today; local via KTransformers feasible once hardware arrives

## Relationships

| Related Page | Relationship |
|--------------|--------------|
| [[src-airllm-layer-wise-inference-nvme-ssd-offload|AirLLM]] | Same disk-offload paradigm, pre-dates K2.6, model-agnostic |
| [[aicp|AICP]] | Model acquisition strategy within AICP budget |
| [[model-local-ai|Model — Local AI]] | Kimi K2.6 as a candidate for the $0 local inference target |
| [[second-brain-custom-model-strategy|Second-Brain Custom Model Strategy]] | K2.6 via OpenRouter potentially obsoletes custom training candidates |
| [[open-model-evaluation-framework|Open-Model Evaluation Framework]] | The 5-stage decision process applied here |

## See Also

- [[src-airllm-layer-wise-inference-nvme-ssd-offload|AirLLM]] — Same disk-offload paradigm, pre-dates K2.6, model-agnostic
- [[aicp]] — Model acquisition strategy within AICP budget
- [[model-local-ai]] — Kimi K2.6 as a candidate for the $0 local inference target
- [[second-brain-custom-model-strategy]] — K2.6 via OpenRouter potentially obsoletes custom training candidates

---

<!-- project: path:/home/jfortin/devops-solutions-information-hub -->

## Backlinks

[[src-airllm-layer-wise-inference-nvme-ssd-offload|AirLLM]]
[[aicp]]
[[model-local-ai|Model — Local AI]]
[[second-brain-custom-model-strategy|Second-Brain Custom Model Strategy]]
[[open-model-evaluation-framework|Open-Model Evaluation Framework]]
