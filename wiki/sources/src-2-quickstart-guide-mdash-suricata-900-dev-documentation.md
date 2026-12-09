---
title: "Synthesis: Suricata 9.0.0-dev quickstart guide"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: suricata-900-dev-quickstart
    type: documentation
    url: "https://docs.suricata.io/en/latest/quickstart.html"
tags:
  - suricata
  - quickstart
  - ids
  - ips
  - ubuntu
  - debian
  - layer-1
  - network-security
  - suricata-9
layer: 1
---

# Synthesis: Suricata 9.0.0-dev quickstart guide

## Summary

Distills the official Suricata 9.0.0-dev `quickstart.html` documentation into the concrete commands, config edits, and verification steps needed to bring up a working Suricata IDS/IPS on Debian/Ubuntu. This is a Layer-1 instance for root-ghostproxy's M005 Suricata module work — the real `apt`/`suricata-update`/`systemctl` commands, the real `suricata.yaml` af-packet interface snippet, the real test alert (SID 2100498), and the real `eve.json | jq` patterns. The canonical reference for the install+quickstart path remains `src-suricata-install-quickstart.md`; this page captures the 9.0.0-dev-specific version for precise version alignment.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `docs.suricata.io/en/latest/quickstart.html` |
> | Suricata version target | 9.0.0-dev (development branch) |
> | Type | documentation (quickstart instance) |
> | Maintainer | Open Information Security Foundation (OISF) |
> | Built with | Sphinx + Read the Docs theme |
> | Ingested | 2026-12-04 |

## Key Insights

> [!abstract] Canonical quickstart path: Ubuntu PPA first, then adapt for Debian
> The quickstart assumes a recent Ubuntu release because the official OISF PPA is the easiest path. For Debian 13 (root-ghostproxy's host), use Debian official packages or backports instead of the PPA.

1. **Ubuntu PPA quickstart path is the quoted default:**
   ```
   sudo apt-get install software-properties-common
   sudo add-apt-repository ppa:oisf/suricata-stable
   sudo apt update
   sudo apt install suricata jq
   ```
   `jq` is recommended because Suricata's `eve.json` is the canonical structured output.

2. **Debian 13 path differs — no Ubuntu PPA.** From `src-suricata-install-quickstart.md`, Debian 13 should use either Debian official packages or backports. The quickstart does not detail the Debian-specific install; follow-up via `3.2.2` (Debian official+backports) in the install docs.

3. **Minimum `suricata.yaml` edits:**
   - Set `HOME_NET` (includes RFC 1918 by default; add local networks if needed).
   - Configure the af-packet interface (e.g. `enp1s0`) with cluster settings.
   ```yaml
   af-packet:
     - interface: enp1s0
       cluster-id: 99
       cluster-type: cluster_flow
       defrag: yes
       tpacket-v3: yes
   ```

4. **Rule management via `suricata-update`:**
   - Default: `sudo suricata-update` fetches ET Open ruleset.
   - Install path: `/var/lib/suricata/rules/suricata.rules`.
   - The default `suricata.yaml`'s `rule-files:` points at `suricata.rules`.

5. **Verification commands:**
   - `sudo suricata --build-info` — shows compile-time flags.
   - `sudo systemctl status suricata` — service state.
   - `sudo tail /var/log/suricata/suricata.log` — startup log; success = all threads initialized, engine started.
   - `sudo tail -f /var/log/suricata/stats.log` — runtime stats every 8s.
   - `sudo tail -f /var/log/suricata/eve.json | jq 'select(.event_type=="alert")'` — alert stream.

6. **IDS smoke test alert (canary rule):**
   - SID 2100498 from ET Open ruleset.
   - Rule: `alert ip any any -> any any (msg:"GPL ATTACK_RESPONSE id check returned root"; content:"uid=0|28|root|29|"; classtype:bad-unknown; sid:2100498; rev:7; ...)`
   - Trigger: `curl http://testmynids.org/uid/index.html`
   - Watch: `sudo tail -f /var/log/suricata/fast.log`

> [!warning] The quickstart shows IDS mode; root-ghostproxy needs IPS mode
> This quickstart configures Suricata in IDS mode (passive). For root-ghostproxy's inline bridge deployment (M005), IPS mode configuration lives in chapter 23 ("IPS Mode") — not covered here. Do not deploy inline until the IPS topology and af-packet IPS peer-pair configuration are ingested separately.

## Operational scaffold notes for root-ghostproxy M005

If M005 picks Suricata-first:

- **Install path** — Debian 13 official packages are simplest. Verify version is recent enough (Suricata 7.x+ for current rules format). If too old, build from source with `--prefix=/usr --sysconfdir=/etc --localstatedir=/var --disable-gccmarch-native` for FHS-standard layout.
- **Rust toolchain** — confirm rustup + cbinden on the build host before attempting source build.
- **suricata.yaml edits** — interface set to `br0` (or per-physical with af-packet peering); `HOME_NET` reflects LAN segments; runmode set per IPS chapter.
- **Rule sync** — `suricata-update` initial run via install.sh; subsequent runs via systemd timer (e.g. daily at 03:00).
- **Smoke test** — SID 2100498 + `curl testmynids.org/uid/index.html` is the standard verification command.
- **IPS mode** — NOT covered by this synthesis; ingest chapter 23 before M005 design.

## Open Questions (ingestion-level, not module-level)

- Suricata IPS Mode chapter (23) — not yet ingested. M005 design blocker for Suricata-first path.
- Suricata Configuration chapter (12) — `suricata.yaml` master config schema — needed for any non-trivial deployment beyond quickstart.
- Suricata EVE JSON Output reference — schema of every `event_type` — needed for downstream tooling (Loki, Elasticsearch, custom log shippers).
- Debian-specific package install instructions (doc page behind link `3.2.2`) — needed for clean install on Debian 13.
- `suricata-update` CLI reference — for non-default ruleset choices and ruleset filtering.

## Relationships

- BUILDS ON: [[src-suricata|Suricata source-synthesis (Layer 0)]]
- BUILDS ON: [[src-suricata-install-quickstart|Synthesis: Suricata install + quickstart (Layer-1 instance)]]
- USED BY: [[root-ghostproxy-m005-first-specialized-feature-module|M005 — First specialized feature module]]
- RELATES TO: [[src-polarproxy|PolarProxy synthesis]]

## Backlinks

[[Suricata source-synthesis (Layer 0)]]
[[src-suricata-install-quickstart|Synthesis: Suricata install + quickstart (Layer-1 instance)]]
[[M005 — First specialized feature module]]
[[PolarProxy synthesis]]
