---
sources:
  - id: natural-language-agent-harnesses
    type: paper
    url: https://arxiv.org/pdf/2603.25723
    title: Natural-Language Agent Harnesses
    authors:
      - Pan, Linyue
      - Zou, Lexiao
      - Guo, Shuo
      - Ni, Jingchen
      - Zheng, Hai-Tao
    arxiv_id: "2603.25723"
    ingested: "2026-04-15"
title: Natural-Language Agent Harnesses — Paper Synthesis
type: source-synthesis
domain: Ai Agents
tags:
  - agent harnesses
  - control engineering
  - execution runtime
  - natural language as code
  - multi-step orchestration
status: synthesized
confidence: high
created: "2026-12-03"
updated: "2026-12-03"
relationships:
  - target: Natural-Language Agent Harnesses
    verb: is
---
# Natural-Language Agent Harnesses — Paper Synthesis

Source: https://arxiv.org/pdf/2603.25723
Ingested: 2026-04-15
Type: source-synthesis
Domain: Ai Agents
Tags: agent harnesses, control engineering, execution runtime, natural language as code, multi-step orchestration
Relationships: is Natural-Language Agent Harnesses

---

## Summary

This paper introduces **Natural-Language Agent Harnesses (NLAHs)**, a structured natural-language representation of agent control logic intended to be executed under a shared runtime. The authors argue that harness design—high-level orchestration such as multi-step reasoning, tool use, memory, delegation, and stopping—is increasingly decisive for agent performance but is typically buried in controller code and framework defaults, making it hard to compare, transfer, or study as a scientific object.

The contribution is a dual system:

1. **Natural-Language Agent Harnesses (NLAHs)** – portable, editable orchestration artifacts expressed in natural language.
2. **Intelligent Harness Runtime (IHR)** – a shared runtime that interprets NLAHs via explicit contracts, durable artifacts, and lightweight adapters.

Across coding (SWE-bench Verified) and computer-use (OSWorld) benchmarks, the paper provides controlled evaluations of **operational viability**, **module ablation**, and **code-to-text harness migration**.

---

## Key Insights

- **Harness orchestration is a first-class object** – The design-pattern layer (stages, roles, contracts, adapters, state semantics, failure taxonomy) can be externalized as an executable text artifact.
- **Runtime vs harness decoupling** – Shared runtime (IHR) interprets portable harnesses (NLAHs), enabling fair comparison, controlled ablation, and code-to-text migration studies.
- **Process metrics shift more than resolution** – Full IHR produces larger token/call counts (dominated by delegated child agents) but SWE-bench resolution stays within a narrow band.
- **Module value depends on alignment with evaluator behavior** – Self-evolution and file-backed state provide concrete gains; verifier and multi-candidate search can diverge from benchmark acceptance.
- **Code-to-text migration is behavioral, not identical** – NLAHs re-center around file-backed state and artifact-backed verification, improving reliability while shifting repair strategies.

---

## Relationships

- [[Natural-Language Agent Harnesses]] — the original arXiv paper this synthesis represents
- [[agent harnesses]] — broader category of orchestration patterns
- [[control engineering]] — discipline of designing robust multi-step control systems
- [[execution runtime]] — shared substrate that interprets harness logic
- [[natural language as code]] — using natural language to express executable orchestration
- [[multi-step orchestration]] — the core challenge NLAHs address
