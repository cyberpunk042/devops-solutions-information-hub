---
title: "Source — Unsloth (AI Model Training & Inference)"
type: source-synthesis
domain: ai-models
status: synthesized
confidence: high
maturity: seed
created: 2026-04-17
updated: 2026-04-17
sources:
  - id: github-unslothai-unsloth-2026
    type: documentation
    url: https://github.com/unslothai/unsloth
    author: Daniel Han, Michael Han and Unsloth team
    outlet: GitHub
tags:
  - local-ai
  - llm-training
  - llm-inference
  - fine-tuning
  - rl
  - gpu-optimization
  - web-ui
---

# Source — Unsloth (AI Model Training & Inference)

## Summary

A unified local interface for running and training AI models on Windows, Linux, macOS (including WSL), with both a web-based Studio UI and a code-based Core library. Unsloth enables 2x faster training with up to 70% less VRAM via custom Triton kernels and mathematical optimizations, supporting 500+ models including Llama, Mistral, Qwen, Gemma, Phi, gpt-oss, and embedding models. Two installation paths: Unsloth Studio (web UI) and Unsloth Core (code-based, for programmatic use).

## Key Insights

1. **Dual installation paths serve different use cases.** Unsloth Studio is a web UI for interactive model management, chat, and data recipe generation (PDF/CSV/DOCX ingestion, visual-node workflows). Unsloth Core is the Python library for programmatic fine-tuning and RL, installed via `uv` or `pip`. Users can switch between both; Studio runs on top of Core.

2. **Platform coverage is broad but incomplete.** Studio supports Windows, Linux, WSL, and macOS for chat and Data Recipes. Training support requires NVIDIA GPUs (RTX 30/40/50, Blackwell, DGX Spark); macOS training is MLXcoming; AMD/Intel support currently requires Unsloth Core only (Studio support "out soon"). Multi-GPU is available now, with a major upgrade pending.

3. **The 500K context milestone is achievable on consumer hardware.** A 20B model with >500K context is possible on an 80GB GPU thanks to padding-free + packing kernels and RoPE & MLP Triton optimizations. This makes long-context training more accessible than before.

4. **FP8 and Vision RL are available on consumer GPUs.** FP8 reinforcement learning and VLM GRPO (Vision RL) extend Unsloth's training reach beyond text-only workloads to multimodal models, narrowing the gap between consumer hardware and specialized training setups.

5. **Data Recipes provide no-code dataset creation.** Users can generate training datasets from documents (PDF, CSV, DOCX) via visual-node workflows with sampling, LLM generation, and post-processing. This lowers the barrier for creating domain-specific training data without manual annotation.

6. **The ecosystem actively integrates with new models.** Unsloth works directly with teams behind gpt-oss, Qwen3, Llama 4, Mistral, Gemma, and Phi-4, fixing bugs that improve model accuracy. This ensures timely support for new frontier models.

## Deep Analysis

### Inference Features

- **Model Management**: Search, download, and run models in GGUF, LoRA adapters, and safetensors formats.
- **Export Capabilities**: Save or export models to GGUF, 16-bit safetensors, and other formats.
- **Tool Calling**: Self-healing tool calling and web search integration.
- **Code Execution**: LLMs can test code in Claude artifacts and sandbox environments.
- **Auto-tuning**: Parameters are auto-tuned and chat templates are customizable.

### Training Features

- **Speed & Memory**: 500+ models train up to 2x faster with 70% less VRAM, with no accuracy loss. Custom Triton kernels and mathematical optimizations achieve this.
- **Data Recipes**: Auto-create datasets from PDF, CSV, DOCX, edit data in a visual-node workflow.
- **Reinforcement Learning**: Most efficient RL library (80% less VRAM for GRPO, FP8, etc.).
- **Full Fine-tuning Support**: Full fine-tuning, RL, pretraining, 4-bit, 16-bit, and FP8.
- **Observability**: Live monitoring of training, loss tracking, GPU usage, and customizable graphs.
- **Multi-GPU**: Available now, with major upgrades coming soon.

### Installation Methods

#### Unsloth Studio (web UI)

**macOS, Linux, WSL:**
```bash
curl -fsSL https://unsloth.ai/install.sh | sh
```

**Windows:**
```powershell
irm https://unsloth.ai/install.ps1 | iex
```

**Launch:**
```bash
unsloth studio -H 0.0.0.0 -p 8888
```

**Docker:**
```bash
docker run -d -e JUPYTER_PASSWORD="mypassword" \
  -p 8888:8888 -p 8000:8000 -p 2222:22 \
  -v $(pwd)/work:/workspace/work \
  --gpus all \
  unsloth/unsloth
```

