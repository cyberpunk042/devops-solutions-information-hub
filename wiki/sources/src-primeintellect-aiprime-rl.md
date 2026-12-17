---
title: "PRIME-RL: Async RL Training at Scale"
type: source-synthesis
domain: ai-infrastructure
status: draft
confidence: high
created: 2026-12-09
updated: 2026-12-09
sources:
  - id: primeintellect-aiprime-rl
    type: article
    file: raw/articles/primeintellect-aiprime-rl.md
tags:
  - reinforcement-learning
  - large-scale-training
  - moe
  - fsdp
  - vllm
  - multimodal
  - slurm
  - kubernetes
---

# PRIME-RL: Async RL Training at Scale

**Source**: https://github.com/PrimeIntellect-ai/prime-rl  
**Ingested**: 2026-04-27  
**Type**: documentation

This page synthesizes the PRIME-RL framework documentation from the PrimeIntellect repository.

## Summary

PRIME-RL is a framework for large-scale reinforcement learning designed to be easy to use and hackable, yet capable of scaling to 1000+ GPUs. Key capabilities include fully asynchronous RL for high-throughput agentic training, support for 1T+ MoE models on 1000+ GPUs using FSDP2 for training and vLLM for inference, native integration with verifiers environments through the Environments Hub, end-to-end post-training (SFT, RL training, and evals), multi-node deployment with Slurm and Kubernetes support, multimodal support for VLMs such as Qwen3-VL, and a hackable, modular, extensible design.

## Key Insights

- **Fully asynchronous RL** enables high-throughput agentic training at scale with off-policy learning
- Supports training 1T+ MoE models on 1000+ GPUs using FSDP2 for training and vLLM for inference
- Includes FP8 inference, PD disaggregation, expert parallelism (EP), and context parallelism (CP)
- Natively integrates with verifiers environments through the Environments Hub for SWE and agentic environments
- Supports multimodal VLMs like Qwen3-VL with MoE and non-MoE variants
- Provides end-to-end post-training workflow from SFT through RL training to evaluation
- Offers multi-node deployment with both Slurm and Kubernetes support

## Relationships

- [[PRIME-RL]] - This page
- [[FSDP2]] - Distributed training framework used for model parallelism
- [[vLLM]] - Inference engine used for efficient model serving
- [[Verifiers]] - Environment framework integrated for agentic training
- [[Environments Hub]] - Central repository of verifiers environments
- [[Qwen3]] - Model family supported by PRIME-RL
- [[MoE]] - Mixture of Experts architecture supported with expert parallelism
- [[SLURM]] - Job scheduler for multi-node deployments
- [[Kubernetes]] - Container orchestrator for multi-node deployments

## Supported Models

The trainer works with both Hugging Face and Prime custom `ModelForCausalLM` out of the box. For selected families (especially large MoE) it ships highly optimized training code under `src/prime_rl/trainer/models/`, including expert parallelism (EP) for MoE layers and context parallelism (CP) for long sequences.

| Family | Example IDs | MoE | EP | CP |
|--------|-------------|-----|----|-----|
| GLM-5 (`glm_moe_dsa`) | `zai-org/GLM-5`, `zai-org/GLM-5-FP8` | yes | ✅ | ✅ |
| Qwen3 MoE (`qwen3_moe`) | `Qwen/Qwen3-30B-A3B`, … | yes | ✅ | ✅ |
| Qwen3.5 MoE (`qwen3_5_moe`) | `Qwen/Qwen3.5-35B-A3B`, … | yes | ✅ | ✅ |
| Qwen3 / Qwen3.5 VLMs | `qwen3_vl`, `qwen3_5`, `qwen3_5_moe` | MoE only on MoE VLMs | MoE only | ✅ |
| MiniMax M2 (`minimax_m2`) | `MiniMax/MiniMax-M2` | yes | ✅ | ✅ |
| Nemotron H (`nemotron_h`) | `nvidia/Nemotron-3-Nano-30B-A3B`, `nvidia/Nemotron-3-Super-120B-A12B`, … | yes | ✅ | ❌ |
| Trinity (`afmoe`) | `arcee-ai/Trinity-Mini`, … | yes | ✅ | ✅ |
| GLM-4 · GLM-4.5 MoE · INTELLECT-3 (`glm4_moe`) | `THUDM/GLM-4-9B-0414`, `zai-org/GLM-4.5-Air`, `zai-org/GLM-4.5`, `PrimeIntellect/INTELLECT-3`, … | yes | ✅ | ✅ |
| GPT-OSS (HF, MoE) | `openai/gpt-oss-20b`, `openai/gpt-oss-120b` | yes | ❌ | ✅ |
| Other HF causal LMs | Qwen3 dense, Mistral, … (`impl = "hf"`) | varies | ❌ | ✅ |

