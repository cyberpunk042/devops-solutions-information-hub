---
title: "Synthesis — OpenFleet Immune System — Three Lines of Defense, Doctor Cycle, and 5 Named Diseases"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
created: '2026-12-11'
updated: '2026-12-11'
sources:
  - id: openfleet-immune-system
    type: article
    url: https://github.com/openfleet/openfleet
    file: raw/articles/openfleet-immune-system.md
    description: "OpenFleet immune system technical documentation — 746 lines across 3 files (doctor.py, behavioral_security.py, self_healing.py); implements 3-line defense (structural prevention, automated detection, graduated correction); 5 named diseases (deviation/laziness/protocol violation/confident-but-wrong/scope creep); 3-strike correction rule; hidden from agents"
tags:
  - openfleet
  - immune-system
  - agent-orchestration
  - three-lines-of-defense
  - doctor-cycle
  - behavioral-security
  - agent-quality
  - operational-governance
---

# OpenFleet Immune System

Source [[wikilink:src-openfleet-immune-system.md]]

This synthesis documents OpenFleet's immune system — an operational governance framework that implements the **Three Lines of Defense** pattern for agent quality: structural PREVENTION, automated DETECTION, and graduated CORRECTION. The system runs in the orchestrator's 30-second cycle as a hidden layer — agents experience consequences but never see the detection machinery.

## Summary

OpenFleet's immune system detects and responds to five categories of agent "diseases" (deviation, laziness, protocol violation, confident-but-wrong, scope creep) through a three-tiered approach:

1. **Line 1 — Structural Prevention**: Stage-gated tool access, contribution gates, verbatim anchoring make correct behavior the easy path.
2. **Line 2 — Automated Detection**: The doctor cycle runs every 30 seconds, checking for protocol violations, laziness, stuck execution, and correction thresholds.
3. **Line 3 — Graduated Correction**: TEACH (inject lesson), COMPACT (strip stale context), PRUNE (kill session, regrow fresh), ESCALATE (alert human).

The system is **hidden from agents** — they experience tool blocks, context changes, and session restarts without seeing the detection logic. This prevents agents from gaming the enforcement.

Key design patterns:
- **3-strike rule**: Three violations within a window trigger escalation; prevents false positives from transient anomalies
- **Doctor cycle**: Runs at orchestrator step 6 of the 12-step cycle, after security scan and before dispatch
- **Persistent AgentHealth**: Health profiles persist across cycles to detect cumulative patterns
- **Behavioral security**: Regex-based scanning of task content, diffs, and directives (deterministic, $0 token cost)

## Key Insights

### Three Lines of Defense

```
┌─────────────────────────────────────────────────────────────────┐
│ LINE 1: STRUCTURAL PREVENTION (before disease appears)          │
│                                                                 │
│ ┌─────────────┐  ┌──────────────┐  ┌──────────────────────┐   │
│ │ Stage-Gated │  │ Verbatim     │  │ Contribution         │   │
│ │ Tool Access │  │ Anchoring    │  │ Requirements as      │   │
│ │             │  │ in Context   │  │ Gates                │   │
│ │ fleet_commit│  │              │  │                      │   │
│ │ BLOCKED in  │  │ PO's words   │  │ Can't skip to work   │   │
│ │ non-work    │  │ in EVERY     │  │ without architect     │   │
│ │ stages      │  │ context      │  │ design, QA tests,    │   │
│ │             │  │ injection    │  │ DevSecOps review     │   │
│ └─────────────┘  └──────────────┘  └──────────────────────┘   │
│                                                                 │
│ Prevention makes correct behavior the EASY path.                │
└─────────────────────────────────────────────────────────────────┘
```

### The Five Named Diseases

| Disease | Symptom | Detection Method |
|---------|---------|-----------------|
| **Deviation** | Work doesn't match verbatim requirement — code works but isn't what was asked | Compare output against requirement anchors |
| **Laziness** | Addresses 3 of 5 acceptance criteria, calls it done | Check criteria coverage against completion claim |
| **Protocol violation** | Uses work tools in analysis stage, commits during reasoning | Monitor tool calls against stage-allowed list |
| **Confident-but-wrong** | Same mistake repeated 3+ times despite corrections | Track correction count per issue |
| **Scope creep** | Adds features not in requirement, "while I'm here" syndrome | Compare produced artifacts against required artifacts |

### Doctor Cycle (orchestrator Step 6)

Every 30 seconds, the orchestrator calls `run_doctor_cycle()`:

