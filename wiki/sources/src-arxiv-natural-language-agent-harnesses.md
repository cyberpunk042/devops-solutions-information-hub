---
title: "Synthesis — Natural-Language Agent Harnesses (Pan, Zou, Guo, Ni, Zheng Mar 2026): Externalizing Agent Control Logic as Portable Natural-Language Artifacts"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-17
updated: 2026-12-17
sources:
  - id: arxiv-natural-language-agent-harnesses-2603.25723
    type: paper
    url: https://arxiv.org/abs/2603.25723
    file: raw/papers/natural-language-agent-harnesses.md
    description: "Natural-Language Agent Harnesses (Pan, Zou, Guo, Ni, Zheng — Tsinghua/Shanghai Tech; arXiv 2603.25723, 2026-03-26) — proposes NLAHs: portable natural-language representations of harness control executed under a shared Intelligent Harness Runtime (IHR). Demonstrates behavioral realism, module ablation, and code-to-text migration on coding/computer-use benchmarks."
tags:
  - harness-engineering
  - agent-control
  - portable-artifacts
  - shared-runtime
  - code-to-text-migration
  - arxiv-2603.25723
  - tsinghua
  - shenzhen
relationships:
  - verb: builds-on
    targets:
      - Agent Memory
      - Agent Skills
      - Long-Context Engineering
      - Context Folding
  - verb: enables
    targets:
      - Meta-Harness
      - Self-Evolving Agent Systems
  - verb: compares-to
    targets:
      - Recursive Language Models
      - OpenProse
      - Lobster
      - AutoHarness
---

# Natural-Language Agent Harnesses — Externalizing Agent Control Logic as Portable Natural-Language Artifacts

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Title | Natural-Language Agent Harnesses |
> | Authors | Linyue Pan, Lexiao Zou, Shuo Guo, Jingchen Ni, Hai-Tao Zheng |
> | Institutions | Shenzhen International Graduate School (Tsinghua), Harbin Institute of Technology (Shenzhen) |
> | arXiv ID | 2603.25723 |
> | Date | 2026-03-26 |
> | PDF | https://arxiv.org/pdf/2603.25723 |

## Summary

Agent performance increasingly depends on _harness engineering_ — the orchestration layer that structures multi-step reasoning, tool use, memory, delegation, and stopping beyond any single model call. Yet harness design is usually buried in controller code and runtime-specific conventions, making it hard to transfer, compare, and study as a scientific object.

This paper introduces **Natural-Language Agent Harnesses (NLAHs)** — structured natural-language representations of harness control bound to explicit contracts and artifact carriers — and the **Intelligent Harness Runtime (IHR)**, a shared runtime that interprets NLAHs directly while cleanly separating the runtime charter from task-family harness logic.

Key achievements:
- **Operational viability**: NLAHs can be executed under IHR with meaningful benchmark performance
- **Module ablation**: Once patterns are explicit, they can be composed and ablated at the pattern level
- **Code-to-text migration**: Native code harnesses can be faithfully reconstructed as natural-language harnesses under a shared runtime

> [!abstract] The thesis in one sentence
>
> The harness design-pattern layer inside agent systems — the orchestration logic governing multi-step control, contracts, roles, and state semantics — should be externalized as a portable, inspectable, and executable natural-language artifact under shared runtime assumptions, enabling fair comparison, clean ablation, and systematic harness engineering.

---

## Key Insights

### 1. The Problem: Harness Logic Is Hidden and Incomparable

Most agent systems scatter harness logic across controller code, framework defaults, tool adapters, verifier scripts, and runtime-specific assumptions. As a result:
- **Transfer is difficult**: Harnesses are tightly coupled to their runtime
- **Comparison is unfair**: Two systems differing by one design choice often differ simultaneously in prompts, tool mediation, artifact conventions, verification gates, and state semantics
- **Ablation is impossible**: It is hard to isolate and test individual harness components

This collapses evaluation into controller-bundle comparisons rather than module-level evidence.

