---
title: "Ground-truth probe 2026-12-30 (hub-evolve, lane 1) — selfdef runbook family: procedure content verified live, but the alert-firing deployment context has drifted since 2026-06/07 authorship (no selfdefd unit on this host, no Prometheus server; sovereign guardian/perimeter/scheduler API hosts run instead)"
type: note
domain: log
layer: 2
status: synthesized
confidence: high
created: 2026-12-30
updated: 2026-12-30
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh). Read-only probes only: systemctl, pgrep, file reads in ~/selfdef (git HEAD 520b94dc, 2026-07-19), /etc/systemd, node_exporter textfile dir. No mutation anywhere; sovereign-os read-only per hub rule 1."
sources:
  - id: probe-selfdef-runbook-deployment-2026-12-30
    type: observation
    file: "read-only probes 2026-12-30: systemctl list-units/is-active/cat (selfdefd, sovereign-guardian-*, sovereign-perimeter-api, sovereign-scheduler-api, sovereign-ms022-sse-quota-api, sovereign-selfdef-sync); /usr/local/bin/guardian-core header; ~/selfdef packaging/systemd + crates + alert template; ss -tln; /etc/selfdef presence"
    description: "Findings recorded below."
tags: [evidence-log, ground-truth, runbooks, selfdef, deployment-reality, guardian-core, prometheus, alerting, "2026-12-30", evolution-agent]
---

# Ground-truth probe — selfdef runbook family vs live deployment (2026-12-30)

## Summary

Lane-1 stale-knowledge refresh target: the ~29 `wiki/runbooks/*` pages last
updated 2026-05-20…2026-07-02. This probe verifies (a) whether the runbook
**procedure content** still matches the selfdef code, and (b) whether the
**deployment context** the runbooks assume still exists on ai-workstation.

**(a) Procedure content — HOLDS.** Spot-verified `responder-circuit-breaker-tripped`
and `metrics-responder-lag` against `~/selfdef` (HEAD 520b94dc, 2026-07-19):

- `selfdef_responder_ratecap_tripped_total` exists as the dedicated counter
  (crates/selfdef-responder/src/lib.rs `ratecap_tripped_counter`, wired in
  daemon main.rs `with_ratecap_counter` / `set_responder_ratecap_tripped_source`).
- `[responder].max_destructive_actions_per_min` still defaults to `0` (no cap;
  opt-in) — selfdef-config src/lib.rs:1851,1900.
- Journal line `destructive-action rate cap reached (circuit breaker)` verbatim
  at responder lib.rs:564.
- `SelfdefResponderCircuitBreakerTripped` alert still keys on
  `increase(selfdef_responder_ratecap_tripped_total[10m]) > 0`
  (selfdef.yml.template:343-350) — the F-2026-114 split is intact; F-2026-114
  row still `fixed` in docs/review/99-findings-ledger.md.
- `metrics-responder-lag` claims verified: `selfdef_responder_lag_events_total`
  (metrics.rs), `[bus] inproc_capacity` default 4096 (config lib.rs:750),
  `SelfdefResponderBusLag` alert (template:300), and its runbook_url already
  points at wiki/runbooks/metrics-responder-lag.md — the hub is a shipped
  carrier for the upstream alerts, confirming the runbooks are load-bearing.

**(b) Deployment context — DRIFTED since authorship.** The runbooks were written
for a full selfdef daemon deployment with Prometheus/Alertmanager. On
ai-workstation as of 2026-12-30:

- **No `selfdefd.service` unit exists** (`systemctl status selfdefd` → unit not
  found; no selfdefd/responder unit in any unit-file dir). The packaging unit
  ships in the repo (`~/selfdef/packaging/systemd/selfdefd.service`,
  ExecStart=/usr/bin/selfdefd --config /etc/selfdef/selfdef.toml) but was never
  installed here: `/usr/bin/selfdefd` and `/etc/selfdef/` do not exist.
- **No Prometheus server / Alertmanager** on the host (no :9090/:9093/:9093
  listeners; only `prometheus-node-exporter` on :9100). So the alert expressions
  the runbooks key on have **no firing path on this host** — the runbooks are
  procedure-ready but currently dormant here.
- What IS running is the sovereign-os guardian/perimeter family:
  `sovereign-guardian-core.service` (active; ExecStart=/usr/local/bin/guardian-core,
  a **Python** Tetragon-socket event loop, NOT the selfdef Rust daemon — master
  spec § 10 "Native Guardian Event Loop", podman-kill armed, audit log
  /mnt/vault/context/security_audit.log), plus read-only API hosts
  sovereign-guardian-api (:D-27), sovereign-perimeter-api (:D-28),
  sovereign-scheduler-api (:D-29), sovereign-selfdef-management-api (:D-25),
  sovereign-ms022-sse-quota-api (selfdef /metrics proxy endpoint), and
  tetragon.service itself.
- `sovereign-selfdef-sync.timer` runs weekly (Sun 05:30 EST + up to 30m jitter,
  Persistent) — last fired 2026-12-27; it only git-fetches the selfdef checkout
  (report-only by default; apply gated behind
  SOVEREIGN_OS_CONFIRM_SELFDEF_SYNC=YES).

## Why this matters

The stale `updated:` dates on the runbook family are NOT evidence of wrong
procedures — the code they anchor to is unchanged and verified. The honest
refresh is a **dated deployment-reality banner** so an operator arriving via an
alert (or via this hub) on a box like ai-workstation immediately knows:
(1) the procedure content is verified current against selfdef HEAD 520b94dc;
(2) on this host there is no selfdefd and no Prometheus, so the alert cannot
fire here — the live autonomous-breaker carrier is sovereign guardian-core
(python), which has its own runbook family; (3) journalctl -u selfdefd /
/etc/selfdef/selfdef.toml paths in the runbooks apply only where the daemon is
installed.

## Layered edits applied this run

- Dated 2026-12-30 verification banner + this log as frontmatter source +
  `updated:` stamp on: `wiki/runbooks/responder-circuit-breaker-tripped.md`,
  `wiki/runbooks/metrics-responder-lag.md`, `wiki/runbooks/metrics-ingest-lag.md`,
  `wiki/runbooks/metrics-correlator-lag.md` (same mechanism verified), and
  `wiki/runbooks/_index.md` (one line in the index; all prior content retained).
- No deletions, no content superseded — banner-only annotation (adding ≠
  discarding). The remaining ~25 stale-dated runbooks are candidates for the
  same one-line treatment in future runs; none was found factually wrong.

## Verbatim operator words carried

None new this run. Standing rule honored: *"next time that happens you need to
have searched online first"* — not triggered: every entity checked
(counter names, config keys, alerts) was verified locally against source.