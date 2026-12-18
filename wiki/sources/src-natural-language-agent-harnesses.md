---
title: "Synthesis — Natural-Language Agent Harnesses"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: arxiv-natural-language-agent-harnesses-2603.25723
    type: paper
    url: https://arxiv.org/abs/2603.25723
    file: raw/papers/natural-language-agent-harnesses.md
    description: "Natural-Language Agent Harnesses (Pan et al., arXiv 2603.25723, 2026-03-26) — introduces Natural-Language Agent Harnesses (NLAHs), which express harness behavior in editable natural language, and Intelligent Harness Runtime (IHR), a shared runtime that executes these harnesses through explicit contracts, durable artifacts, and lightweight adapters."
tags:
  - harness-engineering
  - agent-orchestration
  - externalized-control
  - natural-language-programming
  - agent-runtime
  - contract-based-harness
  - arxiv-2603.25723
  - module-ablation
  - code-to-text-migration
relationships:
  - verb: builds-on
    targets:
      - Meta-Harness
      - Recursive Language Models
      - OOLONG
  - verb: relates-to
    targets:
      - Longbench
      - BrowseComp-Plus
---

# Natural-Language Agent Harnesses

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Natural-Language Agent Harnesses |
> | Authors | Pan, Linyue; Zou, Lexiao; Guo, Shuo; Ni, Jingchen; Zheng, Hai-Tao |
> | Venue | Shenzhen International Graduate School (Tsinghua), Harbin Institute of Technology (Shenzhen) |
> | arXiv ID | 2603.25723 |
> | Date | 2026-03-26 |
> | Correspondence | ply24@mails.tsinghua.edu.cn, zheng.haitao@sz.tsinghua.edu.cn |

## Summary

Natural-Language Agent Harnesses (NLAHs) propose that the **high-level control logic of an agent harness**—the orchestration layer that structures multi-step reasoning, tool use, memory, delegation, and stopping—can be **externalized as a portable, executable artifact written in natural language** rather than buried in controller code. This is enabled by an **Intelligent Harness Runtime (IHR)** that interprets NLAHs directly through explicit contracts, durable artifacts, and lightweight adapters.

The paper conducts controlled evaluations across coding (SWE-bench Verified) and computer-use (OSWorld) benchmarks, demonstrating:
- **RQ1**: The shared runtime charter and benchmark-specific harness logic change system behavior (process metrics shift dramatically), though most tasks remain consistent (110+ of 125 SWE samples agree between Full IHR and ablations)
- **RQ2**: Harness patterns can be composed and ablated as modules under a shared substrate, but not all modules improve end-task performance—self-evolution tightens the solve loop, while file-backed state and evidence-backed answering improve auditability more than semantic repair
- **RQ3**: Code-to-text harness migration is feasible—on OSWorld, the NLAH realization reaches 47.2% vs 30.4% for the native code harness, with behavioral changes centered on relocating reliability mechanisms from local screen repair to durable runtime state and artifact-backed closure

> [!info] Experimental Setup
>
> | Component | Implementation |
> |-----------|----------------|
> | Backend | Codex CLI v0.114.0 with terminal tools and multi-agent interface |
> | Runtime | GPT-5.4 with reasoning effort xhigh |
> | Infrastructure | Ubuntu 24.04 servers (64 CPU, 251 GiB memory), Docker containers |
> | Caps per task | 32 vCPUs, 84 GiB memory, 40 GiB storage |
> | Samples | 125 SWE-bench Verified, 36 OSWorld (fixed random seed) |

## Key Insights

### 1. Harness Engineering Is a Separable Scientific Object

Agent performance increasingly depends on harness engineering, yet harness design is usually buried in controller code and runtime-specific conventions, making it hard to transfer, compare, and study as a scientific object. The paper formalizes the **harness design-pattern layer** as an explicit representation object distinct from runtime policy and low-level execution hooks.

### 2. Natural Language as Harness Language, Not Just Prompt Language

Natural language does not replace low-level deterministic code. Instead, it carries **editable, inspectable orchestration logic**, while adapters and scripts provide deterministic hooks (tests, linters, scrapers, verifiers). The scientific claim is about the unit of comparison: externalizing harness pattern logic as a readable, executable object under shared runtime semantics.

### 3. Runtime Charter vs. Harness Logic Separation

The paper factorizes IHR into:
- **Backend**: Terminal tools and first-class multi-agent interface (spawn_agent, wait_agent, etc.)
- **Runtime charter**: Shared runtime skill that defines semantics of contracts, state, orchestration, and child lifecycle
- **Harness logic**: Benchmark-specific harness skill (e.g., TRAE, Live-SWE, OS-Symphony)

This factorization allows controlled ablations of shared runtime policy versus benchmark-specific harness logic.

### 4. File-Backed State as Explicit Module

Long-horizon autonomy fails in practice when critical state remains implicit or ephemeral. The paper studies a **file-backed state module** that externalizes durable state into path-addressable artifacts, improving stability under context truncation and branching. The module enforces:
- **Externalized**: State is written to artifacts rather than held only in transient context
- **Path-addressable**: Later stages reopen the exact object by path
- **Compaction-stable**: State survives truncation, restart, and delegation

### 5. More Structure Does Not Automatically Mean Better Performance

The module ablation study (Table 3) shows:
- **Self-evolution**: Improves the solve loop itself—tightens acceptance-gated attempt loop
- **File-backed state & evidence-backed answering**: Improve process structure more than semantic repair
- **Dynamic orchestration**: Changes which tasks are solved but mostly acts as solved-set replacer
- **Verifier & multi-candidate search**: Can diverge from benchmark-level acceptance