### 2. The Thesis: Externalize the Pattern Layer as Executable Natural Language

The paper argues that the high-level control logic of an agent harness can be externalized as a portable executable artifact — not by replacing code for deterministic hooks, but by making the orchestration layer explicit and portable.

The key distinction from prior work:
- **AGENTS.md / skill bundles**: Package reusable local conventions and procedures — feasible, but not executable as harness-wide contracts
- **NLAHs**: Make harness-wide contracts, role boundaries, state semantics, failure handling, and runtime-facing adapters first-class and jointly executable under a shared runtime

### 3. Core Components of an NLAH

An NLAH must expose the following explicit components:

| Component | Description |
|-----------|-------------|
| **Contracts** | Required inputs and outputs, format constraints, validation gates, permission boundaries, retry and stop rules |
| **Roles** | Role prompts (solver, verifier, researcher, orchestrator) with non-overlapping responsibilities |
| **Stage structure** | Explicit workload topology (e.g., `plan → execute → verify → repair`) |
| **Adapters and scripts** | Named hooks for deterministic actions (tests, verifiers, retrieval, parsing) |
| **State semantics** | What persists across steps (artifacts, ledgers, child workspaces) and how it is reopened (paths, manifests) |
| **Failure taxonomy** | Named failure modes that drive recovery (missing artifact, wrong path, verifier failure, tool error, timeout) |

### 4. Intelligent Harness Runtime (IHR)

Because NLAHs are written in natural language, executing them requires interpretation. IHR therefore places an LLM **inside** the runtime loop: at each step it reads (i) the harness, (ii) current state and environment, and (iii) the runtime charter, and then selects the next action consistent with contracts and budgets.

IHR decomposes into three components:
1. **In-loop LLM** — interprets harness logic
2. **Backend** — provides terminal tools and a first-class multi-agent interface (e.g., spawning child agents)
3. **Runtime charter** — defines the semantics of contracts, state, orchestration, and child lifecycle

The runtime separates the **runtime charter** (shared policy) from the **harness logic** (task-family specific control).

### 5. Control vs. Runtime: A Clear Boundary

The boundary between harness and runtime is analytical rather than absolute:
- **Harness logic** lives in the NLAH: stages, artifact contracts, verifiers, roles
- **Runtime services** live in IHR: tool adapters, sandboxing, child lifecycle

This separation enables controlled ablations and fair comparison: same runtime, different harnesses.

### 6. Code-to-Text Migration Is Feasible

The paper demonstrates paired migration studies where native code harnesses are reconstructed as NLAHs under IHR. On OSWorld:
- **Native OS-Symphony**: 30.4% success rate
- **NLAH reconstruction**: 47.2% success rate (+16.8 points)

More importantly, the migration is **behaviorally meaningful** rather than just numerical:
- Native harness: desktop control loop with occasional GUI repair
- NLAH harness: contract-first runtime flow with durable state and artifact-backed closure

This shift reflects the key insight: **reliability mechanisms relocate from local screen repair to durable runtime state and artifact-backed closure**.

### 7. Module Effects Concentrate on the Solved Frontier

Module ablation studies (RQ2) reveal three key patterns:
1. **Module effects are frontier-focused**: Most tasks are either solved robustly by nearly all conditions or remain unsolved across conditions; informative differences come from boundary cases that flip under changed control logic
2. **Twoqualitatively different families**:
   - **Self-evolution**: Tightens the solve loop itself (e.g., disciplined acceptance-gated attempt loop)
   - **File-backed state / evidence-backed answering**: Improves process structure and auditability more than semantic repair ability
3. **More explicit structure ≠ better performance**: Dynamic orchestration is behaviorally real (changes which SWE instances are solved) but mostly acts as a solved-set replacer rather than expanding the frontier

### 8. Runtime + Harness Logic Are Behaviorally Real

RQ1 experiments show that removing the runtime skill (RTS) or harness skill (HS) changes system behavior dramatically:
- **Full IHR**: Much larger tokens, calls, and runtime than either ablation
- **~90% of prompt/completion tokens occur in delegated child agents**, not the parent thread

