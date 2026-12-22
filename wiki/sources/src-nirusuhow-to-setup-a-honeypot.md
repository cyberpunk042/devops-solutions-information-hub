---
title: "Synthesis — Building a TLS-Compatible Honeypot (Nirusu): VLAN-per-VM Gateway + PolarProxy TLS Interception + Suricata/Falco/ELK"
aliases:
  - "Synthesis — Nirusu/how-to-setup-a-honeypot GitHub repository capture"
type: source-synthesis
domain: security
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: nirusuhow-to-setup-a-honeypot
    type: article
    url: https://github.com/Nirusu/how-to-setup-a-honeypot
    file: raw/articles/nirusuhow-to-setup-a-honeypot.md
    title: "Nirusu/how-to-setup-a-honeypot — README (deep fetch: README + netplan.yaml)"
    ingested: 2026-05-04
    description: "Master's-thesis-derived guide for building a TLS-compatible honeypot: a Gateway Server (Ubuntu 20.04, Netplan VLANs, iptables default-drop) fronts a Proxmox VE server running one decoy VM per external IP on a /30-per-VLAN scheme; PolarProxy on the gateway intercepts/decrypts TLS (termination or reverse mode) and pipes decrypted PCAPs via PCAP-over-IP + tcpreplay into a dummy interface watched by Suricata; ELK (Elasticsearch/Kibana in Docker, Filebeat/Packetbeat/Auditbeat/Metricbeat, Falco, Logstash Slack alerts) provides SIEM with least-privilege Beats API keys."
tags:
  - honeypot
  - network-security
  - tls-interception
  - polarproxy
  - suricata
  - falco
  - elk
  - siem
  - proxmox
  - vlan
  - iptables
  - netplan
  - tshark
  - tcpreplay
  - decoy-infrastructure
  - threat-research
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-oisfsuricata|Suricata — Project, QA Process, Security Policy and Library Embedding]]"
      - "[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]]"
---

