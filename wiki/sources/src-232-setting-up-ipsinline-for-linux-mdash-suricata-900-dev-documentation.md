---
title: "Synthesis: Setting up IPS/inline for Linux with Suricata"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-10
updated: 2026-12-10
sources:
  - id: suricata-ips-linux-setup
    type: documentation
    url: "https://docs.suricata.io/en/latest/ips/setting-up-ipsinline-for-linux.html"
tags:
  - suricata
  - ips
  - inline
  - network-security
  - netfilter
  - iptables
  - nftables
  - af-packet
  - dpdk
  - netmap
  - layer-1
layer: 1
---

# Synthesis: Setting up IPS/inline for Linux with Suricata

## Summary

A practical guide to deploying Suricata in inline IPS (Intrusion Prevention System) mode on Linux, covering three major infrastructure approaches: Netfilter (iptables/nftables) for Layer-3 inline, and Layer-2 modes via AF_PACKET, DPDK, and Netmap. The guide is essential for root-ghostproxy's M005 Suricata-first deployment path, providing concrete commands, configuration snippets, and topology guidance for each approach.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | `docs.suricata.io/en/latest/ips/setting-up-ipsinline-for-linux.html` |
> | Suricata version target | 9.0.0-dev (development branch) |
> | Type | documentation (IPS setup guide) |
> | Maintainer | Open Information Security Foundation (OISF) |
> | Built with | Sphinx + Read the Docs theme |
> | Ingested | 2026-12-10 |

## Key Insights

> [!abstract] IPS requires two interfaces or a copy-mode configuration — no single-interface inline
> Inline IPS cannot work with a single interface; it needs either a pair of physical interfaces (one for inbound, one for outbound) or a host-stack mode that copies and transmits on the same interface. The mode selection determines the topology and required configuration.

1. **Netfilter (iptables/nftables) IPS at Layer-3:**
   - Requires Suricata compiled with NFQ support (`suricata --build-info` must list NFQ).
   - Run with `-q` to specify queue numbers: `sudo suricata -c /etc/suricata/suricata.yaml -q 0`.
   - **iptables example** (gateway scenario):
     ```bash
     sudo iptables -I FORWARD -j NFQUEUE
     sudo iptables -I INPUT -j NFQUEUE
     sudo iptables -I OUTPUT -j NFQUEUE
     ```
   - **iptables filtering** (TCP only, port 80):
     ```bash
     sudo iptables -I INPUT -p tcp --sport 80 -j NFQUEUE
     sudo iptables -I OUTPUT -p tcp --dport 80 -j NFQUEUE
     ```
   - IPv6 uses `ip6tables` instead of `iptables`.
   - **nftables** requires a dedicated chain:
     ```nft
     add chain filter IPS { type filter hook forward priority 10; }
     add rule filter IPS queue
     ```

2. **NFQUEUE advanced options (iptables/nftables):**
   - **Load balancing**: queue `num 3-5` distributes across queues 3–5.
   - **fanout**: uses CPU ID instead of connection hash for mapping packets → queues (improves multi-core scaling).
   - **bypass**: packet moves on to next table if no userspace listener (prevents downtime when Suricata is down but disables blocking).

3. **AF_PACKET IPS mode (Layer-2 bridge):**
   - No iptables/nftables rules needed; Suricata copies packets between a pair of interfaces.
   - Requires two physical interfaces (e.g., eth0, eth1); Suricata acts as a transparent bridge.
   - Configuration via `af-packet` block in `suricata.yaml`:
     ```yaml
     af-packet:
       - interface: eth0
         cluster-id: 98
         copy-mode: ips
         copy-iface: eth1
       - interface: eth1
         cluster-id: 97
         copy-mode: ips
         copy-iface: eth0
     ```
   - **Critical constraints**: MTU must match on both interfaces; disable GRO/LRO/TSO offloading.

4. **DPDK IPS mode (high-performance Layer-2):**
   - Similar to AF_PACKET: pair of interfaces, packets copied from one to the other.
   - Requires DPDK userspace driver binding for NICs.
   - Example NIC pair configuration:
     ```yaml
     dpdk:
       eal-params: proc-type: primary
       interfaces:
         - interface: 0000:3b:00.1
           copy-mode: ips
           copy-iface: 0000:3b:00.0
         - interface: 0000:3b:00.0
           copy-mode: ips
           copy-iface: 0000:3b:00.1
     ```
   - Requires CPU affinity per worker thread for best performance.