The added budget reflects multi-stage exploration, candidate comparison, artifact handoff, and extra verification — not prompt decoration.

---

## Deep Analysis

### RQ1 vs. RQ3: Behavioral Effect vs. Migration Fidelity

**RQ1 (Behavioral Effect)** tests whether the shared runtime charter and harness logic materially change agent behavior and task outcomes under fixed budgets.

Key finding: **Process metrics move much more than resolved rate**. On SWE-bench Verified, TRAE and Live-SWE stay within a narrow performance band (72.8%–76.0%), but Full IHR produces much larger changes in tokens, calls, and runtime.

This is strong evidence that the runtime charter plus harness logic are **behaviorally real controls** rather than prompt decoration.

**RQ3 (Code-to-Text Migration)** tests paired equivalence between native code harnesses and reconstructed NLAHs.

Key finding: **Functional equivalence, not identical traces**. The NLAH reconstruction reaches comparable or better end-task performance (47.2% vs 30.4% on OSWorld), with behavioral differences reflecting relocation of reliability mechanisms rather than loss of orchestration.

### NLAHs vs. RLMs: Different Levels of Abstraction

This paper on NLAHs externalizes **harness behavior** as portable natural-language artifacts executed through a shared runtime (IHR).

In contrast, [Recursive Language Models (Zhang, Kraska, Khattab Dec 2025)](src-arxiv-recursive-language-models.md) externalize the **prompt itself** as an environment variable that the LLM can programmatically examine and decompose.

Both approaches share a philosophical alignment:
- **Externalize control logic**: Rather than burying it in controller code or implicit runtime conventions
- **Shared runtime semantics**: Provide shared assumptions that enable fair comparison and clean ablation
- **Portable artifacts**: Treat the core abstraction (NLAH harness, RLM prompt) as first-class research artifacts

The key difference is level of abstraction:
- **NLAHs** operate at the harness orchestration level (stages, contracts, roles, adapters, failure taxonomy)
- **RLMs** operate at the inference-time computation level (prompt decomposition, recursive self-calls, symbolic manipulation)

Together, they suggest a future where both harness logic and inference-time strategies are portable, inspectable, and ablatable artifacts.

### NLAHs vs. AutoHarness: Specification vs. Discovery

AutoHarness treats **harness synthesis** as an optimization target, automatically producing code harnesses that improve agent behavior.

NLAHs take a complementary approach: they **specify** harness behavior as portable natural-language artifacts. AutoHarness discovers harnesses automatically; NLAHs make discovered or manually designed harnesses portable and comparable.

### NLAHs vs. Meta-Harness: Manual vs. Automated Search

While NLAHs make harness design explicit and portable, they do not automate the search over harness representations.

[Meta-Harness](src-meta-harness-end-to-end-optimization-of-model-harnesses.md) addresses this gap by **automatically discovering** harnesses via outer-loop agentic search over the NLAH space.

### NLAHs and Self-Evolving Agents

The paper relates to recent work on memory and self-evolution: externalized control patterns enable agents to improve over time. NLAHs formalize this by making the harness itself a manipulable artifact — a natural substrate for self-evolution where agents can propose, test, and adopt new harness patterns.

---

## Open Questions

1. **Theoretical guarantees**: The paper provides empirical evidence of effectiveness but no formal convergence or sample complexity guarantees. What theoretical framework can explain why explicit harness modules improve performance?

2. **Cross-domain generalization**: The discovered harnesses are specialized to their target benchmarks (SWE-bench Verified, OSWorld). Can the harness search process learn transferable harness patterns that generalize across tasks without re-optimization?

3. **Human-in-the-loop hybrid**: The NLAH representation is explainable and debuggable (it makes interpretable stage transitions and role assignments). Can humans leverage this interpretability to guide harness design (e.g., by specifying high-level goals or constraining the search space)?

4. **Scalability to deeper orchestration**: Current experiments use fixed harness structures. Future work should investigate dynamically changing harness structure mid-task based on runtime feedback.