> [!info] Source Reference
>
> | Attribute | Value |
> |-----------|-------|
> | Repository | [Nirusu/how-to-setup-a-honeypot](https://github.com/Nirusu/how-to-setup-a-honeypot) |
> | Origin | Master's thesis analyzing attacks on HTTP(S) web-based applications |
> | Deep fetch | README + `netplan.yaml` (full 254-VLAN definition) |
> | Key components | Ubuntu 20.04 gateway, Proxmox VE, PolarProxy, Suricata, Falco, ELK stack, TShark, tcpreplay |
> | Caveat (author's own) | "mostly a recollection and recreation of the events from the initial setup" — not re-tested thoroughly at write time |

## Summary

A complete, two-server blueprint for a **TLS-compatible honeypot**: enough decoy infrastructure that attackers cannot tell they are in a sandbox, plus network-level interception and decryption of TLS traffic so the encrypted payloads are inspectable by an IDS and SIEM. The architecture splits responsibilities across a **Gateway Server** (Ubuntu 20.04 with two NICs — one internet-facing /24, one internal link to the second server) and a **Proxmox Server** (virtualization host, never directly internet-connected). Each honeypot VM gets exactly one external IP from the /24 and is reachable internally through its own VLAN carrying a /30 subnet, so only the gateway and that one VM can reside inside a VLAN. On the gateway, **PolarProxy** terminates or reverse-proxies TLS for designated ports, writes decrypted PCAPs, and can pipe decrypted traffic via PCAP-over-IP through `tcpreplay` into a **dummy network interface that Suricata watches**. **Suricata** (IDS) plus **Falco** (host behavioral rules) feed events into an **ELK stack** (Elasticsearch + Kibana in Docker; Filebeat, Packetbeat, Auditbeat, Metricbeat on gateway and VMs; Logstash for Slack alerts on high-severity Suricata events), hardened with default-drop iptables rules and least-privilege Beats API keys so a compromised VM cannot abuse the SIEM. The thesis author is candid that the in-VM monitoring is "not 100% ideal" — user-space agents can be killed or their credentials stolen by attackers — but the tight-permission SIEM approach prevents abuse of the Elasticsearch server.

## What the Honeypot Is For

The setup comes from a master's thesis that used a version of this infrastructure to **analyze attacks against specific HTTP(S) web-based applications**. The guide's value is not the thesis itself but the reproducible plumbing: how to hand out per-VM external IPs from a single /24 (or several standalone IPs on cloud/VPC), how to keep every VM in a /30 so lateral movement between decoys is structurally blocked, and how to decrypt TLS *without the VM knowing*, then feed the plaintext into an IDS and SIEM.

## Infrastructure and Networking

### Two-server topology

- **Gateway Server** — Ubuntu 20.04, two network interfaces: `enp4s0f0` to the internet (assigned the /24) and `enp7s0f0` to the Proxmox Server. Runs PolarProxy, Suricata, TShark captures, the ELK stack (Docker), Filebeat/Packetbeat, Logstash.
- **Proxmox Server** — Proxmox VE hypervisor, connected only to the gateway, at internal IP `192.168.1.2`. Hosts the decoy VMs. Gets internet access only by masquerading behind the gateway's external IP.

The guide uses `198.51.100.0/24` (TEST-NET-2) as the example external subnet and `192.0.2.0/24` (TEST-NET-1) as the placeholder for the trusted admin subnet allowed to reach the Proxmox management interface and SSH. It notes a /24 was originally used because the university had large subnets; the scheme degrades gracefully to **multiple independent IP addresses** — the practical recipe for cloud providers (buy a few IPs, run a VPC for the internal link).

### One external IP per VM, via VLANs on /30s

The core addressing idea: **one external IP maps to one VM**. All VLANs 2–255 are defined up front in Netplan, each using a /30 (`192.168.XX.1/30` on the gateway side) so only the Gateway Server and a single VM can live inside a VLAN. External IPs (the gateway's own plus honeypot service IPs like `198.51.100.4` and `198.51.100.12`) are listed as *additional addresses* on the internet-facing NIC rather than routing the whole subnet at once — deliberate, so unassigned IPs get no traffic and the config adapts to non-/24 allocations. VLAN tag XX ties the external IP `198.51.100.XX` to internal `192.168.XX.2` (e.g., tag 150 ↔ `198.51.100.150` / `192.168.150.2`). The captured `netplan.yaml` shows the full repetitive block from `vlan.2` through `vlan.255`.

### Firewall discipline (lock yourself out last, then drop everything)

The gateway's iptables sequence is explicitly ordered to avoid self-lockout:

1. Allow the trusted admin subnet `192.0.2.0/24` on INPUT.
2. Allow `ESTABLISHED,RELATED` return traffic.
3. *Then* set default policies `INPUT DROP` / `FORWARD DROP`.
4. Allow loopback (either blanket `-A INPUT -i lo -j ACCEPT` or narrow per-port rules).

Proxmox access is exposed through the gateway's own IP via DNAT: port 8006 → Proxmox web UI, port 2222 → VM SSH (22), each with matching FORWARD accepts. Proxmox outbound updates are handled with `MASQUERADE` on POSTROUTING plus conntrack/FORWARD allows.

### Proxmox-side VLAN support

Proxmox must switch from a plain **Network Device** to a VLAN-aware setup: create a **Linux Bridge** (`vmbr1`, VLAN-aware, bridge port = the internal NIC) and a **Linux VLAN** `vmbr1.1` that carries VLAN 1 with the old addressing, so the server remains reachable at its internal IP. Only after that can per-VM VLAN tags be assigned in the VM's Network tab — where **rate limiting can also be set directly in Proxmox** in case a VM gets infected and runs malicious services.

## Per-VM Routing Rules

Two iptables templates are provided, distinguished by whether TLS interception is wanted:

### Non-TLS VMs

- DNAT the VM's external IP → internal `192.168.XX.2`; SNAT VM traffic back out as its external IP.
- FORWARD: all outbound to the internet accepted; inbound only on the specific service port YY and only for `ESTABLISHED,RELATED`, and — critically — `! --src-range 192.168.0.0-192.168.255.255` so **other VMs cannot reach each other**.
- If Docker runs on the gateway, an inserted `DOCKER-USER` rule drops VM→Docker-network (`172.16.0.0/12`) NEW connections, breaking isolation between containers and VMs.

### TLS VMs (PolarProxy exemption)

Same as above, except the DNAT rules carry `! --dport YY` (and a separate rule passes all non-TCP through), so TCP port YY lands on the gateway's INPUT chain for PolarProxy instead of being forwarded to the VM. Everything else behaves identically.

### In-VM configuration

Static config per VM: subnet `192.168.XX.0/30`, IP `192.168.XX.2`, gateway `192.168.XX.1`, DNS 8.8.8.8/8.8.4.4. Non-TLS honeypot services are exposed as soon as they install; TLS ports stay dark until PolarProxy is started.

## Capturing Traffic (TShark)

Per-VM global capture runs on the VLAN interface:

```
tshark -i vlan.150 -w /mnt/data/pcaps/vlan150.pcap
```

For long/high-volume captures the guide recommends enlarging the capture buffer (`-B 256` MB) and using ring-buffer rotation (`-b filesize:1000000` → 1 GB PCAPs) to avoid dropped packets and unanalyzable files. When PolarProxy handles the TLS port, the encrypted traffic should be filtered out of the TShark capture with a capture filter (the full `-f` expression excludes gateway↔VM traffic on PolarProxy's backend port YZ) so PCAPs are not bloated with redundant ciphertext.

## PolarProxy — TLS Interception on the Gateway

PolarProxy runs **on the Gateway Server, not inside the VM**. Privileged-port binding is granted without root via `setcap 'cap_net_bind_service=+ep'`. Two modes:

### Termination Proxy mode

Used when the service inside the VM is plaintext (or accepts unencrypted). PolarProxy presents a **dynamically generated certificate** (Common Name set with `-cn` — deliberately manual, "we do not want to advertise to the outside world that PolarProxy is running on this port"; a static cert via `--servercert` is the alternative), decrypts, and forwards to `--connect 192.168.XX.2`. The `-p` list `198.51.100.XX,YY,YY,ZZ` means: listen on YY, record decrypted traffic as port YY in the PCAP, connect to backend port ZZ. `--nosni` holds the external IP (or DNS name if the honeypot is domain-facing).

### Reverse Proxy mode

For VMs whose service already speaks TLS: drop `--terminate` and align ports. For a honeypot it often makes sense to reuse **the same certificate the underlying service uses** — obtained from inside the VM and converted to PolarProxy's `.p12` format with `openssl pkcs12 -export -out cert.p12 -in cert.pem -inkey key.pem` (the export password is throwaway). Launch with `--servercert 198.51.100.XX,192.168.XX.2:/path/to/cert.p12:<password>`.

## Suricata IDS with Decrypted TLS

The guide installs Suricata on the gateway (binary packages per official docs; `suricata-update list-sources` / `enable-source` for broader rule coverage) and wires decrypted TLS into it:

- **Dummy interface**: `sudo ip link add polarproxytls type dummy` — created manually because Netplan does not support persistent dummy interfaces (so it is not reboot-persistent as written).
- **suricata.yaml**: `HOME_NET` extended to cover the whole honeypot space (`[192.168.0.0/16,10.0.0.0/8,172.16.0.0/12,198.51.100.XX/24]`); `af-packet` lists exactly two interfaces — the internet NIC (with `cluster_flow`, defrag, 128 KiB buffer) and the dummy `polarproxytls` interface — deliberately avoiding all VLAN interfaces to prevent duplicate/redundant captures.
- **Piping**: allow loopback (blanket or single port), add `--pcapoverip 4430` to PolarProxy, then `nc localhost 4430 | sudo tcpreplay -i polarproxytls -t -` replays the decrypted stream into the interface Suricata watches. The guide points to NETRESEC's "Sniffing Decrypted TLS Traffic with Security Onion" post for persistence details.

(Note: the guide's "start Suricata" snippet is a copy-paste artifact — it enables/starts `filebeat` instead of `suricata`; the intent is systemd enable+start of Suricata.)

## ELK on the Gateway (SIEM for network + IDS data)

- **Elasticsearch + Kibana in Docker** (compose example from Elastic docs). Two hardening iptables rules in `DOCKER-USER`: Elasticsearch may not initiate NEW connections into the VM range (only VMs may connect in), and Kibana (5601)/Elasticsearch (9200) are reachable only from the trusted admin subnet.
- **Filebeat** (`.deb`, not APT — unexpected upgrades can break installs or tight-permission API keys): enable the Suricata module (`filebeat modules enable suricata`), pointing at `/var/log/suricata/eve.json`; `setup.kibana` config auto-creates dashboards. Two Kibana spaces separate gateway data from VM data.
- **Packetbeat**: listens only on the internet-facing NIC with af_packet (150 MB ring buffer) and the `geoip-info` pipeline. Its limitation is called out: no multi-interface support short of `any` (which would capture all VLANs), so it stays on the internet NIC.
- **Logstash + Slack**: a third-party Slack output plugin plus a config in `/etc/logstash/conf.d` forwards Suricata "Level 1" alerts to a Slack channel; the author warns it "can be quite noisy" and needs tuning.
- After first launch, Beats credentials are downgraded to **minimal-permission API keys** (publish/index-only role descriptors) — even on the "trusted" gateway, to limit harm.

## Falco + Beats Inside the VMs

In-VM telemetry covers attacker behavior beyond the network:

- **Falco** — primarily container-focused but its ruleset catches general suspicious activity. Enabled via file output (`/var/log/falco/falco.json`, `file_output.enabled: true`) so Filebeat can collect it; run under systemd.
- **Auditbeat / Filebeat / Metricbeat** — point `output.elasticsearch.hosts` at the gateway's internal IP; the gateway needs a matching `DOCKER-USER` ACCEPT for VM→9200 NEW connections. Auditbeat is configured with a modified Florian Roth (Neo23x0) auditd ruleset (repo's `audit-rules.conf`, minus rules incompatible with Auditbeat/Ubuntu 20.04). Filebeat gains a `filestream` input parsing Falco's ndjson into a `falco-%{+yyyy.MM.dd}` index.
- **Bootstrap problem, solved honestly**: unprivileged API keys cannot create the indices/dashboards on first run. The guide's preferred fix follows least privilege — spin up **one ephemeral trusted VM**, run the Beats there with admin credentials to create indices and Kibana dashboards, then wipe and destroy it, leaving only least-privilege keys in the honeypot VMs.
- **Metricbeat's volume is filtered from PCAPs** with an appended TShark capture filter excluding gateway↔VM port-9200 traffic (combined with the TLS filter via `and`).

## Key Insights

> [!tip] The one-VM-one-/30-VLAN trick is the load-bearing isolation primitive.
> Because each VLAN /30 contains exactly the gateway and one VM, inter-VM lateral movement is impossible at Layer 2/Layer 3 even before iptables — the `! --src-range 192.168.0.0-192.168.255.255` FORWARD guards and the `DOCKER-USER` drops are belt-and-braces on top of a routing topology that already cannot deliver VM-to-VM traffic.

> [!warning] TLS interception happens on the gateway, never in the VM.
> The VM's service either speaks plaintext (termination mode) or its own TLS with its own cert (reverse mode); PolarProxy lives upstream on the gateway, so a compromised VM never holds the interception key material, and the decrypted plaintext is available to Suricata even though the wire traffic is encrypted.

> [!warning] Honeypot telemetry is user-space and therefore inherently killable.
> The author explicitly flags that attackers can kill or steal credentials from the Beats/Falco agents. The mitigation is not tamper-proofing the VMs but containing the blast radius: least-privilege API keys (create_doc only, scoped index patterns), the DOCKER-USER egress rules, and default-drop firewalling. Ephemeral trusted VM bootstrapping keeps admin credentials out of the decoys entirely.

Other notable specifics: the custom PolarProxy `-cn` avoids fingerprinting the honeypot as a proxy; the dummy-interface route is explicitly non-persistent across reboots; Packetbeat's single-interface limitation and Logstash's noisiness are documented as known gaps; and the whole guide carries the author's disclaimer that it is a recreation, not a re-verified runbook.

## Limitations Acknowledged in Source

- The documentation is "mostly a recollection and recreation" of the original thesis setup and was not thoroughly re-tested.
- User-space in-VM agents (Falco/Beats) can be killed or their credentials stolen by attackers; there was a lack of commonly available kernel-level surveillance modules for recent kernel versions at the time of writing.
- The dummy interface for PolarProxy→Suricata piping does not survive reboots (Netplan limitation); persistence requires extra work (NETRESEC blog referenced).
- A copy-paste error in the guide: the "start Suricata" systemd commands actually reference `filebeat`.
- The Logstash→Slack Level-1 alert config is noisy out of the box and needs tuning.
- Elasticsearch 8's TLS changes invalidated the thesis-era (ES 7) configuration, so the ELK section is deliberately high-level rather than exact.

## Relationships

- **[[src-oisfsuricata|Suricata — Project, QA Process, Security Policy and Library Embedding]]** [[RELATES TO]] — the honeypot guide is a *deployment* of Suricata in IDS mode on a gateway; the OISF capture documents what Suricata is, why its QA is heavy, and its security policy. Together they cover tool and use-case.
- **[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]]** [[RELATES TO]] — the honeypot uses Suricata in passive monitoring (af-packet + dummy interface + tcpreplay), not inline IPS; the IPS/inline capture documents the alternative deployment family (NFQUEUE/nftables/af-packet inline) that this guide deliberately does not take.
- **[[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]]** and **[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]]** [[COMPLEMENTS]] — the guide defers Suricata installation and rule-source management to the official docs it references.

## Open Questions

> [!question] Persistence and tamper-resistance (Requires: follow-up research)
> The guide leaves reboot persistence (dummy interface, tcpreplay pipe, Beats startup order) and agent tamper-resistance as manual/acknowledged gaps. Would a Security-Onion-style appliance, eBPF-based kernel telemetry, or a hypervisor-side tap (Proxmox SDN / port mirroring) be a stronger foundation for this exact topology?

> [!question] Cloud adaptation (Requires: validation if pursued)
> The /24 assumption is university-shaped. The guide suggests multiple standalone IPs + a VPC; the actual behavior of the VLAN-tag scheme and DOCKER-USER hardening under cloud networking (where DNAT/SNAT are often provider-managed) is untested here.