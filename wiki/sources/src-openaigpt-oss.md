---
title: "Synthesis — openai/gpt-oss (OpenAI open-weight models): Apache-2.0 reasoning MoEs, native MXFP4, harmony format, trained-in browser/python tools"
aliases:
  - "Synthesis — gpt-oss"
  - "gpt-oss-120b & gpt-oss-20b"
  - "gpt-oss README synthesis"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-26
updated: 2026-12-28
last_reviewed: 2026-12-28
sources:
  - id: github-openai-gpt-oss
    type: documentation
    url: https://github.com/openai/gpt-oss
    file: raw/articles/openaigpt-oss.md
    title: "openai/gpt-oss — GitHub README + awesome-gpt-oss.md (deep fetch: 1 key file beyond README)"
    ingested: 2026-04-17
    description: "OpenAI's open-weight model series repo: gpt-oss-120b (117B total / 5.1B active) and gpt-oss-20b (21B total / 3.6B active), Apache 2.0, trained with MXFP4 MoE quantization, harmony chat format, configurable reasoning effort, full chain-of-thought access, reference PyTorch/Triton/Metal implementations, browser + python + apply_patch tools, and an ecosystem list of local/server/cloud inference partners."
  - id: gpt-oss-model-card
    type: paper
    url: https://arxiv.org/abs/2508.10925
    description: "gpt-oss-120b & gpt-oss-20b Model Card (OpenAI, 2025) — cited in the repo's BibTeX block. Abstract fetched online 2026-12-28 (arxiv.org/abs/2508.10925): the models 'use an efficient mixture-of-expert transformer architecture and are trained using large-scale distillation and reinforcement learning', optimized for agentic capabilities (deep-research browsing, python tool use, developer-provided functions) via a rendered chat format; weights, inference implementations, tool environments, and tokenizers released under Apache 2.0."
tags: [gpt-oss, openai, open-weights, mxfp4, quantization, moe, reasoning, chain-of-thought, harmony-format, agentic, function-calling, tool-use, apache-2.0, fine-tuning, vllm, ollama, local-inference, h100, model-catalog]
relationships:
  - verb: RELATES TO
    targets:
      - "[[local-llm-quantization|Local LLM quantization]]"
      - "[[reference-local-model-routing-catalog|Local Model Routing Catalog (task × hardware tier)]]"
      - "[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]"
  - verb: BUILDS ON
    targets:
      - "[[src-quantization-280gb-model-on-laptop-outliers-as-central-villain-and-five-algorithms|Synthesis — Quantization: outliers as central villain · 5 algorithms]]"
---

# Synthesis — openai/gpt-oss

## Summary

OpenAI's gpt-oss series (gpt-oss-120b: 117B total / 5.1B active; gpt-oss-20b:
21B total / 3.6B active) are Apache-2.0 open-weight MoE reasoning models
post-trained natively in MXFP4, so the 120b fits one 80GB GPU and the 20b runs
in 16GB. They require OpenAI's harmony chat format, expose configurable
reasoning effort and full chain-of-thought, ship reference PyTorch/Triton/Metal
implementations plus browser, python, and apply_patch tools trained into the
models, and have a broad local/server/cloud serving ecosystem (vLLM, Ollama,
LM Studio, llama.cpp, Groq, Cloudflare, NVIDIA, AMD, AWS, Unsloth fine-tuning).

## Key Insights

- **Quantization-aware shipping**: all evals were run at the MXFP4 format the models are distributed in — quantization is the reference artifact, not a post-hoc compression.
- **Harmony is a hard contract**: using any other chat format "will not work correctly"; stop tokens and structured parsing are first-class requirements, not conveniences.
- **Tools are trained-in, not bolted-on**: browser/python/apply_patch references exist because the models were trained on them; the scroll-window browser bounds context by design.
- **Sparse activation = cheap serving**: 5.1B/3.6B active params are what make single-GPU and 16GB deployment possible despite 117B/21B totals.
- **Open license + fine-tunability** position gpt-oss as a customization base, corroborated by Unsloth's gpt-oss fine-tune/GRPO notebooks.

> Transcript-style primary documentation: this is a faithful synthesis of the
> GitHub README captured in `raw/articles/openaigpt-oss.md` (plus its deep-fetched
> `awesome-gpt-oss.md` companion). All claims below come from that capture; the
> arXiv model card (2508.10925) is cited by the repo but was not fetched.

## What gpt-oss is

