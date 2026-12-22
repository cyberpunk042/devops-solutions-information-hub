---
title: "Suricata IPS/inline Setup for Linux"
aliases:
  - "Synthesis — 23.2. Setting up IPS/inline for Linux — Suricata 9.0.0-dev documentation"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: 232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation
    type: article
    url: https://docs.suricata.io/en/latest/ips/setting-up-ipsinline-for-linux.html
    file: raw/articles/232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation.md
    title: "23.2. Setting up IPS/inline for Linux — Suricata 9.0.0-dev documentation"
    ingested: 2026-05-04
tags:
  - suricata
  - ips
  - inline
  - netfilter
  - nfqueue
  - nftables
  - iptables
  - af-packet
  - dpdk
  - netmap
  - network-security
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]]"
      - "[[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]]"
---

## Summary

Official guide for running Suricata in inline IPS mode on Linux, covering the two main families of approaches: Netfilter-based queueing (iptables/NFQUEUE and nftables at layer 3) and layer-2 inline copying via AF_PACKET, DPDK, or Netmap capture methods. Details queue routing rules, load-balanced multi-queue fanout with the `bypass` option, paired-interface `copy-mode: ips` configurations, MTU/offload constraints, `stream.inline` blocking requirements, and eBPF load balancing for multi-threaded AF_PACKET IPS.

> [!info] Source reference card
> - **Source:** Suricata 9.0.0-dev documentation, chapter 23.2 (OISF)
> - **URL:** https://docs.suricata.io/en/latest/ips/setting-up-ipsinline-for-linux.html
> - **Subject:** Inline IPS deployment on Linux (Netfilter, AF_PACKET, DPDK, Netmap)
> - **Key decision:** Netfilter queueing for L3 gateway/host protection vs. layer-2 copy-mode IPS for bridge-style inline placement

## Setting up IPS with Netfilter (Layer 3)

Prerequisite: compile Suricata with NFQ support and verify with `suricata --build-info` that NFQ is listed. Run Suricata with the `-q` option selecting queue number(s), e.g.:

```bash
sudo suricata -c /etc/suricata/suricata.yaml -q 0
```

### Iptables configuration

First decide which traffic to inspect — two scenarios (combinable):

| Scenario | Use case | Chain |
|----------|----------|-------|
| `forward` | Suricata is a gateway protecting computers behind it | `FORWARD` |
| `host` | Suricata protects the computer it runs on | `INPUT` + `OUTPUT` |

Simplest gateway rule — all forwarded traffic goes to Suricata:

```bash
sudo iptables -I FORWARD -j NFQUEUE
```

Host scenario:

```bash
sudo iptables -I INPUT -j NFQUEUE
sudo iptables -I OUTPUT -j NFQUEUE
```

Queue numbers can be specified (default 0). Selection filters narrow what is inspected, e.g. TCP only (`-p tcp`) or traffic on/out of port 80 (`--sport 80` / `--dport 80`). Verify with `sudo iptables -vnL` (packet counters show if rules match). For IPv6, prefix all commands with `ip6tables`; both families can run simultaneously. Multi-interface gateway example:

```bash
sudo iptables -I FORWARD -i eth0 -o eth1 -j NFQUEUE
sudo iptables -I FORWARD -i eth1 -o eth0 -j NFQUEUE
```

> [!warning] Stopping Suricata cuts traffic
> If Suricata is stopped while NFQUEUE rules remain, queued traffic does not pass. To restore normal internet operation, first delete all iptables rules (`sudo iptables -F`).

### NFtables configuration

NFtables lets firewall rules and IPS coexist by creating a dedicated IPS chain evaluated after the firewalling rules. With a main table named `filter`:

```
nft > add chain filter IPS { type filter hook forward priority 10 ;}
```

Queue all forwarded packets: `nft > add rule filter IPS queue`, or restrict to an interface pair (`iif eth0 oif eth1 queue` plus the reverse direction).

### NFQUEUE advanced options

Full queuing syntax:

```
nft add rule filter IPS queue num 3 - 5 options fanout , bypass
```

This sends matching packets to 3 load-balanced queues (3 through 5); on the Suricata side specify each queue: `suricata -q 3 -q 4 -q 5`. Two options:

- **`fanout`** — with load balancing, maps packets to queues by CPU ID instead of connection hash; improves performance when there is one queue per CPU (requires queue count > 1).
- **`bypass`** — by default, packets destined for a Netfilter queue with no listening userspace program are dropped. With `bypass`, the queue rule behaves like ACCEPT when nothing is listening, so the link stays up even if Suricata is down — at the cost of losing blocking while Suricata is not running.

## Setting up IPS at Layer 2

### AF_PACKET IPS mode

AF_PACKET supports an IPS/Tap copy mode: no iptables/nftables configuration is needed — Suricata copies packets from one interface to the other. Two network interfaces must be dedicated. Example IPS between `eth0` and `eth1`:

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
    cluster-id: 97
    defrag: no
    cluster-type: cluster_flow
    copy-mode: ips
    copy-iface: eth0
    buffer-size: 64535
