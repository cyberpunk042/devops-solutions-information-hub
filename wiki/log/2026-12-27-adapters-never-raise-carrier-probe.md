---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Pattern: Adapters Never Raise — canonical evidence-base project (devops-control-plane) absent from host; the four Research-Wiki carriers re-verified LIVE and raise-free; pattern now has a same-named structural echo in BOTH ultimate solutions (sovereign-os Receipt crate + selfdef DeliveryReceipt/DispatchOutcome)"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh)"
sources:
  - id: probe-devops-control-plane-absent-2026-12-27
    type: observation
    file: "wiki/config/sister-projects.yaml (devops-control-plane entry) + direct ls 2026-12-27"
    description: "The pattern's canonical source (devops-control-plane docs/ADAPTERS.md, 'Adapters never raise exceptions. All failures are captured in the Receipt.') names a project whose repo is ABSENT from ai-workstation (~/devops-control-plane does not exist — verified by direct ls 2026-12-27; sibling repos ~/openfleet, ~/devops-expert-local-ai, ~/openarms likewise absent). The registry entry for devops-control-plane still carries NO deprecation annotation, unlike openarms/openfleet/aicp (status: deprecated, annotated 2026-12-23/26) — retirement status is operator-unclear; the ADAPTERS.md quotation survives only in the hub's own source syntheses (wiki/sources/src-devops-control-plane-*). Historical claims attributed to control-plane are April history, unverifiable against a live carrier."
  - id: probe-wiki-carriers-raise-free-2026-12-27
    type: observation
    file: "tools/integrations.py, tools/validate.py, tools/mcp_server.py, tools/sister_project.py (direct grep + read 2026-12-27)"
    description: "All four Research-Wiki carrier instances re-verified LIVE and raise-free on system python3: integrations.py has 0 'raise' occurrences — every boundary path returns {ok: False, error: ...} dicts (missing-binary line 77, timeout line 90, OSError line 92; NotebookLM wrapper identical shape lines 234-249); validate.py validate_page() returns {errors, warnings} with 0 raises; mcp_server.py 0 raises; sister_project.py 0 raises with inline error dicts (lines 464-468 path-escape/not-found/not-a-file, 499 directory-not-found, 508 per-file error entries). The pattern's hub-side instances are not merely preserved — they are actively load-bearing (every pipeline post run depends on validate.py's never-raise contract)."
  - id: probe-sovereign-os-receipt-crate-2026-12-27
    type: observation
    file: "~/sovereign-os/crates/sovereign-cockpit-operation-receipt/src/lib.rs + cockpit-wasm/Cargo.toml + cockpit-wasm/src/bridges.rs (read 2026-12-27)"
    description: "Convergence evidence beyond the page's five-project list: sovereign-os (ultimate solution #1) ships sovereign-cockpit-operation-receipt — Receipt{id, action, Outcome{Success/Failure(err)}, ts_ms} with record_success/record_failure append semantics, bounded capacity, failures() filter — a same-named, same-shaped structured-result type at operation boundaries, wired into the cockpit UI via cockpit-wasm bridges.rs (operation_receipt_validate bridge). The 'Receipt' vocabulary the pattern took from devops-control-plane has re-emerged independently in the ecosystem's successor project."
  - id: probe-selfdef-outcome-enums-2026-12-27
    type: observation
    file: "~/selfdef/crates/selfdef-notifier-engine/src/dispatcher.rs + selfdef-notifier-orchestrator/src/lib.rs + selfdef-hardware/src/lib.rs (read 2026-12-27)"
    description: "Second ultimate solution (selfdef) shows the same structural shape in Rust idiom: DispatchOutcome{Delivered{channel} | PersistedButAllChannelsFailed(ChannelError) | PersistFailed(EngineError)} — failures as matchable data variants with diagnostics, not exception spew; DeliveryReceipt{native_message_id} as the channel-boundary success payload; the hardware crate documents 'absent kernel surfaces produce None fields, never panic' as an explicit crate-level contract. Note the honest boundary case: selfdef-daemon's DispatcherAdapter::notify maps DispatchOutcome failures INTO Err(NotifierError::Http(...)) at the daemon boundary — the structured outcome is consumed as data internally and re-typed at the outermost process edge, which matches the pattern's own rule 3 (pattern applies at the boundary, not everywhere)."
tags: [probe, ground-truth, adapters-never-raise, failure-as-data, receipt-pattern, convergence, sovereign-os, selfdef, evolution-agent]
---

# Ground-truth probe 2026-12-27 — Adapters Never Raise (carrier verification)

> [!info] Read-only probe. Evidence log for the layered 2026-12-27 update on
> [[adapters-never-raise-failure-as-data-at-integration-boundaries|Adapters Never Raise — Failure As Data at Integration Boundaries]].
> No hub content was mutated by this probe; it only read.

## Summary