OpenAI's open-weight series — two MoE models designed for "powerful reasoning,
agentic tasks, and versatile developer use cases":

| Model | Params | Active params | Target hardware / use |
|---|---|---|---|
| `gpt-oss-120b` | 117B total | 5.1B active | Production, general purpose, high reasoning; fits a **single 80GB GPU** (H100, AMD MI300X) |
| `gpt-oss-20b` | 21B total | 3.6B active | Lower latency; local or specialized use cases; runs within **16GB memory** |

Both were post-trained **with** MXFP4 quantization of the MoE weights (not
quantized after the fact), and *all published evals were performed at the same
MXFP4 quantization* — the quantized weights are the reference artifact, not a
compressed approximation. License is permissive **Apache 2.0** (no copyleft, no
patent risk) explicitly positioned for experimentation, customization, and
commercial deployment.

## Headline capabilities

- **Configurable reasoning effort** (low / medium / high) to trade quality against latency.
- **Full chain-of-thought access** — complete reasoning transcripts are exposed for debugging and trust; OpenAI explicitly notes CoT is *not* intended to be shown to end users.
- **Fine-tunable** end-to-end for specific use cases.
- **Agentic-native**: function calling, web browsing, Python code execution, and Structured Outputs were trained in, with reference tool implementations shipped in the repo.
- **MXFP4 precision format** for the MoE linear-projection weights; all other tensors BF16; recommended activation precision and sampling are BF16 with `temperature=1.0`, `top_p=1.0`.

## MXFP4 storage details (repo-level specifics)

The MoE tensors are stored in two parts:

- `tensor.blocks` — the actual fp4 values, **two values packed per `uint8`**.
- `tensor.scales` — block scales, computed over the last dimension for all MXFP4 tensors (the OCP microscaling MX format).

This is the same block-scaled quantization family discussed on
[[local-llm-quantization|Local LLM quantization]] (per-group scaling as the
outlier-handling mechanism); gpt-oss is notable as a frontier-lab model shipped
*natively* in that format rather than post-hoc quantized.

## Harmony format — mandatory, not optional

Both models "should only be used with" the **harmony response format**; they
"will not work correctly" otherwise. OpenAI ships an `openai-harmony` package
that: renders conversations (system/developer/user/assistant roles) into
prefill tokens; exposes harmony stop tokens so completions never swallow
structural markers; and parses completion token IDs back into structured
entries (assistant messages, tool calls, etc.). The offline vLLM example in the
README is effectively a three-step contract: render prefill with harmony →
generate with `stop_token_ids` passed to the sampler → parse tokens back into
structured messages. Transformers' chat template applies harmony automatically;
direct `model.generate` requires manual formatting.

## Serving and local-run matrix

The repo documents first-party reference paths plus a broad partner ecosystem:

- **Transformers** — pipeline-based; harmony applied via chat template.
- **vLLM** — OpenAI-compatible server (`vllm serve openai/gpt-oss-20b`); a dedicated gpt-oss wheel index exists.
- **Ollama / LM Studio** — consumer-hardware path (`ollama run gpt-oss:20b|120b`, `lms get openai/gpt-oss-…`).
- **Reference implementations** (explicitly educational, not production): PyTorch (upcast to BF16, needs ≥4×H100 for the 120b due to lack of optimization, tensor-parallel MoE included), **Triton** (optimized MoE kernel with MXFP4 support + attention memory optimizations; single 80GB GPU for the 120b), and **Metal** for Apple Silicon (weights must be converted from SafeTensors or downloaded pre-converted).
- **Partner list** (from `awesome-gpt-oss.md`): NVIDIA TensorRT-LLM (1.5M tokens/s on GB200 NVL72 claim), Groq (incl. built-in web search + code execution on GroqCloud), Cloudflare Workers AI, AMD (MI300X, Ryzen AI, Radeon), AWS, llama.cpp, Unsloth GGUFs, TVM, Google Colab.

## Tools trained into the models

The repo ships reference implementations of the tools the models were trained on; both carry explicit "not for production" warnings:

- **Browser** (`search` / `open` / `find` methods): exposes a *scrollable window* of page text (e.g. first 50 lines, then scroll +20) to bound context; the model was trained to cite from it. Requests are cached so the model can revisit page regions without reloads — hence "create a new browser instance for every request". Backends: `ExaBackend`, `YouComBackend`.
- **Python**: stateless reference Docker container implementation overriding the stateful tool description used in training; README warns the permissive container "could be problematic in cases like prompt injections" and says to implement your own restrictions in production.
- **apply_patch**: create/update/delete local files (exposed as an opt-in flag in the terminal chat client).