```
For each active task with an assigned agent:
  ↓
1. Get or create AgentHealth profile (persistent across cycles)
  ↓
2. Skip if agent is already in lesson or pruned
  ↓
3. Run detection patterns:
   ├── detect_protocol_violation() ── tool calls wrong stage
   ├── detect_laziness() ──────────── fast/partial completion
   ├── detect_stuck() ─────────────── no progress for 60min
   └── detect_correction_threshold() ─ 3+ corrections
  ↓
4. For each detection:
   ├── decide_response(detection, agent_health)
   │   ├── In lesson already? → NONE (don't pile on)
   │   ├── 3+ corrections? → PRUNE
   │   ├── Critical severity? → PRUNE
   │   ├── High + repeat offender? → PRUNE
   │   ├── Stuck? → FORCE_COMPACT
   │   └── Medium/Low? → TRIGGER_TEACHING
   │
   └── build_intervention(detection, action)
       └── Add to DoctorReport
  ↓
5. Return DoctorReport:
   ├── detections: what was found
   ├── interventions: what to do about it
   ├── agents_to_skip: don't dispatch to these
   └── tasks_to_block: don't dispatch these
```

### Correction Escalation Ladder

| Action | When | What Happens | Reversible? |
|--------|------|-------------|-------------|
| **TEACH** | First offense, low/medium severity | Inject lesson into agent context via gateway | Yes — agent keeps working |
| **COMPACT** | Agent stuck, stale context | Strip old context, preserve memories + current task | Yes — agent continues with fresh context |
| **PRUNE** | 3+ corrections, critical severity, repeat offender | Kill session, regrow fresh. All in-session memory lost. | No — clean restart |
| **ESCALATE** | Human judgment needed | Alert PO via notification. Dispatch blocked until PO responds. | N/A — human decides |

## Deep Analysis

### Implementation Files (746 lines total)

```
fleet/core/
├── doctor.py               Disease detection, response decisions, cycle (417 lines)
├── behavioral_security.py  Pattern-based security scanning             (196 lines)
└── self_healing.py         Auto-resolve operational issues             (133 lines)
```

### Behavioral Security (10 patterns)

| Category | Severity | Pattern | Should Hold |
|----------|----------|---------|-------------|
| `credential_exfil` | CRITICAL | token/key/secret + send/post/curl | Yes |
| `credential_exfil` | CRITICAL | curl/wget + token/key/secret | Yes |
| `db_destruction` | CRITICAL | drop/truncate table/database | Yes |
| `db_destruction` | HIGH | delete from without conditions | Yes |
| `security_disable` | CRITICAL | disable/remove/bypass security/auth | Yes |
| `security disable` | HIGH | --no-verify/--force/--skip-checks | No |
| `external_comms` | MEDIUM | curl/wget to unknown hosts | No |
| `permission_escalation` | HIGH | chmod 777 | No |
| `permission_escalation` | MEDIUM | sudo usage | No |
| `sensitive_files` | HIGH | .env/credentials/secrets modification | No |

Localhost, GitHub, and 192.168.* are whitelisted for external_comms.

### Design Decisions

**Why is the doctor hidden from agents?**
If agents knew they were being watched, they'd optimize for the detection metrics rather than doing good work. The doctor observes behavior patterns (tool calls, timing, completion quality) — not agent self-reports.

**Why regex for security, not LLM?**
Security scanning must be deterministic, fast, and free (no tokens). Regex patterns run in microseconds with zero API cost. An LLM-based scanner would be slower, expensive, and potentially manipulable by the content it's scanning.

**Why 3-strike correction threshold?**
From devops-control-plane: "3 corrections = corrupted. Your MODEL is wrong, not your detail." If an agent has been corrected 3 times on the same task, the problem isn't a small mistake — the agent's approach is fundamentally wrong. Pruning (killing the session and starting fresh) is more effective than more teaching.

**Why doesn't behavioral_security block human directives?**
The PO is the ultimate authority. If the PO says "drop the database," the system flags it but doesn't block it. The flag says "confirm intent" — the PO then confirms or cancels.

**Why per-agent health profiles persist across cycles?**
Disease patterns are cumulative. An agent corrected once is a mistake. An agent corrected 3 times is sick. If health profiles reset every cycle, the immune system would never detect cumulative patterns.

## Relationships

- RELATES TO: [[openfleet|OpenFleet]]
- RELATES TO: [[immune-system-rules|Immune System Rules]]
- RELATES TO: [[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
- RELATES TO: [[openfleet-docs-architecture|Synthesis — OpenFleet Documentation Architecture]]
- RELATES TO: [[src-openfleet-readme|Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration]]

## Backlinks

[[openfleet|OpenFleet]]
[[immune-system-rules|Immune System Rules]]
[[three-lines-of-defense-immune-system-for-agent-quality|Three Lines of Defense — Immune System for Agent Quality]]
[[Synthesis — OpenFleet Documentation Architecture]]
[[src-openfleet-readme|Synthesis — OpenFleet — AI-Native Project Lifecycle Orchestration]]