5. **Netmap IPS mode (kernel-bypass, Layer-2):**
   - Uses pairs of interfaces (or host-stack mode with `^` suffix for same-interface bridging).
   - Host-stack mode allows other OS apps to see the same packets after Suricata.
   - Example with host-stack (single interface):
     ```yaml
     netmap:
       - interface: enp6s0f0
         copy-mode: ips
         copy-iface: enp6s0f0^
     ```

> [!warning] stream.inline must be set to `auto` or `yes` for blocking
> In all IPS modes, Suricata will not drop packets unless `stream.inline` is enabled in `suricata.yaml`. The documentation explicitly recommends `auto` as default.

> [!tip] Copy-mode semantics
> `copy-mode: ips` honors Suricata's `drop` keyword and blocks matching packets; `copy-mode: tap` allows packets to continue (passive monitoring, no blocking).

## Deep Analysis

### 1. Netfilter vs. AF_PACKET tradeoffs

| Aspect | Netfilter (iptables) | AF_PACKET |
|--------|---------------------|-----------|
| Layer | Layer-3 (IP routing path) | Layer-2 (Ethernet bridge) |
| Dependencies | Standard Linux netfilter | Kernel af-packet support |
| Complexity | Requires iptables/nft rules | Pure Suricata config |
| Performance | Moderate (netfilter hook overhead) | High (kernel bypass) |
| Use case | Gateway protecting downstream hosts | Transparent inline bridge |

For root-ghostproxy's likely M005 gateway deployment, Netfilter is simpler to prototype; AF_PACKET is better for a high-throughput transparent bridge.

### 2. Multi-queue scaling

The pipeline supports multi-queue load balancing (e.g., `queue num 3-5`). To match, Suricata must be invoked with multiple `-q` options:
```bash
sudo suricata -q 3 -q 4 -q 5
```
Or with `fanout`:
```bash
sudo suricata -q 3 -q 4 -q 5 -q 6 fanout
```
Each queue can be processed by a separate Suricata worker thread, scaling across CPU cores.

### 3. Interface MTU alignment (AF_PACKET & Netmap)

MTU mismatch causes dropped packets. If upstream devices send jumbo frames (9000 bytes) and the interfaces only support 1500-byte MTU, packets are truncated or dropped silently. Verify with:
```bash
ip link show eth0
ip link show eth1
```
Set MTU identically on both pair members:
```bash
sudo ip link set dev eth0 mtu 1500
sudo ip link set dev eth1 mtu 1500
```

### 4. Host-stack mode caveats (Netmap)

Host-stack mode (`enp6s0f0^`) allows Suricata to inspect and forward packets while other OS services (e.g., firewall, SSH, DNS) also receive them. This is useful for:
- Running both IPS and IDS on the same interface
- Testing without full bridge topology
- Integrating with other host-based security tools

## Open Questions

- **Production-grade fail-open design**: How to configure the gateway so traffic flows even if Suricata crashes? NFQUEUE's `bypass` helps, but is there a systemd-level health check + fallback routing?
- **Rule sync in IPS mode**: Does `suricata-update` safely apply new rules while the IPS is inline, or does it require a restart that briefly breaks connectivity?
- **Hardware offload compatibility**: Which NIC offloads (GRO, LRO, TSO, checksum offload) must be disabled for each IPS mode to avoid silent drops?
- **Firewall coexistence**: How to coordinate iptables/nftables rules (stateful session tracking) with Suricata's IPS blocking to avoid rule ordering conflicts?
- **Performance tuning**: What are the recommended thread counts, ring buffer sizes, and memory pools for each IPS mode under typical firewall throughput (e.g., 1Gbps vs 10Gbps)?

## Relationships

- BUILDS ON: [[src-suricata|Suricata source-synthesis (Layer 0)]]
- BUILDS ON: [[src-suricata-install-quickstart|Synthesis: Suricata install + quickstart (Layer-1 instance)]]
- BUILDS ON: [[src-suricata-yaml-configuration|Synthesis: Suricata YAML configuration (Layer-1)]]
- USED BY: [[root-ghostproxy-m005-first-specialized-feature-module|M005 — First specialized feature module]]
- RELATES TO: [[src-polarproxy|PolarProxy synthesis]]

## Backlinks

[[Suricata source-synthesis (Layer 0)]]
[[src-suricata-install-quickstart|Synthesis: Suricata install + quickstart (Layer-1 instance)]]
[[Synthesis: Suricata YAML configuration (Layer-1)]]
[[M005 — First specialized feature module]]
[[PolarProxy synthesis]]