Tool wiring pattern (harmony-specific): tool definitions go into the *system*
message via `SystemContent.with_tools()` / `.with_browser_tool()` /
`.with_python()`; inference output is parsed and, when
`last_message.recipient` starts with the tool name, the tool is executed and
its result appended to the conversation for another inference pass.

## Client integration notes

- Terminal chat client (`gpt_oss.chat`) with flags for reasoning effort, browser, python, apply_patch, developer message, max context, raw (unrendered harmony) mode, and backend selection (triton/torch/vllm).
- An example **Responses API** server (`gpt_oss.responses_api.serve`) — partial but "compatible with most basic use cases" — selectable across triton/metal/ollama/vllm/transformers backends.
- **Codex** works as a client via any chat-completions-compatible local server (example config points Codex at Ollama's `localhost:11434/v1` with `disable_response_storage = true` and `show_reasoning_content = true`).

## Fine-tuning / RL ecosystem

The `awesome-gpt-oss.md` companion lists training paths: Hugging Face TRL recipes, LlamaFactory best-practice docs, and Unsloth guides (run + fine-tune + GRPO RL + long-context "flex attention" for gpt-oss). The repo itself includes an OpenAI notebook on reinforcement fine-tuning (auto-solving 2048). Unsloth's README (separately captured) confirms gpt-oss-20b fine-tuning notebooks at "2× faster, 70% less memory" and GRPO at "80% less memory" — a useful cross-source corroboration that the 20b is genuinely consumer-trainable.

## Contribution posture

Reference implementations are "a starting point and inspiration"; outside bug
fixes OpenAI does not intend to accept new feature contributions. Downstream
implementations (e.g. new tools) are directed to the community
`awesome-gpt-oss.md` list instead.

## Why this matters for this vault

1. **Model catalog input**: gpt-oss is a canonical Apache-2.0, single-80GB-GPU
   reasoning model and a sub-16GB local option; relevant entries for
   [[reference-local-model-routing-catalog|Local Model Routing Catalog]] and
   the sovereign-os profile discussion (neither currently lists it as a
   synthesis source).
2. **Quantization evidence**: native MXFP4 MoE post-training + evals-at-format
   is a data point for [[local-llm-quantization|Local LLM quantization]] —
   quantization-aware training as a shipping strategy, connecting to the
   per-group scaling / outlier-handling mechanisms in
   [[src-quantization-280gb-model-on-laptop-outliers-as-central-villain-and-five-algorithms|the quantization synthesis]].
3. **Harness relevance**: the harmony format, recipient-routed tool calls, and
   scroll-window browser tool are concrete examples of harness design choices
   (representation, tool contracts, context bounding) discussed across the
   harness-engineering sources.

## Relationships

- RELATES TO: [[local-llm-quantization|Local LLM quantization]]
- RELATES TO: [[reference-local-model-routing-catalog|Local Model Routing Catalog (task × hardware tier)]]
- RELATES TO: [[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
- RELATES TO: [[custom-tailored-senior-engineer-tier-model-group-with-recreated-intelligence-layer-research-synthesis|Custom-Tailored Senior-Engineer-Tier Model Group — Research Synthesis]] (gpt-oss is a cited open-weight MoE base candidate; the model card's distillation-training provenance is the architecture-precedent fact that base selection rests on)
- RELATES TO: [[anti-vendor-lock-in-is-an-empirical-claim-when-every-stack-layer-has-paper-evidence|Anti-Vendor-Lock-In Is an Empirical Claim]] (Apache-2.0 weights + inference implementations + tool environments + tokenizers is an open-weight-base substitutability data point)
- BUILDS ON: [[src-quantization-280gb-model-on-laptop-outliers-as-central-villain-and-five-algorithms|Synthesis — Quantization: outliers as central villain · 5 algorithms]] (MXFP4 block-scaled MoE weights are an instance of the per-group scaling mechanism family)

## Backlinks

[[Local LLM quantization]]
[[reference-local-model-routing-catalog|Local Model Routing Catalog (task × hardware tier)]]
[[reference-sovereign-os-current-model-profile-2026-12|Sovereign-OS current models & active profile (2026-12)]]
[[Custom-Tailored Senior-Engineer-Tier Model Group — Research Synthesis]]
[[Anti-Vendor-Lock-In Is an Empirical Claim]]
[[Synthesis — Quantization: outliers as central villain · 5 algorithms]]