The stronger interpretation is that explicit modules help when they tighten the path from intermediate behavior to the evaluator's acceptance condition, and help less when they mainly add local process layers whose notion of success is only weakly aligned with the final benchmark.

## Deep Analysis

### NLAH Components

An NLAH makes the following core components explicit:
- **Contracts**: Required inputs and outputs, format constraints, validation gates, permission boundaries, retry and stop rules
- **Roles**: Role prompts (solver, verifier, researcher, orchestrator) with non-overlapping responsibilities
- **Stage structure**: Explicit workload topology (e.g., plan → execute → verify → repair)
- **Adapters and scripts**: Named hooks for deterministic actions (tests, verifiers, retrieval, parsing)
- **State semantics**: What persists across steps (artifacts, ledgers, child workspaces) and how it is reopened (paths, manifests)
- **Failure taxonomy**: Named failure modes that drive recovery (missing artifact, wrong path, verifier failure, tool error, timeout)

### Runtime Implementation

IHR places an LLM inside the runtime loop: at each step it reads (i) the harness, (ii) current state and environment, and (iii) the runtime charter, then selects the next action consistent with contracts and budgets.

From model calls to agent calls: The runtime lifts a single completion into an **agent call** bounded by an explicit execution contract: required outputs, budgets, permission scope, completion conditions, and designated output paths.

### Benchmark-Specific Harness Families

**Coding (SWE-bench Verified)**:
- TRAE-style multi-candidate search
- Live-SWE-Agent

**Computer use (OSWorld)**:
- OS-Symphony as a holistic harness

### Module Ablation Results (Table 3)

**SWE-bench Verified**:
| Module | Effect |
|--------|--------|
| Basic (baseline) | 75.2% |
| + File-backed state | +1.6% |
| + Evidence-backed answering | +1.6% |
| + Verifier | −0.8% |
| + Self-evolution | +4.8% |
| + Multi-candidate search | −2.4% |
| + Dynamic orchestration | 0.0% |

**OSWorld**:
| Module | Effect |
|--------|--------|
| Basic (baseline) | 41.7% |
| + File-backed state | +5.5% |
| + Evidence-backed answering | 0.0% |
| + Verifier | −8.4% |
| + Self-evolution | +2.7% |
| + Multi-candidate search | −5.6% |
| + Dynamic orchestration | +2.7% |

### Code-to-Text Migration (Table 5)

**OSWorld paired comparison**:
| Metric | Code (native) | NLAH (migrated) |
|--------|---------------|-----------------|
| Performance | 30.4% | 47.2% (+16.8%) |
| Prompt tokens | 11.4M | 15.7M (+38%) |
| Completion tokens | 147.2k | 228.5k (+55%) |
| Agent calls | 99 | 72 (−27%) |
| Tool calls | 651 | 683 (+5%) |
| LLM calls | 1.2k | 34 (−97%) |
| Runtime | 361.5 min | 140.8 min (−61%) |

### Behavioral Shift in Migration

The main migration effect is not loss of high-level orchestration, but **relocation of reliability mechanisms**:

1. **Search**: Preserved functionally but relocated topologically—native runs use auxiliary sub-agent branches; migrated runs use in-band runtime support
2. **Verification**: Shifts from brittle GUI repair to durable runtime state and artifact-backed closure
3. **Repair**: Native runs get stuck in GUI focus repair; migrated runs shift to shell-side operations with explicit validation

## Open Questions

1. **Scalability to larger harnesses** — The paper demonstrates NLAHs on relatively small harnesses. How does the method scale to full agent frameworks with hundreds of thousands of tokens or more?

2. **Cross-domain generalization** — The discovered harnesses are specialized to their target benchmarks. Can the NLAH search process learn transferable harness patterns that generalize across tasks without re-optimization?

3. **Human-in-the-loop hybrid** — The interpretability of the runtime allows humans to diagnose why agents fail. Can humans leverage this to guide harness development (e.g., by setting higher-level goals or constraining the search space)?

4. **Theoretical guarantees** — The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why explicit harness representation enables controlled ablation?

5. **Out-of-distribution tool-use** — If an agent is optimized using a BM25 search tool, how well does its performance generalize when switched to an embedding-based search tool?

## Relationships

- **Meta-Harness** [[BUILDS ON]] — While Meta-Harness *discovers* harnesses automatically via search over code, NLAHs *express* harness behavior in natural language. Both recognize harness engineering as a separable, optimizing concern.

- **Recursive Language Models** [[RELATES TO]] — RLMs treat prompts as external environment variables and allow recursive self-calls. NLAHs similarly expose harness behavior as an external, interpretable artifact.

- **OOLONG** [[RELATES TO]] — The OOLONG benchmark requires transforming chunks of input and aggregating them. NLAHs could be applied to discover better aggregation strategies.

- **Longbench** [[RELATES TO]] — Both study long-context evaluation and aggregation strategies; NLAHs could improve Longbench harnesses via explicit orchestration.

- **BrowseComp-Plus** [[RELATES TO]] — Both enable controlled evaluation: BrowseComp-Plus for retrieval, NLAHs for harness orchestration.

- **Context-engineering** [[SOURCES]] — NLAHs formalize context engineering as an explicit, editable, and ablatable harness representation.

- **Agent-orchestration** [[SOURCES]] — Enables systematic analysis of orchestration patterns and their impact on agent behavior.

## Summary

Natural-Language Agent Harnesses demonstrate that the high-level control logic of an agent harness can be externalized as an editable, inspectable, and executable natural-language artifact under a shared runtime. The paper provides controlled evidence that this stack is operationally viable, enables module-level composition and ablation, and supports meaningful code-to-text harness migration studies—suggesting a path toward harness representation science.