5. **Tool-adaptor portability**: The paper uses backend-specific adapters (e.g., Codex CLI tools). Can adapter logic be externalized as portable NLAH components, enabling cross-backend harness reuse?

---

## Relationships

- **Agent Memory** [[BUILDS ON]] — Recent work on memory and self-evolution shows that externalized control patterns can be decisive. NLAHs formalize this by treating the harness as a portable, manipulable artifact.

- **Agent Skills** [[BUILDS ON]] — AGENTS.md and skill bundles show that practical systems can package repository-local conventions in portable text. NLAHs extend this from reusable local guidance to executable harness-level control.

- **Long-Context Engineering** [[BUILDS ON]] — Long-horizon autonomy fails when critical state remains implicit. NLAHs make state explicit via file-backed state modules with path-addressable artifacts.

- **Context Folding** [[BUILDS ON]] — Context compaction work treats explicit context management as essential. NLAHs externalize state to durable artifacts, improving stability under truncation and branching.

- **Recursive Language Models** [[COMPARES TO]] — RLMs externalize the prompt as an environment variable that the LLM can programmatically examine and decompose. NLAHs externalize harness behavior as portable natural-language artifacts executed through a shared runtime. Both approaches share the philosophy of externalizing control logic as portable artifacts.

- **Meta-Harness** [[ENABLES]] — While NLAHs make harness design explicit and portable, Meta-Harness automatically discovers harnesses via outer-loop agentic search over the NLAH space.

- **AutoHarness** [[COMPARES TO]] — AutoHarness treats harness synthesis as an optimization target, automatically producing code harnesses. NLAHs make harness behavior explicit as portable natural-language artifacts, enabling fair comparison and module ablation.

- **OpenProse / Lobster** [[COMPARES TO]] — These systems expose workflow/specification systems close to natural-language authoring. NLAHs differ by interpreting harness logic directly (via IHR) rather than compiling to a runtime-owned intermediate representation.

- **Self-Evolving Agent Systems** [[ENABLES]] — NLAHs provide a natural substrate for self-evolution where agents can propose, test, and adopt new harness patterns.

---

## Implementation Notes

The paper's implementation uses:
- **Backend**: Codex CLI v0.114.0 with terminal tools and multi-agent interface (`spawn_agent`, `wait_agent`)
- **Runtime**: IHR with in-loop LLM (GPT-5.4), backend tools, and runtime charter (fixed runtime skill)
- **Harness skills**: Benchmark-specific harness logic (TRAE, Live-SWE, OS-Symphony)

The key insight is that this simple factorization — runtime charter + harness skill + backend — enables controlled ablations of shared runtime policy versus benchmark-specific harness logic.

---

## Limitations Acknowledged in Source

The paper acknowledges several limitations:

1. **Natural language is less precise than code** — Some harness mechanisms cannot be recovered faithfully from text, especially when they rely on hidden service-side state, proprietary schedulers, or training-induced behaviors not observable from released artifacts.

2. **Runtime contamination** — A strong shared runtime charter may absorb part of the behavior that one might otherwise attribute to harness text, making attribution ambiguous.

3. **Module-level ablation is not strict causal identification** — Textual representations can introduce confounds such as instruction salience and prompt length.

4. **Performance tradeoffs** — NLAHs may be less efficient than optimized native code harnesses for certain tasks, particularly when the harness logic is highly deterministic.

5. **Domain specialization** — Harnesses discovered or designed for one domain (e.g., SWE-bench) may not generalize well to other domains without adaptation.

---

## References

- Pan, L., Zou, L., Guo, S., Ni, J., & Zheng, H.-T. (2026). Natural-Language Agent Harnesses. arXiv:2603.25723.

- Anthropic. (2024). Building effective agents. Engineering blog. Published: 2024-12-19.

- Anthropic. (2025a). Effective context engineering for ai agents. Engineering blog. Published: 2025-09-29.