The pattern page's five-instance convergence list needed ground-truth
re-verification because its canonical evidence-base project
(devops-control-plane) is absent from this host. Result: (1) the canonical
control-plane quotation survives only in hub-side syntheses — its repo
(like OpenFleet/AICP/OpenArms) does not exist on ai-workstation, and the
registry entry carries no deprecation annotation yet (operator-unclear
status, surfaced not decided); (2) all four Research-Wiki carrier instances
re-verified LIVE and raise-free (0 `raise` occurrences across
integrations.py / validate.py / mcp_server.py / sister_project.py — every
boundary path returns structured error dicts); (3) new convergence evidence:
BOTH ultimate solutions independently carry the same structural shape —
sovereign-os ships a literal `Receipt{id, action, Outcome{Success/Failure}}`
type (sovereign-cockpit-operation-receipt, wired into cockpit-wasm), and
selfdef uses failure-as-data outcome enums (DispatchOutcome,
DeliveryReceipt) plus explicit "never panic" crate contracts. The
pattern's structural claim is now stronger than at April synthesis: the
convergent set has grown, even as two of its five original carriers left
the machine.

## Findings

### 1. Canonical carrier (devops-control-plane) — absent, status operator-unclear

- `~/devops-control-plane` does not exist (direct ls, 2026-12-27). Same for
  `~/openfleet`, `~/devops-expert-local-ai`, `~/openarms` — the whole April
  ecosystem was on a retired machine layout (WSL→bare-metal migration arc).
- `wiki/config/sister-projects.yaml`: openarms (2026-12-23), openfleet and
  aicp (2026-12-26) carry `status: deprecated` annotations;
  devops-control-plane carries NO status field and its `auto_connect: false`
  comment still reads "PENDING operator authorization". Whether control-plane
  is retired (like its siblings) or merely not-installed is a question for
  the operator — this probe does not decide it.
- Consequence: the page's axiom quotation ("Adapters never raise exceptions.
  All failures are captured in the Receipt.") is hub-retained knowledge from
  April-2026 reads of docs/ADAPTERS.md, not live-verifiable ground truth
  today. It is still quoted correctly as history.

### 2. Hub-side carriers — all four LIVE and raise-free

Verified 2026-12-27 by direct grep + read of the four files:

| Carrier | raises | Failure shape |
|---|---|---|
| `tools/integrations.py` (Obsidian + NotebookLM) | 0 | `{ok: False, error}` for missing binary / timeout / OSError; grep fallback returns `{ok: True, ..., fallback: True}` |
| `tools/validate.py` (`validate_page`) | 0 | `{errors: [...], warnings: [...]}`, each issue `{code, message, field?}` |
| `tools/mcp_server.py` | 0 | JSON payloads; errors as dicts |
| `tools/sister_project.py` | 0 | inline `{"error": ...}` entries (path-escape, not-found, not-a-file, per-file read errors) |

These are load-bearing, not decorative: every `pipeline post` run gates on
validate.py's aggregated error lists, and every hub-evolve/research agent
run depends on the sister_project/MCP surfaces returning data.

### 3. Convergence has grown — both ultimate solutions carry the shape

- **sovereign-os**: `crates/sovereign-cockpit-operation-receipt` —
  `Receipt { id, action, Outcome::{Success, Failure(String)}, ts_ms }`,
  `record_success`/`record_failure` append, bounded capacity dropping
  oldest, `failures()` filter; exposed to the cockpit UI through
  `cockpit-wasm/src/bridges.rs` (`operation_receipt_validate`). The
  control-plane vocabulary ("Receipt") re-emerged in the successor project
  as an independent convergence point.
- **selfdef**: `DispatchOutcome::Delivered | PersistedButAllChannelsFailed
  (ChannelError) | PersistFailed(EngineError)` — every failure mode is a
  matchable data variant carrying its diagnostic; `DeliveryReceipt
  {native_message_id}` at the channel boundary; `selfdef-hardware`
  documents "absent kernel surfaces produce `None` fields, never panic" as
  a crate-level contract. Honest boundary note: `DispatcherAdapter::notify`
  re-types outcome failures as `Err(NotifierError::Http(...))` at the
  daemon's outermost edge — consistent with the pattern's own rule 3
  (boundary functions have the total type; inner layers may propagate).

## Verdict

- Pattern verdict: **HOLD — strengthened.** The structural claim survives
  the ecosystem migration; the convergent set now spans the hub (Python),
  sovereign-os (Rust Receipt), and selfdef (Rust outcome enums).
- Evidence-base caveat: two of the page's five original carriers
  (devops-control-plane canonical form, OpenFleet immune-system detection)
  are absent from this host — those instances are April history, retained
  as historical record per adding≠discarding.
- Registry question surfaced for the operator (not decided here): should
  `devops-control-plane` in `sister-projects.yaml` receive the same
  `status: deprecated` annotation as openfleet/aicp, given its repo is
  absent from ai-workstation?