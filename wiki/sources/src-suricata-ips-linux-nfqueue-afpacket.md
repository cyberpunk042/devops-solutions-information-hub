---
title: "Synthesis: Suricata IPS/Inline Mode for Linux — NFQUEUE and Layer-2 Deployment Options"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: suricata-docs-ips-linux
    type: documentation
    url: "https://docs.suricata.io/en/latest/ips/setting-up-ipsinline-for-linux.html"
tags:
  - suricata
  - ips-mode
  - nfqueue
  - af-packet
  - dpdk
  - netmap
  - nftables
  - iptables
  - inline
  - layer-2
  - layer-3
  - root-ghostproxy
  - module
  - architectural-decision
layer: 1
---

# Synthesis: Suricata IPS/Inline Mode for Linux — NFQUEUE and Layer-2 Deployment Options

## Summary

Suricata supports five distinct IPS deployment modes on Linux, spanning two architectural families: **Layer-3 (NFQUEUE with iptables or nftables)** and **Layer-2 (AF_PACKET, DPDK, or Netmap)**. Each mode trades off configuration complexity, performance, and topological assumptions differently. The Layer-3 path routes packets through netfilter (iptables/nftables) into NFQUEUE, where Suricata inspects and returns a verdict. The Layer-2 path lets Suricata act as a transparent bridge between paired interfaces, copying and optionally dropping packets directly. For root-ghostproxy — a transparent Layer-2 bridge appliance with two Ethernet ports — **AF_PACKET IPS mode is architecturally cleanest** (no iptables/nftables rules, Suricata owns the inline path), but it conflicts with an existing br0 setup and requires dedicating two interfaces. The architectural decision must be explicit: keep br0 (NFQUEUE on br0's forward path) OR retire br0 (AF_PACKET IPS mode owns the inline path).

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | Source | docs.suricata.io chapter 23.2 (Suricata 9.0.0-dev) |
> | Sub-chapters | 23.2.1 Netfilter (NFQUEUE/iptables/nftables) · 23.2.2 Layer-2 (AF_PACKET / DPDK / Netmap) |
> | Type | documentation (Layer-1 IPS deployment instance) |
> | Maintainer | Open Information Security Foundation (OISF) |
> | Ingested | 2026-05-04 (article ingested 2026-12-04) |

## Key Insights

> [!abstract] Two architectural families: Layer-3 (NFQUEUE) and Layer-2 (AF_PACKET / DPDK / Netmap)
> Layer-3 modes route packets through netfilter (iptables/nftables) → NFQUEUE → Suricata → kernel verdict. Layer-2 modes bypass netfilter entirely; Suricata copies packets directly between paired interfaces. For a transparent-bridge appliance, Layer-2 modes are simpler and lower-overhead but require dedicating two interfaces. For a routing/firewall host, Layer-3 modes integrate with existing firewall rules.

1. **NFQUEUE + iptables — the Layer-3 classic.**
   - Build Suricata with NFQ support (`./configure --enable-nfqueue`); verify with `suricata --build-info | grep NFQ`.
   - Run with `-q 0` (queue 0 by default); multi-queue with `-q 3 -q 4 -q 5`.
   - Forwarded gateway: `sudo iptables -I FORWARD -j NFQUEUE`.
   - Host-protect: `sudo iptables -I INPUT -j NFQUEUE` + `sudo iptables -I OUTPUT -j NFQUEUE`.
   - Per-protocol/per-port filter: combine with `-p tcp --sport 80`, `-p tcp --dport 443`, etc.
   - **Failopen risk**: by default, if no userspace listener (Suricata down), netfilter DROPS queued packets. Use the `bypass` option (see #4) to convert to ACCEPT-on-no-listener.

2. **NFQUEUE + nftables — the modern Layer-3 path.** nftables hook integration:
   ```
   nft> add chain filter IPS { type filter hook forward priority 10 ; }
   nft> add rule filter IPS queue
   ```
   Mix firewall rules and IPS — the dedicated IPS chain runs after the filter chain. Per-interface filtering via `iif`/`oif` matches: `nft> add rule filter IPS iif eth0 oif eth1 queue`.

3. **NFQUEUE advanced options — `fanout` + `bypass` (load-bearing for production).**
   ```
   nft add rule filter IPS queue num 3-5 options fanout,bypass
   ```
   - `fanout`: load-balances across queues by CPU ID (instead of connection hash) — pair with one queue per CPU for best throughput.
   - `bypass`: when no listener, treat as ACCEPT (rather than DROP). **This is the failopen pattern for NFQUEUE-based IPS** — converts Suricata-down from "network outage" to "blocking disabled, traffic still flows."

4. **AF_PACKET IPS mode — the Layer-2 transparent bridge replacement.** No iptables/nftables config at all. Two interfaces with `copy-mode: ips` and reciprocal `copy-iface` settings:
   ```yaml
   af-packet:
     - interface: eth0
       threads: 1
       defrag: no
       cluster-type: cluster_flow
       cluster-id: 98
       copy-mode: ips
       copy-iface: eth1
       buffer-size: 64535
     - interface: eth1
       threads: 1
       defrag: no
       cluster-type: cluster_flow
       cluster-id: 97
       copy-mode: ips
       copy-iface: eth0
       buffer-size: 64535
   ```
   - **MTU must match** on both interfaces (copy is direct; oversized packets are dropped).
   - Any network card offloading (GRO, LRO, TSO) that creates datagrams larger than the physical layer will cause drops on transmit.
   - Set `stream.inline: auto` or `yes` so Suricata switches to blocking mode.
   - `copy-mode` values: `ips` (honors `drop` keyword) vs `tap` (no drop, acts as bridge).

5. **DPDK IPS mode — high-performance Layer-2 with CPU pinning.** Similar paired-interface setup to AF_PACKET:
   ```yaml
   dpdk:
     eal-params:
       proc-type: primary
     interfaces:
       - interface: 0000:3b:00.1
         threads: 4
         promisc: true
         checksum-checks: true
         mempool-size: 262143
         copy-mode: ips
         copy-iface: 0000:3b:00.0
         mtu: 3000
       - interface: 0000:3b:00.0
         threads: 4
         promisc: true
         checksum-checks: true
         mempool-size: 262143
         copy-mode: ips
         copy-iface: 0000:3b:00.1
         mtu: 3000
   threading:
     set-cpu-affinity: yes
     cpu-affinity:
       management-cpu-set:
         cpu: [0]
       worker-cpu-set:
         cpu: [2,4,6,8,10,12,14,16]
   ```
   - DPDK requires CPU affinity for best performance — every worker pinned to a separate CPU core not shared with other Suricata threads.
   - `copy-iface` and `mtu` must match their paired interface.

6. **Netmap IPS mode — host-stack mode for single-interface inline.** Netmap establishes RX/TX rings per interface; host-stack mode allows using a single NIC with a `^` suffix for the copy interface:
   ```yaml
   netmap:
     - interface: enp6s0f0
       threads: auto
       copy-mode: ips
       copy-iface: enp6s0f0^
   ```
   - `enp6s0f0^` is the host-stack ring; packets flow through the OS network stack, making them available to other host applications (firewall, etc.).
   - Same MTU and offloading constraints as AF_PACKET.

7. **Multiple queues and eBPF load balancing (AF_PACKET).** For multi-threaded scaling, eBPF can perform IP-pair load balancing without fragmentation:
   ```yaml
   af-packet:
     - interface: eth0
       threads: 16
       defrag: no
       cluster-type: cluster_ebpf
       ebpf-lb-file: /usr/libexec/suricata/ebpf/lb.bpf
       cluster-id: 98
       copy-mode: ips
       copy-iface: eth1
       buffer-size: 64535
   ```
   - The eBPF file `/usr/libexec/suricata/ebpf/lb.bpf` may not be present by default (see Suricata eBPF documentation).

8. **Failopen vs failclosed — a deployment-defining choice.** Source statement: "in IPS mode a crash may knock a network offline." For root-ghostproxy this is the load-bearing operational risk:
   - **NFQUEUE without `bypass`**: Suricata-down = network outage (packets dropped).
   - **NFQUEUE with `bypass`**: Suricata-down = blocking disabled, traffic flows (failopen).
   - **AF_PACKET/DPDK/Netmap**: Suricata-down = bridge inactive (packets don't traverse) — failclosed by default.
   The bridge layer MUST have explicit failopen logic (kernel-level bridge continues forwarding when Suricata is dead, or systemd-orchestrated watchdog flips bridge to direct-forward on Suricata exit) to avoid downtime of the box equals downtime of the LAN.

9. **Cluster IDs must be unique per interface.** In AF_PACKET, DPDK, or Netmap configs, each interface block must have a distinct `cluster-id`. Repeated cluster IDs cause conflicts and packet loss.

10. **Source traffic inspection scope matters.** The iptables rules determine which traffic Suricata sees:
    - Gateway scenario (forwarded traffic): `iptables -I FORWARD -j NFQUEUE` sends all routed packets.
    - Host scenario (local traffic): `iptables -I INPUT -j NFQUEUE` + `iptables -I OUTPUT -j NFQUEUE` protects the local box.
    - Combined: both FORWARD and INPUT/OUTPUT rules can coexist.

## Deep Analysis

### Layer-3 vs Layer-2 — Architectural Trade-offs

| Aspect | Layer-3 (NFQUEUE) | Layer-2 (AF_PACKET/DPDK/Netmap) |
|--------|-------------------|---------------------------------|
| Configuration | iptables/nftables rules + NFQUEUE | Suricata af-packet/dpdk/netmap config |
| Topology | Routing/firewall host | Transparent bridge between two ports |
| Performance | Kernel netfilter overhead | Direct packet copy (lower latency) |
| Failopen | `bypass` option | Requires external bridge failopen |
| Traffic scope | Filterable (port/protocol) | All traffic on paired interfaces |
| Single-interface inline | Not supported | Netmap host-stack mode (`iface^`) |

### root-ghostproxy M005 — Architectural Decision Matrix

The operator's framing: "root-ghostproxy is basically an IPS sitting in between the Edge firewall (OPNsense) and the first switch / the local network... it will also offer in the future to for instance we use this machine or another [new] one."

**Current br0 setup:**
- `enp2s0` + `enp4s0` are members of `br0`.
- Traffic flows through the Linux kernel bridge.
- Suricata cannot inline without either:
  - Removing interfaces from br0 and using AF_PACKET IPS mode (Suricata owns the bridge), OR
  - Keeping br0 and injecting NFQUEUE into the forward path.

**AF_PACKET IPS mode advantages:**
- No iptables/nftables NAT rules.
- Suricata owns the inline path.
- Lower overhead (direct packet copy).
- Transparent bridge semantics.

**AF_PACKET IPS mode disadvantages:**
- Requires dedicating two interfaces (cannot use br0).
- Suricata crash = bridge down (failclosed without external failopen).
- MTU and offloading constraints (GRO/LRO/TSO cause drops).

**NFQUEUE on br0 advantages:**
- Can keep existing br0 configuration.
- iptables rules can filter traffic scope (e.g., only TCP/443).
- `bypass` option provides failopen behavior.

**NFQUEUE on br0 disadvantages:**
- Kernel netfilter overhead.
- More complex rule management (iptables/nftables).
- Less direct control over packet flow.

### Service Dependency Chain for systemd (NFQUEUE mode)

For NFQUEUE-based IPS on a routing/firewall host:
- `suricata.service` (reads from NFQUEUE; runs as daemon)
- `iptables-nftables-rules.service` (oneshot, sets up netfilter rules on boot)

For AF_PACKET IPS mode (transparent bridge):
- `dummy-iface@polarproxytls.service` (if using PolarProxy dummy interface)
- `suricata.service` (reads from both real NIC and dummy, if present)
- `polarproxy-tcpreplay.service` (if using PolarProxy decrypted TLS forwarding)

The key insight: if using AF_PACKET IPS mode to replace br0, the bridge configuration (br0 member interfaces, STP, etc.) must be removed, and Suricata's af-packet config becomes the new inline bridge definition.

### Failopen Design Pattern

The documented risk — "in IPS mode a crash may knock a network offline" — must be addressed at the architectural layer:

**Option A: NFQUEUE with `bypass` (failopen)**
- nftables: `nft add rule filter IPS queue num 0 options bypass`
- iptables: Use NFQUEUE with `--queue-bypass` (requires newer iptables or direct nft integration).

**Option B: External bridge failopen**
- Keep AF_PACKET IPS mode but add a hardware bridge or kernel bridge that forwards when Suricata is dead.
- systemd watchdog: if Suricata exits unexpectedly, flip a hardware switch or enable bridge passthrough.

**Option C: Hybrid**
- Use NFQUEUE with `bypass` for failopen.
- Keep AF_PACKET IPS mode as an option for high-throughput segments where netfilter overhead is unacceptable.

The root-ghostproxy specification must choose explicitly. For Phase-1 transparent-bridge appliance, the recommendation is:
- Use AF_PACKET IPS mode to replace br0.
- Implement systemd-level failopen (watchdog triggers bridge passthrough if Suricata exits).
- Document the failopen behavior as a known operational constraint.

## Open Questions

1. **What is the performance ceiling for NFQUEUE vs AF_PACKET IPS mode at typical LAN rates (100 Mbps to 1 Gbps)?** The source documentation doesn't provide benchmark data; the answer requires empirical testing on the target hardware.

2. **Can br0 coexist with NFQUEUE on the forward path, or must interfaces be removed from br0 first?** Standard Linux bridging sends forwarded packets to netfilter hooks, which should allow NFQUEUE insertion. Verify with `iptables -vnL FORWARD` while br0 is active.

3. **For the transparent-bridge appliance use case, should PolarProxy run as Transparent Forward Proxy on br0's traffic (with nftables redirect tcp/443 → 10443) OR sit in path with `--connect` mode?** Architectural decision tied to br0-vs-AF_PACKET-IPS choice in this synthesis.

4. **What is the recommended MTU for AF_PACKET IPS mode when the LAN includes jumbo frames?** Suricata requires matching MTU on both paired interfaces; if the LAN uses 9000-byte frames, both interfaces must support jumbo frames and the MTU must be set accordingly.

5. **Is there a production-tested systemd failopen pattern for AF_PACKET IPS mode?** The source mentions the risk of crash taking the segment offline but doesn't provide a failopen mechanism; this must be designed as part of root-ghostproxy M005.

## Relationships

- RELATES TO: [[src-suricata|Synthesis: Suricata IDS/IPS/NSM engine]]
- RELATES TO: [[src-suricata-install-quickstart|Synthesis: Suricata install + quickstart (Layer-1 instance)]]
- RELATES TO: [[src-suricata-yaml-config|Synthesis: Suricata.yaml master configuration (navigation + key sections)]]
- RELATES TO: [[src-polarproxy|Synthesis: PolarProxy TLS decryption proxy]]
- RELATES TO: [[root-ghostproxy-m005-first-specialized-feature-module|M005 — First specialized feature module]]
- RELATES TO: [[root-ghostproxy-sfif-rollout-and-second-brain-integration-2026-05|Epic — root-ghostproxy SFIF Rollout]]

## Backlinks

[[src-suricata|Synthesis: Suricata IDS/IPS/NSM engine]]
[[src-suricata-install-quickstart|Synthesis: Suricata install + quickstart (Layer-1 instance)]]
[[src-suricata-yaml-config|Synthesis: Suricata.yaml master configuration (navigation + key sections)]]
[[Synthesis: PolarProxy TLS decryption proxy]]
[[M005 — First specialized feature module]]
[[Epic — root-ghostproxy SFIF Rollout]]