```

> [!warning] AF_PACKET IPS constraints
> - MTU on both interfaces must be equal — the copy is direct and oversized packets are dropped by the kernel.
> - Set different `cluster-id` values on both interfaces to avoid conflict.
> - NIC offloads creating datagrams larger than the physical layer (GRO, LRO, TSO) cause dropped packets, since the transmit path cannot handle them.
> - Set `stream.inline` to `auto` or `yes` so Suricata switches to blocking mode.

`copy-mode` values: `ips` (the `drop` keyword is honored and matching packets are dropped) and `tap` (no drop occurs; Suricata acts as a bridge).

#### Multi-threaded AF_PACKET with eBPF load balancing

Defrag cannot be used (it would generate too-big frames), so in-kernel load balancing is incorrect: an IP-only fragment will not reach the same thread as the full-featured packet of the same flow because port information is missing. The solution is eBPF load balancing for IP-pair load balancing without fragmentation:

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
  - interface: eth1
    threads: 16
    cluster-id: 97
    defrag: no
    cluster-type: cluster_ebpf
    ebpf-lb-file: /usr/libexec/suricata/ebpf/lb.bpf
    copy-mode: ips
    copy-iface: eth0
    buffer-size: 64535
```

The eBPF file `/usr/libexec/suricata/ebpf/lb.bpf` may not be present on disk (see the docs' eBPF/XDP material).

### DPDK IPS mode

DPDK IPS mode works like AF_PACKET IPS mode using two interfaces: packets received on `0000:3b:00.1` are transmitted by `0000:3b:00.0` and vice versa; packets are not altered in this mode. A configuration snippet sets, per interface: `threads: 4`, `promisc: true`, `multicast: true`, `checksum-checks: true`, `checksum-checks-offload: true`, `mempool-size: 262143`, `mempool-cache-size: 511`, `rx/tx-descriptors: 4096`, `copy-mode: ips`, `copy-iface` pointing at the paired NIC, and `mtu: 3000`.

Considerations:

- Paired interfaces must be configured with the **same thread count**.
- **MTU must be the same** on both paired interfaces.
- DPDK also requires CPU affinity in the configuration file; for best performance, pin every Suricata worker to a separate CPU core not shared with any other Suricata thread (e.g. management threads):

```yaml
threading:
  set-cpu-affinity: yes
  cpu-affinity:
    management-cpu-set:
      cpu: [0]
    worker-cpu-set:
      cpu: [2, 4, 6, 8, 10, 12, 14, 16]
```

### Netmap IPS mode

Netmap IPS also uses paired interfaces: packets received on one interface of a pair are inspected by Suricata and transmitted on the other. `threads: auto` (default) creates one thread per NIC queue; a fixed value like `threads: 1` restricts it. Two-interface example mirrors the AF_PACKET pattern with `copy-mode: ips` / `copy-iface` between `enp6s0f0` and `enp6s0f1`.

**Host stack mode** (interface name contains `^`, e.g. `enp6s0f0^`) does not require a second physical NIC: packets pass through the host OS network protocol stack via a pair of host-stack-mode rings (RX and TX), so other host applications (e.g. a firewall) can still use the traffic. Suricata receives from the rings and, in IPS mode, places packets to transmit back into them. Suricata uses zero-copy mode when `runmode` is `workers`.

Same cautions as AF_PACKET IPS apply: NIC offloads producing oversized datagrams (GRO, LRO, TSO) cause dropped packets, and `stream.inline` must be `auto` or `yes` (default `auto`) for blocking mode.

## Key Insights

1. **Two distinct inline architectures**: Netfilter queueing (L3, keeps the kernel stack in control, flexible per-flow steering via iptables/nft rules) vs. layer-2 copy-mode IPS (bridge-style, Suricata itself copies frames between paired interfaces, no firewall rules needed). Choose based on whether Suricata sits as a gateway/host filter or as an inline bridge.
2. **Bypass is the availability lever**: without `bypass`, a dead Suricata process blackholes queued traffic (packets to an unlistened queue are dropped); with it, the link fails open but blocking silently disappears — an explicit availability-vs-security trade-off.
3. **Layer-2 IPS has strict physical constraints**: equal MTU on paired interfaces and disabled oversized-offloads (GRO/LRO/TSO) are mandatory, because the direct copy path cannot transmit frames larger than the physical MTU.
4. **Blocking mode is a configuration decision, not automatic**: `stream.inline: auto|yes` must be set so Suricata honors `drop` in IPS mode; `copy-mode: tap` deliberately degrades to bridge-only monitoring.
5. **Scaling layer-2 IPS needs eBPF load balancing**: with `defrag: no`, kernel flow clustering misroutes IP fragments (no port info), so `cluster_ebpf` with an IP-pair load-balancer keeps fragments and full packets on the same thread.
6. **DPDK IPS demands explicit resource budgeting**: identical thread counts and MTU on paired NICs, dedicated worker cores isolated from management threads, and sized mempools/descriptors — the performance ceiling is higher but so is the configuration surface.

## Relationships

- COMPLEMENTS: [[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]] — inline behaviour is governed by `stream.inline`, `af-packet`/`dpdk`/`netmap` sections, and `copy-mode` settings documented in the suricata.yaml reference
- COMPLEMENTS: [[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]] — Netfilter/DPDK operation requires building Suricata with NFQ/DPDK support

## Backlinks

[[Suricata Configuration]]
[[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]]
[[src-polarproxy-tls-proxy|Synthesis — PolarProxy: Netresec's Transparent TLS Inspection Proxy (Nine Modes of Operation, PCAP-Output Design, and the TLS-Firewall Rule Engine)]]