## Setup

PRIME-RL can be set up in a single command:

```bash
curl -sSL https://raw.githubusercontent.com/PrimeIntellect-ai/prime-rl/main/scripts/install.sh | bash
```

### Prerequisites

Currently, you **need at least one NVIDIA GPU to use PRIME-RL**. If you don't already have access to one, the [compute platform](https://app.primeintellect.ai) offers everything from renting on-demand single GPUs for developing and debugging to reserving 1000+ GPU clusters for production-scale training.

### Validation

To validate your environment setup:

1. Check that the environment uses Python 3.12
2. Check that `flash-attn` is installed
3. Check that you can run SFT trainer (requires 1 GPU)
4. Check that you can run the RL trainer (requires 1 GPU)
5. Check that you can run the inference server (requires 1 GPU)
6. Check that you can run the orchestrator against the inference server
7. Check that you can run evals against the inference server

### Additional Setup

1. If you want to log runs to W&B, log in with `uv run wandb login`
2. If you require gated/private models or datasets from HuggingFace, log in with `uv run hf auth login`

## Training Examples

### Basic Training: 1 to 8 GPUs

1. **Reverse Text**: Train `Qwen3-0.6B` to reverse a small chunk of text. Ideal for getting started.
2. **Wordle**: Train `Qwen3-1.7B` to play Wordle. A fun example of multi-turn SFT and RL training.
3. **Alphabet Sort**: Train `Qwen3-4B-Instruct-2507` to sort names alphabetically. Demonstrates multi-turn RL training via LoRA without SFT warmup.
4. **Wiki Search**: Train `Qwen3-4B-Instruct-2507` to answer trivia questions by searching through a Wikipedia.
5. **Hendrycks Sanity**: Run a sanity check experiment on `DeepSeek-R1-Distill-Qwen-1.5B` using a filtered subset of MATH.

### Advanced Training: 32 - 2048 GPUs

1. **Qwen 3 30B - A3B Math**: Train `Qwen3-30B-A3B` to solve hard math problems.
2. **Qwen 3 30B - A3B SWE**: Train `Qwen3-30B-A3B` to solve hard SWE problems.
3. **Intellect-3.1**: Reproduce the `INTELLECT-3.1` training run.
4. **MiniMax-M2.5 SWE**: Train `MiniMax-M2.5` on agentic SWE tasks.
5. **High-throughput GLM-5**: Train `GLM-5` with PD disaggregation and FP8 inference on SWE.

## Documentation

- **Entrypoints** - Overview of the main components (orchestrator, trainer, inference) and how to run SFT, RL, and evals
- **Configs** - Configuration system using TOML files, CLI arguments, and environment variables
- **Environments** - Installing and using verifiers environments from the Environments Hub
- **Async Training** - Understanding asynchronous off-policy training and step semantics
- **Logging** - Logging with loguru, torchrun, and Weights & Biases
- **Checkpointing** - Saving and resuming training from checkpoints
- **Benchmarking** - Performance benchmarking and throughput measurement
- **Deployment** - Training deployment on single-GPU, multi-GPU, and multi-node clusters
- **Memory Usage** - Techniques for reducing memory usage (activation checkpointing, offloading, EP, CP, LoRA, etc.)
- **Troubleshooting** - Common issues and their solutions
- **Multimodal** - Training VLMs like Qwen3-VL

## Contributing

Contributions are welcome via PR. Please follow these guidelines:

1. Install the pre-commit hooks to ensure your code is formatted correctly
2. Keep your PR in "Draft" until it is ready for review
3. If your PR resolves an issue, please link the issue in the PR description
4. If you can, try running the test suite locally to ensure your changes are working as expected

### Tests

Run the full test suite with `uv run pytest -v`. To run unit tests, use `uv run pytest tests/unit -v`. To run integration tests, use `uv run pytest tests/integration -v`. To run CPU-only tests, use `uv run pytest -v -m "not gpu"`.

## License

This project is licensed under the Apache 2.0 license.

## Citation

If you find our work useful, feel free to cite it using:

```tex
@misc{primeintellect2025prime-rl,
  author = {Prime Intellect},
  title = {PRIME-RL},
  url = {https://github.com/PrimeIntellect-ai/prime-rl},
  year = {2025}
}
```