- Anthropic. (2025b). Effective harnesses for long-running agents. Engineering blog. Published: 2025-11-26.

- Anthropic. (2025c). How we built our multi-agent research system. Engineering blog. Published: 2025-06-13.

- Anthropic. (2026a). Claude code subagents. Documentation page. Accessed: 2026-03-06.

- Anthropic. (2026b). How claude remembers your project. Documentation page. Accessed: 2026-03-12.

- Bui, N. D. Q. (2026). Building effective ai coding agents for the terminal: Scaffolding, harness, context engineering, and lessons learned. arXiv:2603.05344.

- Cheng, E. Y., Weber, L., Jin, T., & Carbin, M. (2025). Sharing state between prompts and programs. arXiv:2512.14805.

- Fourney, A., Bansal, G., Mozannar, H., Tan, C., Salinas, E., Zhu, E., Niedtner, F., Proebsting, G., Bassman, G., Gerrits, J., Alber, J., Chang, P., Loynd, R., West, R., Dibia, V., Awadallah, A., Kamar, E., Hosn, R., & Amershi, S. (2024). Magentic-one: A generalist multi-agent system for solving complex tasks. arXiv:2411.04468.

- Hao, Z., Wang, H., Luo, J., Zhang, J., Zhou, Y., Lin, Q., Wang, C., Dong, H., & Chen, J. (2026). Recreate: Reasoning and creating domain agents driven by experience. arXiv:2601.11100.

- HKUDS. (2026). CLI-Anything: Making ALL Software Agent-Native. GitHub repository. Repository created: 2026-03-08.

- LangChain. (2025). Deep agents. Engineering blog. Published: 2025-07-30.

- LangChain. (2026a). The anatomy of an agent harness. Engineering blog. Published: 2603-10.

- LangChain. (2026b). Improving deep agents with harness engineering. Engineering blog. Published: 2026-02-17.

- Li, X. (2026). When single-agent with skills replace multi-agent systems and when they fail. arXiv:2601.04748.

- Li, X., Mu, C., Chen, J., Ren, S., Cui, Z., Zhang, Y., Bai, L., & Hu, S. (2026a). Organizing, orchestrating, and benchmarking agent skills at ecosystem scale. arXiv:2603.02176.

- Li, X., Chen, W., Liu, Y., Zheng, S., Chen, X., He, Y., Li, Y., You, B., Shen, H., Sun, J., Wang, S., Zeng, Q., Wang, D., Zhao, X., Wang, Y., Ben Chaim, R., Di, Z., Gao, Y., He, J., et al. (2026b). Skillsbench: Benchmarking how well agent skills work across diverse tasks. arXiv:2602.12670.

- Liang, J., Lin, M., Rao, N., & Myers, B. A. (2025). Prompts are programs too! understanding how developers build software containing prompts. Proc. ACM Softw. Eng., 2(FSE).

- Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. Transactions of the Association for Computational Linguistics, 12:157–173.

- Lou, X., Lázaro-Gredilla, M., Dedieu, A., Wendelken, C., Lehrach, W., & Murphy, K. P. (2026). Autoharness: improving llm agents by automatically synthesizing a code harness. arXiv:2603.03329.

- Shi, Y., Cai, S., Xu, Z., Qin, Y., Li, G., Shao, H., Chen, J., Yang, D., Li, K., & Sun, X. (2025). Flowagent: Achieving compliance and flexibility for workflow agents. arXiv:2502.14345.

- Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). Reflexion: Language agents with verbal reinforcement learning. arXiv:2303.11366.

- Su, J., Fang, R., Li, Y., Wang, X., Cai, S., Xie, P., Zhang, N., & Yuan, F. (2026). U-fold: Dynamic intent-aware context folding for user-centric agents. arXiv:2601.18285.

- Sun, W., Lu, M., Ling, Z., Liu, K., Yao, X., Yang, J., & Chen, J. (2025). Scaling long-horizon llm agent via context-folding. arXiv:2510.11967.