**Update:** Re-run install commands or `unsloth studio update` (not on Windows).

**Developer Nightly:**
```bash
git clone https://github.com/unslothai/unsloth
cd unsloth
git checkout nightly
./install.sh --local
unsloth studio -H 0.0.0.0 -p 8888
```

**Uninstall:** Delete the install folder (`~/.unsloth/studio` on Mac/Linux/WSL, `%USERPROFILE%\.unsloth\studio` on Windows).

#### Unsloth Core (code-based)

**Linux, WSL:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv unsloth_env --python 3.13
source unsloth_env/bin/activate
uv pip install unsloth --torch-backend=auto
```

**Windows:**
```powershell
winget install -e --id Python.Python.3.13
winget install --id=astral-sh.uv  -e
uv venv unsloth_env --python 3.13
.\unsloth_env\Scripts\activate
uv pip install unsloth --torch-backend=auto
```

**AMD, Intel:** `uv pip install unsloth --torch-backend=auto`. Guides available for Blackwell and DGX Spark.

### Free Notebooks

Free Colab notebooks for training various models:

| Model | Notebook | Performance | Memory use |
|-------|----------|-------------|------------|
| Gemma 4 (E2B) | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Gemma4_(E2B)-Vision.ipynb) | 1.5x faster | 50% less |
| Qwen3.5 (4B) | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_5_(4B)_Vision.ipynb) | 1.5x faster | 60% less |
| gpt-oss (20B) | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/gpt-oss-(20B)-Fine-tuning.ipynb) | 2x faster | 70% less |
| Qwen3.5 GSPO | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_5_(4B)_Vision_GRPO.ipynb) | 2x faster | 70% less |
| gpt-oss (20B): GRPO | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/gpt-oss-(20B)-GRPO.ipynb) | 2x faster | 80% less |
| Qwen3: Advanced GRPO | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen3_(4B)-GRPO.ipynb) | 2x faster | 70% less |
| EmbeddingGemma (300M) | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/EmbeddingGemma_(300M).ipynb) | 2x faster | 20% less |
| Mistral Ministral 3 (3B) | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Ministral_3_VL_(3B)_Vision.ipynb) | 1.5x faster | 60% less |
| Llama 3.1 (8B) Alpaca | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Llama3.1_(8B)-Alpaca.ipynb) | 2x faster | 70% less |
| Llama 3.2 Conversational | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Llama3.2_(1B_and_3B)-Conversational.ipynb) | 2x faster | 70% less |
| Orpheus-TTS (3B) | [▶️ Start](https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Orpheus_(3B)-TTS.ipynb) | 1.5x faster | 50% less |

### Community & Links

- Discord: [Join Discord server](https://discord.com/in<https://discord.com/in> unsloth)
- Reddit: [r/unsloth community](https://reddit.com/r/unsloth)
- Documentation: [Read Docs](https://unsloth.ai/docs)
- X (Twitter): [Follow @unslothai](https://twitter.com/unslothai)
- Model Catalog: [Unsloth Models](https://unsloth.ai/docs/get-started/unsloth-model-catalog)
- Blog: [Read Blogs](https://unsloth.ai/blog)

### License

Dual-licensing: Apache 2.0 for the core Unsloth package; AGPL-3.0 for the Unsloth Studio UI. This supports ongoing development while keeping the project open source.

## Open Questions

- How does Unsloth compare to other local inference frameworks (vLLM, Text Generation WebUI) in terms of supported quantization formats and inference speed?
- What is the current state of Windows training support in Studio? Is it limited to CPU-only or does it support GPU acceleration via direct3d/cuDNN?
- For the Data Recipes feature, is there a programmatic API to generate datasets, or is it Studio-only?
- Are there examples of Unsloth being integrated into larger CI/CD pipelines for model training?

## Relationships

- RELATES TO: [[local-ai-model-routing|Decision — Local AI Model Routing]]
- RELATES TO: [[aicp|AICP]]
- RELATES TO: [[model-local-ai|Model — Local AI ($0 Target)]]
- RELATES TO: [[local-llm-quantization|Local LLM Quantization]]
- FEEDS INTO: [[local-ai-training-pipeline|Pipeline — Local AI Training]]

## Backlinks

[[Decision — Local AI Model Routing]]
[[aicp|AICP]]
[[model-local-ai|Model — Local AI ($0 Target)]]
[[local-llm-quantization|Local LLM Quantization]]
[[Pipeline — Local AI Training]]
