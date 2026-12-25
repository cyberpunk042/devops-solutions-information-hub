# DevOps

> [!warning] Membership update — 2026-12-25 (banner layered by unattended evolution agent)
> This domain index still links pages whose subject matter originated in
> **OpenArms** (Backlog Hierarchy Rules, Execution Modes and End Conditions,
> Task Type Artifact Matrix) and in the retired **four/five-project ecosystem**
> framing (openfleet, AICP, DSPD, devops-control-plane). Per operator directive
> 2026-12-21 (verbatim, sacrosanct —
> `raw/notes/2026-12-21-operator-directive-info-hub-outdated-openarms-deprecated.md`):
> *"it still talk about openarms but that is deprecated, an old idea no longer
> needed"*. OpenArms, OpenFleet, AICP, and devops-control-plane are no longer
> live ecosystem members (filesystem probe 2026-12-24/25: all absent from host).
> The methodology PAGES remain valid knowledge — stage-gates, task types, and
> backlog structure are channel-agnostic and were re-anchored on sovereign-os +
> selfdef (the operator's "two ultimate solutions"); the OpenArms attributions in
> the descriptions below are historical, kept verbatim per adding≠discarding.
> The live ecosystem is anchored on **sovereign-os** — see
> [[four-project-ecosystem|Four-Project Ecosystem]] (membership banner inside)
> and [[reference-sovereign-os-current-model-profile-2026-12|Current Sovereign-OS
> Model Profile (2026-12)]].

The operational backbone: stage-gate methodology, ecosystem topology, backlog management, task governance, infrastructure patterns, and the control plane vision. This domain defines how work proceeds across all projects.

**Model:** [[model-methodology|Model — Methodology]] | **Standards:** [[model-methodology-standards|Methodology Standards — What Good Execution Looks Like]]

### Start Here

1. [[stage-gate-methodology|Stage-Gate Methodology]] — The 5-stage sequential system governing all work
2. [[four-project-ecosystem|Four-Project Ecosystem]] — The personal devops infrastructure topology
3. [[task-type-artifact-matrix|Task Type Artifact Matrix]] — The 7 task types and their required artifacts

### Methodology

| Page | What it covers |
|------|---------------|
| [[stage-gate-methodology|Stage-Gate Methodology]] | Document → Design → Scaffold → Implement → Test |
| [[task-type-artifact-matrix|Task Type Artifact Matrix]] | 7 task types: epic, module, task, bug, hotfix, spike, chore |
| [[backlog-hierarchy-rules|Backlog Hierarchy Rules]] | EPIC → MODULE → TASK three-level structure |
| [[execution-modes-and-end-conditions|Execution Modes and End Conditions]] | Operational envelope for autonomous agent execution |
| [[immune-system-rules|Immune System Rules]] | 24 governance rules from 16 post-mortems |

### Ecosystem and Infrastructure

| Page | What it covers |
|------|---------------|
| [[four-project-ecosystem|Four-Project Ecosystem]] | openfleet, AICP, DSPD, devops-control-plane |
| [[devops-control-plane]] | Unified solution management platform |
| [[infrastructure-as-code-patterns|Infrastructure as Code Patterns]] | IaC beyond Terraform: config-as-code in the ecosystem |
| [[wsl2-development-patterns|WSL2 Development Patterns]] | Linux dev ecosystem alongside Windows tools |

## Pages

- [Backlog Hierarchy Rules](backlog-hierarchy-rules.md) — The Backlog Hierarchy Rules define the four-level MILESTONE → EPIC → MODULE → TASK structure used by the OpenArms pro...
- [Dual-CCD Cache Partitioning (Zen 5 9900X)](concept-dual-ccd-cache-partitioning-9900x.md) — The **AMD Ryzen 9 9900X** uses a dual-CCD (Core Complex Die) layout: 12 cores split as 2 × 6-core CCDs, each with **i...
- [VFIO GPU Isolation with AMD IOMMU](concept-vfio-gpu-isolation-amd-iommu.md) — **VFIO (Virtual Function I/O) with AMD IOMMU** is the Linux kernel mechanism for binding a physical PCIe device to a ...
- [ZFS Tiered Storage for LLM Inference](concept-zfs-tiered-storage-llm-inference.md) — **ZFS tiered storage for LLM inference** is the pattern of partitioning a single physical NVMe pool into multiple ZFS...
- [devops-control-plane](devops-control-plane.md) — The devops-control-plane is a unified solution management platform that provides one place to see, manage, and evolve...
- [Execution Modes and End Conditions](execution-modes-and-end-conditions.md) — Execution Modes and End Conditions define the operational envelope for autonomous agent execution in the OpenArms met...
- [Four-Project Ecosystem](four-project-ecosystem.md) — The four-project ecosystem is a personal devops infrastructure built by a single engineer running a fleet of AI agent...
- [Immune System Rules](immune-system-rules.md) — The Immune System Rules are 24 operational governance rules derived from 16 post-mortems and agent death analyses, co...
- [Infrastructure as Code Patterns](infrastructure-as-code-patterns.md) — Infrastructure as Code (IaC) in the four-project ecosystem extends beyond Terraform and Ansible into a pattern where ...
- [Stage-Gate Methodology](stage-gate-methodology.md) — Stage-Gate Methodology is the 5-stage sequential system — Document → Design → Scaffold → Implement → Test — that gove...
- [Task Type Artifact Matrix](task-type-artifact-matrix.md) — The Task Type Artifact Matrix defines the 7 distinct task types in the OpenArms methodology — epic, module, task, bug...
- [WSL2 Development Patterns](wsl2-development-patterns.md) — WSL2 (Windows Subsystem for Linux 2) enables running a full Linux development ecosystem alongside Windows tools, but ...

## Tags

`devops`, `openarms`, `openfleet`, `sain-01`, `epic`, `module`, `task`, `readiness`, `quality-gates`, `methodology`, `backlog`, `hierarchy`, `status-propagation`, `wiki-backlog`, `task-management`, `decomposition`, `upward-aggregation`, `cpu`, `amd`, `zen5`