- Tang, J., Liu, S., Zhang, C., Lv, Q., Zhao, R., Lu, T., Liu, L., Chen, H., Yuan, Y., Zheng, H.-T., Su, W., & Zheng, B. (2026a). Read as human: Compressing context via parallelizable close reading and skimming. arXiv:2602.01840.

- Tang, J., Xu, J., Lu, T., Zhang, C., Zhao, Y., Hai, L., & Zheng, H.-T. (2025). Perception compressor: A training-free prompt compression framework in long context scenarios. arXiv:2409.19272.

- Tang, J., Zhang, C., Wu, S., Ye, J., Bai, L., Wang, Z., Lu, T., Hai, L., Zhao, Y., Zheng, H.-T., & Kim, H.-G. (2026b). Gmsa: Enhancing context compression via group merging and layer semantic alignment. arXiv:2505.12215.

- Team, T., Gao, P., Tian, Z., Meng, X., Wang, X., Hu, R., Xiao, Y., Liu, Y., Zhang, Z., Chen, J., Gao, C., Lin, Y., Xiong, Y., Peng, C., & Liu, X. (2025). Trae agent: An llm-based agent for software engineering with test-time scaling. arXiv:2507.23370.

- Wang, G., Sun, Z., Gong, Z., Ye, S., Chen, Y., Zhao, Y., Liang, Q., & Hao, D. (2024a). Do advanced language models eliminate the need for prompt engineering in software engineering? arXiv:2411.02093.

- Wang, H., Poskitt, C. M., & Sun, J. (2025a). Agentspec: Customizable runtime enforcement for safe and reliable llm agents. arXiv:2503.18666.

- Wang, S., Tan, Z., Chen, Z., Zhou, S., Chen, T., & Li, J. (2025b). AnyMAC: Cascading flexible multi-agent collaboration via next-agent prediction. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, pages 11555–11567, Suzhou, China. Association for Computational Linguistics.

- Wang, X., Chen, Y., Yuan, L., Zhang, Y., Li, Y., Peng, H., & Ji, H. (2024b). Executable code actions elicit better llm agents. arXiv:2402.01030.

- Wang, Z., Wang, Y., Liu, X., Ding, L., Zhang, M., Liu, J., & Zhang, M. (2025c). Agent-Dropout: Dynamic agent elimination for token-efficient and high-performance LLM-based multi-agent collaboration. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 24013–24035, Vienna, Austria. Association for Computational Linguistics.

- Xia, C., Wang, Z., Yang, Y., Wei, Y., & Zhang, L. (2025). Live-swe-agent: Can software engineering agents self-evolve on the fly? arXiv:2511.13646.

- Xia, P., Chen, J., Wang, H., Liu, J., Zeng, K., Wang, Y., Han, S., Zhou, Y., Zhao, X., Chen, H., Zheng, Z., Xie, C., & Yao, H. (2026). Skillrl: Evolving agents via recursive skill-augmented reinforcement learning. arXiv:2602.08234.

- Xie, T., Zhang, D., Chen, J., Li, X., Zhao, S., Cao, R., Hua, T. J., Cheng, Z.-j., Shin, D., Lei, F., Liu, Y., et al. (2024). Osworld: Benchmarking multiturn computer use agents. arXiv preprint arXiv:2404.09123.

- Zhang, A. L., Kraska, T., & Khattab, O. (2025). Recursive language models. arXiv:2512.24601.

- Zhang, K., Wang, J., Zhang, S., Wu, Y., & Wang, W. (2026). Recreate: Reasoning and creating domain agents driven by experience. arXiv:2601.11100.

---

## Backlinks

[[ai-agents|AI Agents]]
[[ai-models|AI Models]]
[[agent-memory|Agent Memory]]
[[agent-skills|Agent Skills]]
[[context-folding|Context Folding]]
[[long-context-engineering|Long-Context Engineering]]
[[meta-harness|Meta-Harness]]
[[recursive-language-models|Recursive Language Models]]
[[self-evolving-agent-systems|Self-Evolving Agent Systems]]
