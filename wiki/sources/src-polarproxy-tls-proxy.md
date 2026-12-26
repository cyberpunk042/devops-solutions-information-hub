---
title: "Synthesis — PolarProxy: Netresec's Transparent TLS Inspection Proxy (Nine Modes of Operation, PCAP-Output Design, and the TLS-Firewall Rule Engine)"
aliases:
  - "Synthesis — PolarProxy TLS proxy"
  - "PolarProxy Netresec"
  - "PolarProxy source synthesis"
type: source-synthesis
domain: security
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-19
updated: 2026-12-19
sources:
  - id: src-polarproxy-tls-proxy
    type: article
    url: https://www.netresec.com/?page=PolarProxy
    file: raw/articles/polarproxy-tls-proxy.md
    title: "PolarProxy TLS proxy — Netresec product documentation (modes, install, routing, CA trust, CLI reference, FAQ)"
    ingested: 2026-05-04
    description: "Full product page for PolarProxy: a transparent TLS/SSL inspection proxy for incident responders, malware analysts and security researchers. Covers all modes of operation (forward/reverse/termination/in-line/mTLS/SOCKS/HAProxy/HTTP CONNECT/TLS firewall), Linux install and iptables routing options, root-CA trust deployment across Windows/AD/Firefox/Chrome/Ubuntu/Android/iOS/Java-Python-Node-Go, license tiers, the complete command-line reference, and a substantive FAQ."
tags: [polarproxy, netresec, tls-inspection, ssl-interception, transparent-proxy, mitm, pcap, wireshark, suricata, ids, malware-analysis, honeypot, iptables, mtls, tls-firewall, certificate-authority, network-forensics, security, source-synthesis]
relationships:
  - verb: RELATES TO
    targets:
      - "[[src-nirusuhow-to-setup-a-honeypot|Synthesis — Building a TLS-Compatible Honeypot (Nirusu)]]"
      - "[[src-oisfsuricata|Suricata — Project, QA Process, Security Policy and Library Embedding]]"
      - "[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]]"
---

> [!info] Source reference card
>
> | Field | Value |
> |---|---|
> | **Source type** | Product documentation page (NETRESEC) |
> | **URL** | https://www.netresec.com/?page=PolarProxy |
> | **Captured** | 2026-05-04 (`raw/articles/polarproxy-tls-proxy.md`) |
> | **Tool** | PolarProxy — transparent TLS and SSL inspection proxy |
> | **Audience** | Incident responders, malware analysts, security researchers |
> | **License** | CC BY-ND 4.0; free tier = 10 GB/day or 10,000 TLS sessions/day; commercial L1–L3 + offline licenses above |
> | **Platforms** | Linux x64/musl/ARM/ARM64, macOS x64/ARM64, Windows x64; Docker/Podman; Windows Sandbox WSB |

## Summary

