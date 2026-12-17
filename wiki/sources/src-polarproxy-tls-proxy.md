---
title: "PolarProxy TLS Proxy"
type: source-synthesis
domain: security/network-security
status: synthesized
confidence: high
created: "2026-05-04"
updated: "2026-12-09"
sources:
  - id: netresec-polarproxy
    type: article
    url: https://www.netresec.com/?page=PolarProxy
    file: raw/articles/polarproxy-tls-proxy.md
    ingested: "2026-05-04"
tags:
  - tls-inspection
  - ssl-proxy
  - security-tools
  - network-forensics
  - incident-response
---

# PolarProxy TLS Proxy

Source-synthesis of [[https://www.netresec.com/?page=PolarProxy]] (Ingested: 2026-05-04).

## Summary

PolarProxy is a transparent TLS and SSL inspection proxy designed for incident responders, malware analysts, and security researchers. It decrypts and re-encrypts TLS traffic while saving the decrypted data in a PCAP file compatible with Wireshark and intrusion detection systems (IDS). The tool supports multiple deployment modes—including transparent forward, reverse, termination, in-line, mTLS, SOCKS, HAProxy, HTTP CONNECT, and TLS firewall—and runs on Linux, macOS, Windows, and in containers.

## Overview

PolarProxy operates as a transparent proxy that intercepts TLS traffic, decrypts it, and re-encrypts it for forwarding. The decrypted payload is captured in PCAP format, enabling analysis in Wireshark, NetworkMiner, or an IDS such as Suricata or Zeek. The tool dynamically generates a unique root CA certificate on first run to protect against man-in-the-middle attacks using shared private keys from other instances.

### Core capabilities

- **Decrypt-and-re-encrypt TLS/SSL traffic** (including TLS 1.2 and 1.3).
- **PCAP export** of decrypted traffic for offline or real-time analysis.
- **Multiple proxy modes**: transparent forward/reverse/termination/in-line, mTLS, SOCKS, HAProxy, HTTP CONNECT.
- **TLS firewall** with rule-based inspection logic (block, bypass, encrypt, inspect, terminate).
- **Container and sandbox support** (Docker, Podman, Windows Sandbox).
- **Cross-platform installs**: Linux (x64, ARM, ARM64), macOS (Intel, M1-M3), Windows.

## Deployment modes

| Mode | Description | Typical use |
|------|-------------|-------------|
| **Transparent Forward Proxy** | Connects to external TLS servers on behalf of clients; ideal for intercepting HTTPS from sandboxed malware. | Intercept outbound TLS from sandboxes; forward decrypted traffic to an IDS. |
| **Reverse Proxy** | Connects to local TLS servers on behalf of external clients; monitors incoming TLS as if unencrypted. | Monitor incoming TLS traffic to internal services. |
| **TLS Termination Proxy** | Terminates TLS for incoming connections and forwards plaintext to a local server. | Offload TLS termination to PolarProxy. |
| **Transparent In-Line Proxy** | Decrypts, re-encrypts, and forwards all TLS connections to a specified proxy/security gateway. | Act as a middlebox in-line with network traffic. |
| **mTLS Proxy** | Performs mutual TLS handshakes on behalf of clients lacking mTLS support. | Enable legacy apps to communicate with mTLS-required services. |
| **SOCKS Proxy** | Runs a local SOCKS server; all TLS traffic passing through is decrypted. | Route app traffic through SOCKS with transparent TLS inspection. |
| **HAProxy** | Runs as a local HAProxy server using PROXY protocol v1. | Integrate with HAProxy load balancers for TLS inspection. |
| **HTTP CONNECT Proxy** | Runs an HTTP proxy supporting only the CONNECT method. | Tunnel TLS through HTTP proxies with decryption. |
| **TLS Firewall** | Rule-based logic to allow/block/inspect sessions. | Block or inspect suspicious traffic while letting legitimate traffic pass. |

## Installation

### Quick start (command-line)

```bash
mkdir ~/PolarProxy
cd ~/PolarProxy/
curl https://www.netresec.com/?download=PolarProxy | tar -xzf -
sudo ./PolarProxy -v -p 443,80 -x /usr/local/share/polarproxy.cer --certhttp 10080 -w ../polarproxy.pcap
```

- `-p 443,80`: listen on 443, decrypted output on 80.
- `-x /usr/local/share/polarproxy.cer`: export CA cert.
- `--certhttp 10080`: serve CA cert via HTTP on port 10080.
- `-w ../polarproxy.pcap`: write decrypted PCAP.

To run as a non-root user on a high port (≥1024) but use low ports in PCAP:

```bash
./PolarProxy -p 10443,80,443 --certhttp 10080 -w ~/polarproxy.pcap
```

### Systemd service (Linux)

1. Create a system user:
   ```bash
   sudo adduser --system --home /home/proxyuser --shell /bin/bash proxyuser
   ```

2. Create log directory:
   ```bash
   sudo mkdir /var/log/PolarProxy
   sudo chown proxyuser:root /var/log/PolarProxy/
   sudo chmod 0775 /var/log/PolarProxy/
   ```

3. Download and extract:
   ```bash
   sudo su - proxyuser
   mkdir ~/PolarProxy
   cd ~/PolarProxy/
   curl https://www.netresec.com/?download=PolarProxy | tar -xzf -
   exit
   ```

4. Install and enable systemd unit:
   ```bash
   sudo cp /home/proxyuser/PolarProxy/PolarProxy.service /etc/systemd/system/PolarProxy.service
   sudo systemctl enable PolarProxy.service
   sudo systemctl start PolarProxy.service
   ```

### Containerized (Docker/Podman)

See the official blog post “[[PolarProxy in Docker]]” and the Podman variant. The container image supports the same CLI options as the native binary.

### Windows Sandbox

- Download `PolarProxySandbox.wsb`.
- Boot the sandbox; PolarProxy is pre-extracted to the desktop.
- Install a third-party proxy client (e.g., Proxifier) to redirect traffic to PolarProxy’s SOCKS server.
- See the blog post “[[PolarProxy in Windows Sandbox]]” for full instructions.

## CA trust and client setup

PolarProxy’s root CA certificate must be trusted by all clients. The CA cert is available via:

- File export: `-x <file>` writes `polarproxy.cer` (DER-encoded).
- HTTP server: `--certhttp <port>` serves `http://<proxy>:<port>/polarproxy.cer`.

### Common client setups

| Platform | Instructions |
|----------|--------------|
| **Windows** | GUI: double-click `.cer` → Install Certificate → Trusted Root Certification Authorities. CLI: `certutil -addstore Root C:\polarproxy.cer`. PowerShell: `Import-Certificate`. Disable OCSP checks to avoid revocation alerts. |
| **Firefox** | about:preferences#privacy → Certificates → View Certificates → Authorities → Import `polarproxy.cer` → Trust this CA to identify websites. |
| **Chrome (Windows)** | Settings → Manage certificates → Trusted Root Certification Authorities → Import. |
| **Ubuntu** | `wget http://<proxy>:10080/polarproxy.cer`; `sudo mkdir /usr/share/ca-certificates/extra`; `sudo openssl x509 -inform DER -in polarproxy.cer -out /usr/share/ca-certificates/extra/PolarProxy-root-CA.crt`; `sudo dpkg-reconfigure ca-certificates`. |
| **Android** | Download cert → Settings → Security → Install from SD card → Type “VPN and Apps” → Set device PIN/password. Rooted devices: move cert from user to system store; reboot. |
| **iOS** | Safari: download cert → Settings → General → About → Certificate Trust Settings → Enable full trust. |
| **Java/Python/Node/Golang** | Use the same methods as Burp/Ca certificates (see Ronnie Flathers’ “Proxying and Intercepting CLI Tools”). |

## Routing HTTPS traffic

### Gateway/firewall (iptables)

**Option 1 – PolarProxy on gateway** (eth1 = inside interface):

```bash
sudo iptables -I INPUT -i eth1 -p tcp --dport 10443 -m state --state NEW -j ACCEPT
sudo iptables -t nat -A PREROUTING -i eth1 -p tcp --dport 443 -j REDIRECT --to 10443
```

**Option 2 – PolarProxy on separate machine** (PolarProxy IP: 10.11.12.13):

```bash
sudo iptables -I FORWARD -i eth1 -d 10.11.12.13 -p tcp --dport 10443 -m state --state NEW -j ACCEPT
sudo iptables -t nat -A PREROUTING -i eth1 -p tcp --dport 443 -j DNAT --to 10.11.12.13:10443
# Optional (if reverse traffic bypasses gateway)
sudo iptables -t nat -A POSTROUTING -o eth1 -d 10.11.12.13 -p tcp --dport 10443 -j MASQUERADE
```

Ensure `RELATED,ESTABLISHED` rules exist for connection tracking.

**Option 3 – Client PC** (proxies only user 1000’s traffic):

```bash
sudo iptables -I INPUT -p tcp --dport 10443 -j ACCEPT
sudo iptables -t nat -A OUTPUT -m owner --uid 1000 -p tcp --dport 443 -j REDIRECT --to 10443
```

Run PolarProxy as root or a different user to avoid loopback.

## Accessing decrypted traffic

- **File output**: `-w <file>` (single PCAP) or `-o <directory>` (hourly rotated).
- **PCAP-over-IP streaming**: `--pcapoverip <port>` serves decrypted packets over TCP. Access from Wireshark: `TCP@127.0.0.1:<port>`.
- **Real-time pipe to tool**: `./PolarProxy -p 10443,80,443 --certhttp 10080 -w - | wireshark -k -i -`.

## Licensing

| Tier | Bytes/day | Sessions/day | Rule matches/day | Price |
|------|-----------|--------------|------------------|-------|
| None (free) | 10 GB | 10,000 | 10,000 | Free |
| Level 1 | 100 GB | 100,000 | 100,000 | Contact Netresec |
| Level 2 | 300 GB | 300,000 | 300,000 | Contact Netresec |
| Level 3 | 1 TB | 1,000,000 | 1,000,000 | Contact Netresec |
| Offline | Unlimited | Unlimited | Unlimited | Contact Netresec |

- Free tier ceases decryption beyond limits but continues forwarding (undecrypted).
- Pro-bono researchers/analysts can obtain free L1-L3 licenses after vetting (especially malware sandbox PCAP sharing).

## Command line reference (selected)

| Option | Description |
|--------|-------------|
| `-p [IP:]listen-port,decrypted-port[,external-port]` | Transparent proxy port mapping. |
| `-x <file>` | Export CA cert (DER). |
| `--certhttp <port>` | Serve CA cert via HTTP. |
| `-w <file>` | Write PCAP (use `-` for stdout). |
| `-o <directory>` | Hourly rotated PCAP directory. |
| `--connect <host>` | Forward all sessions to another proxy. |
| `--terminate` | Terminate TLS and forward plaintext. |
| `--leafcert <config>` | Configure server leaf cert generation. |
| `--clientcert DOMAINS:FILE:PWD` | Use client cert for outgoing mTLS. |
| `--socks [IP:]PORT` | Run SOCKS proxy. |
| `--haproxy [IP:]PORT` | Run HAProxy PROXY protocol listener. |
| `--httpconnect [IP:]PORT` | Run HTTP CONNECT proxy. |
| `--pcapoverip [IP:]PORT` | Serve PCAP-over-IP stream. |
| `--ruleset <file>` | Load JSON ruleset (match: domain_in_file, action: block/bypass/encrypt/inspect/terminate). |
| `--bypass <file>` | Regex file for domains to bypass decryption. |
| `--bypassexact <file>` | Exact-string bypass list. |
| `--cacert load:FILE:PASSWORD` | Load pre-generated root CA PKCS12. |
| `--autoflush <seconds>` | Auto-flush buffered packets. |

See `PolarProxy --helphtml` for full CLI documentation.

## Frequently Asked Questions

| Q | A |
|---|---|
| **Can PolarProxy listen on a high port (≥1024) without root?** | Yes: `-p 10443,80,443` listens on 10443, writes decrypted as TCP 80, connects externally on 443. |
| **Does it use a static CA?** | No — generates a unique CA on first run per host. |
| **TLS 1.3 support?** | Yes. |
| **ESNI support?** | No. |
| **Use own CA certificate?** | Yes: `--cacert load:FILE:PASSWORD`. |
| **Client cert for mTLS?** | Yes: `--clientcert`. |
| **PEM→PKCS12 conversion?** | `openssl pkcs12 -export -out cert.p12 -in cert.pem -inkey key.pem`. |
| **Browser proxy settings?** | Use SOCKS or HTTP CONNECT mode. |
| **PEM import error?** | Export is DER; convert: `openssl x509 -inform DER -in polarproxy.cer -out polarproxy-pem.crt`. |
| **Bypass whitelist?** | Use `--bypass <regex-file>` or TLS firewall `bypass` action. |
| **Windows OCSP alerts?** | Disable in Internet Options → Advanced → Security → uncheck “Check for server certificate revocation”. |
| **Decrypted protocols?** | Any protocol inside TLS (HTTPS/HTTP/2/WebSockets, DNS-over-TLS, FTPS, SMTPS, IMAPS, POP3S, SIP-TLS, MQTTS). |
| **Non-TLS (HTTP/SSH/FTP)?** | Not generally. Recommend tcpdump; use `--nontls forward` or `--writeall` only for edge cases. |
| **Alert on malicious traffic?** | No — PCAP must be analyzed in an IDS. TLS firewall mode can block/inspect suspicious traffic. |
| **Difference from mitmproxy/Burp?** | PolarProxy does not modify decrypted data; it only decrypts and re-encrypts. Unique PCAP output. |
| **badssl.com behavior?** | Preserves original cert properties (expired, self-signed, wrong hostname). |
| **Free for commercial use?** | Yes (CC BY-ND 4.0), within daily limits. |
| **Include in another product?** | Yes, with attribution (see CC BY-ND 4.0). Included in REMnux. |
| **Decrypt from pcap with key log?** | No — PolarProxy must participate in the handshake. Use Wireshark with `SSLKEYLOGFILE`. |
| **No packets in PCAP after service start?** | Buffered writes; restart service to flush, or use `--autoflush`. |
| **StartTLS/Explicit TLS?** | Not supported (SMTP/IMAP STARTTLS, FTPS AUTH TLS). |
| **FIPS 140 compliant?** | No. |

## Key Insights

- **Transparent decryption**: PolarProxy intercepts TLS traffic without modifying the decrypted payload, preserving original content for accurate forensic analysis.
- **Multiple deployment modes**: Supports forward/reverse/termination/in-line proxies, mTLS, SOCKS, HAProxy, HTTP CONNECT, and a rule-based TLS firewall.
- **Cross-platform and containerized**: Runs natively on Linux, macOS, Windows and in Docker/Podman containers or Windows Sandbox.
- **Licensing tiered by throughput**: Free tier allows 10 GB/day or 10,000 sessions/day; commercial licenses scale to unlimited.
- **Pro-bono support**: Researchers and analysts performing malware analysis for public good can obtain free commercial-tier licenses after vetting.

## Relationships

- **Upstream**: [[Netresec]] — Vendor that develops and distributes PolarProxy.
- **Downstream**:
  - [[Suricata]] — IDS used to analyze PolarProxy PCAP output for alerting.
  - [[Arkime]] — Capture system that can consume PolarProxy's decrypted traffic.
  - [[Security Onion]] — Distribution that integrates PolarProxy for TLS inspection.
- **Related**:
  - [[TLS 1.3]] — Supported by PolarProxy; ESNI is not.
  - [[mTLS]] — PolarProxy can perform mutual TLS handshakes on behalf of clients.
  - [[PCAP]] — Decrypted traffic is exported in PCAP format for offline analysis or PCAP-over-IP streaming.

- **Contrast**:
  - [[mitmproxy]] — Modifies decrypted data; PolarProxy only decrypts and re-encrypts.
  - [[Burp Suite]] — Designed for web app testing; PolarProxy focuses on network forensics.
  - [[Fiddler]] — Similar proxying but PolarProxy uniquely outputs PCAP for IDS integration.

- **Use-case mapping**:
  - **Malware sandbox analysis** → PolarProxy transparent forward proxy → Suricata alerts.
  - **Incoming service monitoring** → Reverse proxy mode.
  - **Legacy client mTLS** → mTLS proxy mode with `--clientcert`.
  - **HAProxy integration** → HAProxy mode with PROXY protocol v1.
  - **Local dev sandbox** → Windows Sandbox + Proxifier → decrypted traffic inspection.

- **References**:
  - [[Security Onion blog: Sniffing Decrypted TLS Traffic with Security Onion]]
  - [[Arkime blog: Capturing Decrypted TLS Traffic with Arkime]]
  - [[Netresec blog: Reverse Proxy and TLS Termination]]
  - [[Netresec blog: PolarProxy in Docker]]
  - [[Netresec blog: PolarProxy in Windows Sandbox]]
  - [[Netresec blog: Raspberry Pi WiFi Access Point with TLS Inspection]]

- **Tools chain**:
  - **Capture** → PolarProxy (decryption + PCAP export).
  - **Offline analysis** → Wireshark or NetworkMiner.
  - **Real-time analysis** → IDS (Suricata/Zeek) reading PCAP-over-IP.
  - **Search/retention** → Arkime (for large-scale storage and querying).

## See also

- [[Suricata]] — IDS to analyze PolarProxy PCAP output.
- [[Arkime]] — Capture and search decrypted traffic.
- [[Security Onion]] — Integrated deployment guide.
- [[Netresec]] — Vendor home page.

## Sources

- id: netresec-polarproxy
  type: article
  url: https://www.netresec.com/?page=PolarProxy
  file: raw/articles/polarproxy-tls-proxy.md
  ingested: "2026-05-04"