PolarProxy is NETRESEC's transparent TLS/SSL inspection proxy, purpose-built for defenders rather than attackers: it decrypts and re-encrypts TLS traffic **without interfering with the data inside the stream**, while writing the decrypted traffic to a **PCAP file** that can be loaded into Wireshark, NetworkMiner, or an IDS such as Suricata, Snort, or Zeek. That PCAP-output design is the tool's distinguishing property — unlike mitmproxy/Burp/Fiddler/Charles/Bettercap, which are built to manipulate the encrypted stream, PolarProxy is built to make it *visible* to the rest of the security-monitoring stack. The documentation lays out **nine modes of operation**: transparent forward proxy (intercept clients' outbound HTTPS), reverse proxy (monitor incoming TLS as if unencrypted, via `--leafcert load`), TLS termination proxy (`--terminate`, forward decrypted app-layer traffic locally), transparent in-line proxy (`--connect`, chain to an NGFW or another proxy), mTLS proxy (`--clientcert`, let clients lacking mutual-auth support authenticate upstream), SOCKS proxy (`--socks`), HAProxy PROXY-protocol listener (`--haproxy`), HTTP CONNECT proxy (`--httpconnect`), and a **TLS firewall** mode with rule-based logic (allow/block/inspect/bypass/terminate per session, JSON rulesets) that composes with any of the other modes. Operationally the page is a complete runbook: dynamic per-install root-CA generation (protecting against cross-instance MITM), CA trust deployment recipes for Windows (incl. AD Group Policy), Firefox, Chrome, Ubuntu, Android (incl. rooted system-store move and certificate-pinning bypass via frida/apk-mitm), iOS (MDM/Configurator), and Java/Python/Node/Go keystores; three iptables routing topologies (on the gateway, on a separate box with DNAT + optional MASQUERADE, or on the client PC with `-m owner --uid`); systemd service installation with `setcap CAP_NET_BIND_SERVICE`; real-time decrypted-packet access via stdout piping (`-w -`) or PCAP-over-IP (`--pcapoverip` / `--pcapoveripconnect`); and flow-metadata logging (`-f`) with JA3 hashes. The FAQ pins down the boundaries: TLS 1.2/1.3 yes, ESNI no, STARTTLS/explicit-TLS no, passive decryption from keylog files no (use Wireshark + SSLKEYLOGFILE), no FIPS compliance, and no alerting of its own — alerts come from the IDS reading its PCAPs. For this vault, PolarProxy is the missing middle layer between raw captures and the IDS analysis pages already synthesized here (Suricata docs, the Nirusu honeypot blueprint), and it is directly relevant to the operator's malware-sandbox and network-monitoring interests.

## Key Insights

### 1. The PCAP-output design decision — inspect, don't interfere

> [!tip] PolarProxy is explicitly NOT a Burp-class interception proxy
> "Unlike many other proxies, PolarProxy is not designed to interfere with the data inside the encrypted stream. PolarProxy only decrypts the TLS stream for inspection and then re-encrypts the exact same stream again." The decrypted data lands in a PCAP file (or a live PCAP-over-IP stream) so Wireshark, NetworkMiner, or an IDS can consume it. External TLS session properties are forwarded faithfully — visiting `https://expired.badssl.com` through the proxy still presents an expired certificate on the inside. This makes PolarProxy a *sensor* for the monitoring stack rather than a *man-in-the-middle toolkit* for modifying traffic.

### 2. Nine modes of operation — one binary, many deployment shapes

| Mode | Flag | Use case |
|---|---|---|
| Transparent forward proxy | `-p` | Intercept/monitor clients' outbound HTTPS on a network |
| Reverse proxy | `--leafcert load` | Monitor incoming TLS traffic to local servers as if unencrypted |
| TLS termination proxy | `--terminate` | End TLS at the proxy, forward decrypted app-layer traffic locally |
| Transparent in-line proxy | `--connect` | Decrypt → re-encrypt → forward to an NGFW/other proxy (firewall install shape) |
| mTLS proxy | `--clientcert DOMAINS:FILE:PWD` | Let clients without mutual-auth support reach mTLS services (e.g. IoT → cloud) |
| SOCKS proxy | `--socks` | Local SOCKS4/5 server; decrypts regardless of port; `--nontls allow` for non-TLS |
| HAProxy | `--haproxy PORT` | PROXY protocol v1 (send-proxy) listener behind a HAProxy load balancer |
| HTTP CONNECT | `--httpconnect PORT` | CONNECT-only HTTP proxy (RFC 7231 §4.3.6) |
| TLS firewall | `--ruleset FILE` | JSON rulesets with match conditions → block / bypass / encrypt / inspect / terminate; composes with any mode |

The in-line mode is the canonical "TLS firewall" installation: "PolarProxy is typically installed as a Transparent In-Line Proxy when acting as a TLS firewall."

### 3. Dynamic per-install root CA — a deliberate anti-MITM measure

PolarProxy generates a **new, unique private CA certificate on first run** per machine. The stated purpose: protect against man-in-the-middle attacks by others who might possess the private key of some *other* PolarProxy instance (i.e., no shared static built-in key anywhere in the ecosystem). A pre-generated PKCS12 CA can be substituted with `--cacert load:FILE:PASSWORD`, and `--cacert cn:"NAME"` renames the CA. Leaf certificates for intercepted servers are cloned from the originals by default (`--leafcert clone`; alternatives: `cloneserials`, `load:DOMAINS:FILE:PWD`, `noclone` with CN=SNI, `sign` to always sign with the proxy's root).

### 4. Decrypted-traffic access paths

- **PCAP files**: `-w <file>` (single file, `-` = stdout) or `-o <directory>` (hourly rotated, ring-buffered). Buffered writes by default; `--autoflush <seconds>` (default 60) controls flush cadence — a common "why are no packets in my PCAP?" support answer.
- **Live pipes**: `./PolarProxy -p 10443,80,443 --certhttp 10080 -w - | wireshark -k -i -`
- **PCAP-over-IP**: `--pcapoverip [IP:]PORT` serves decrypted packets on a TCP socket readable by Wireshark/tshark/NetworkMiner (`wireshark -k -i TCP@127.0.0.1:57012`); `--pcapoveripconnect HOST:PORT` pushes the stream to a remote collector (the Arkime integration path).
- **Flow metadata**: `-f <file>` logs timestamp, internal/external 5-tuples, domain_name, external_cert_hash, decrypted_5-tuple, **ja3_hash** — JA3 availability makes flow logs directly usable for malware/TLS-fingerprint triage.
- `--writeall` additionally writes encrypted-session packets; `--mss <size>` (default 1420) sets the TCP MSS recorded in the PCAP.

### 5. Deployment and routing runbook essentials

- **Privilege shape**: listen on a high port (e.g. `-p 10443,80,443` — listen 10443, record decrypted traffic as TCP 80 in PCAPs, connect out on 443) to avoid root; or run as a dedicated system user (`proxyuser`) with a systemd unit and `sudo setcap CAP_NET_BIND_SERVICE=+eip` if binding ≤1024.
- **Three routing topologies** (all iptables, gateway-facing `eth1`): (1) PolarProxy on the gateway — `REDIRECT --to 10443` in PREROUTING; (2) on a separate machine — FORWARD allow + DNAT to the proxy IP, plus optional POSTROUTING MASQUERADE if return traffic bypasses the gateway; (3) on the client PC — `-m owner --uid 1000` OUTPUT REDIRECT, with the warning that the proxy must run under a *different* uid or it loops into itself. `-m state` rules require RELATED,ESTABLISHED rules; conntrack-based gateways swap to `-m conntrack --ctstate`.
- **CA trust deployment** is covered per-platform: Windows (certutil/PowerShell/GUI + AD GPO push + OCSP-revocation-check disabling), Firefox (Authorities tab), Chrome-on-Windows (system store), Ubuntu (DER→PEM via openssl + `dpkg-reconfigure ca-certificates`), Android (user store → rooted system-store move, Magisk Trust User Certs, cert-pinning bypass via frida-multiple-unpinning / Universal Android SSL Pinning Bypass / apk-mitm / APK Patcher), iOS (full-trust toggle; Apple recommends Configurator/MDM), and Java/Python/Node/Go keystores (per Ronnie Flathers' "Proxying and Intercepting CLI Tools" writeup).
- **Isolated-analysis shapes**: Docker/Podman containers; a Windows Sandbox WSB image that boots a fresh Win10/11 with PolarProxy (needs a third-party client like Proxifier since Sandbox lacks built-in proxy settings); Raspberry Pi ARM install with TLS inspection as a WiFi access point.

### 6. Boundaries and limitations (the FAQ is the spec)

> [!warning] What PolarProxy will not do
> - **No ESNI** (encrypted SNI) support; `--nosni <host>` sets a fallback target when the client sends no SNI (default: close the session).
> - **No STARTTLS / explicit TLS** (opportunistic TLS in SMTP/IMAP, AUTH TLS in FTPS).
> - **No passive decryption** from a tap/PCAP + keylog file or RSA key — it must actively converse with both client and server (use Wireshark + SSLKEYLOGFILE for passive).
> - **No alerting**: "PolarProxy only decrypts ... and saves it in a capture file. Read the PCAP file with an IDS of your choice, like Snort, Suricata or Zeek." Only the TLS-firewall ruleset can block/inspect policy-wise.
> - **Not FIPS 140-compliant** (errors visibly on FIPS-enabled hosts).
> - **Protocol coverage**: decrypts TLS-wrapped traffic regardless of the inner protocol — HTTPS (443, HTTP/1, HTTP/2, WebSockets), DoT (853), FTPS (990), SMTPS (465), IMAPS (993), POP3S (995), SIP-TLS (5061), MQTTS (8883). Non-TLS protocols (plain HTTP/SSH/FTP) belong to a traditional sniffer (tcpdump/dumpcap/netsniff-ng), though `--nontls forward` + `--writeall` can capture some.
> - **Bypass controls** for noisy/ problematic domains: `--bypass <file>` (regex per line), `--bypassexact <file>`, `--bypassonfail NR:SEC` (dynamic bypass after repeated decryption failures), or firewall-ruleset `domain_in_file` + bypass action. A bypass/allow list is recommended when intercepting Chrome devices.
> - **TLS firewall ruleset queries** count against the license too (>10,000/day needs a paid tier).

### 7. Licensing model — free-for-small-scale, commercial above

CC BY-ND 4.0 (free for any purpose, even commercial, with attribution; included in REMnux). The unlicensed cap is **10 GB/day, 10,000 TLS sessions/day, or 10,000 firewall rule matches/day** — when the cap is hit, PolarProxy *keeps forwarding TLS traffic but stops decrypting* (fail-open, not fail-closed). Commercial levels: L1 (100 GB / 100k sessions), L2 (300 GB / 300k), L3 (1 TB / 1M), and an Offline unlimited tier (L1–L3 require periodic contact with the license server; Offline does not). Vetted pro-bono security researchers / malware analysts can obtain free L1–L3 licenses, with particular favor toward sandbox-malware projects that share execution PCAPs publicly.

### 8. Convergence with this vault's existing threads

> [!tip] PolarProxy is the ingestion half of the honeypot blueprint already in this vault
> The [[src-nirusuhow-to-setup-a-honeypot|Nirusu TLS-compatible honeypot synthesis]] uses exactly this tool: PolarProxy on the gateway intercepts/decrypts TLS (termination or reverse mode), pipes decrypted PCAPs via PCAP-over-IP + tcpreplay into a dummy interface watched by Suricata, with ELK/Falco for SIEM. This source page supplies the *primary-documentation* depth for the component that synthesis consumed second-hand — modes, flags, CA trust, routing. The Suricata pages ([[src-oisfsuricata|Suricata project]], [[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|IPS/inline setup]]) are the detection half that consumes PolarProxy's PCAP output. Together they form a complete decrypt→capture→detect chain.

## Deep Analysis

### Architecture position — a sensor between the wire and the IDS

PolarProxy occupies a specific niche: it is a **TLS visibility appliance**, not a security product. It produces no verdicts, stores no indicators, and alerts on nothing. Its output contracts are (a) faithful re-encrypted streams and (b) decrypted PCAP/flow data. Everything after that — signature matching (Suricata), anomaly detection (Zeek), metadata search (Arkime/NetworkMiner), SIEM correlation (ELK) — belongs to downstream tools. This separation is why it composes so well into honeypot and sandbox pipelines: swap the IDS without touching the interception layer.

The `--ruleset` TLS-firewall mode is the one place policy enters: match conditions decide block/bypass/encrypt/inspect/terminate per session. Even there, the enforcement is *routing/inspection* policy, not threat detection — "malicious" classification still has to come from somewhere (a ruleset curated by the operator).

### Operational risk notes for this vault's operator context

1. **Root-CA trust is the real deployment cost.** Every proxied client (OS + each app with its own trust store: Firefox, Java, Python, Node, Go) must trust the PolarProxy CA. On mobile, user-store certs are untrusted by apps since Android 7 (SDK 23) and cert pinning may require frida/APK-patching work. Budget the CA-rollout, not the proxy install.
2. **Fail-open licensing.** Hitting the daily cap silently degrades to pass-through-without-decryption. For any monitored production path, that is a detection blind spot that arrives without an error — monitor the license counters or buy headroom.
3. **No ESNI/STARTTLS/passive decryption** means coverage gaps are structural: clients using encrypted SNI, or mail protocols using STARTTLS, simply won't be intercepted. Complementary tooling (passive Wireshark+keylog, or gateway DNS controls) is required for full coverage.
4. **JA3 in flow logs** (`-f`) makes PolarProxy more than a PCAP writer: the flow log alone supports TLS-fingerprint triage without opening captures.
5. **Dynamic per-install CA** is good security hygiene (no shared static key to steal) but complicates fleet-scale CA management — the `--cacert load` PKCS12 path is the escape hatch for organizations wanting one controlled CA.

### Why this source earned a page

Among the remaining unsynthesized captures, this is the one with genuine operational substance (a full runbook + spec-level FAQ), sits in a domain the vault already tracks (network security monitoring, Suricata thread), and fills a real gap: the honeypot synthesis references PolarProxy repeatedly but has no primary-source page of its own. The markdown-guide and gpt-oss Hugging Face captures were checked first and skipped — the gpt-oss content is already covered by [[src-gpt-oss-openai-open-weight-moe|the gpt-oss synthesis]] (from the GitHub + model-card captures), and the Markdown Guide captures are consumed as sources of the wiki-design model page rather than warranting standalone synthesis.

## Relationships

- RELATES TO: [[src-nirusuhow-to-setup-a-honeypot|Synthesis — Building a TLS-Compatible Honeypot (Nirusu)]] (primary-documentation depth for the PolarProxy component used in that blueprint)
- RELATES TO: [[src-oisfsuricata|Suricata — Project, QA Process, Security Policy and Library Embedding]] (IDS that consumes PolarProxy's decrypted PCAP output)
- RELATES TO: [[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]] (inline detection downstream of decryption)
- RELATES TO: [[src-gpt-oss-openai-open-weight-moe|Synthesis — gpt-oss]] (context: local-model traffic is itself TLS-wrapped and a candidate for inspection)

## Backlinks

[[Synthesis — Building a TLS-Compatible Honeypot (Nirusu)]]
[[src-oisfsuricata|Suricata — Project, QA Process, Security Policy and Library Embedding]]
[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Suricata IPS/inline Setup for Linux]]
[[src-openaigpt-oss|Synthesis — gpt-oss]]
