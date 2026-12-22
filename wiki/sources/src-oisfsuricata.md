---
title: "Suricata — Project, QA Process, Security Policy and Library Embedding"
aliases:
  - "Synthesis — OISF/suricata GitHub repository capture"
type: source-synthesis
domain: infrastructure
status: synthesized
confidence: high
maturity: seed
layer: 1
created: 2026-12-18
updated: 2026-12-18
sources:
  - id: oisfsuricata
    type: article
    url: https://github.com/OISF/suricata
    file: raw/articles/oisfsuricata.md
    title: "OISF/suricata — README, SECURITY.md, examples/lib, rules/README (deep fetch of 6 key files beyond README)"
    ingested: 2026-05-04
tags:
  - suricata
  - ids
  - ips
  - nsm
  - network-security
  - intrusion-detection
  - qa-process
  - security-policy
  - libsuricata
  - suricata-rules
  - open-source-governance
relationships:
  - verb: COMPLEMENTS
    targets:
      - "[[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]]"
      - "[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]]"
      - "[[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]]"
      - "[[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Setting Up IPS/Inline for Linux]]"
---

## Summary

Project-level capture of the official OISF/suricata GitHub repository (deep fetch: README plus 5 key files — `.readthedocs.yaml`, `SECURITY.md`, three `examples/lib/` READMEs, and `rules/README.md`). It documents what Suricata is (an IDS/IPS/NSM engine), why its QA process is so heavy (it handles mostly untrusted input in security-critical modes), the staged contribution/QA pipeline, the formal security vulnerability policy with severity tiers and CVE/GHSA handling, how to embed `libsuricata` into custom applications (in-tree and out-of-tree builds), and the reserved signature-ID (SID) allocation scheme for rule authors. Complements the docs-chapter syntheses already in the vault (installation, quickstart, suricata.yaml configuration, IPS/inline setup).

## What Suricata Is

Suricata is a network IDS, IPS and NSM (Network Security Monitoring) engine developed by the OISF (Open Information Security Foundation) and the community. The README frames it as a high-stakes security tool: it deals with "mostly untrusted input," and mishandling it has serious consequences — in IPS mode a crash can knock a network offline; in passive mode a compromise of the IDS can leak critical/confidential data; missed detection can mean undetected network compromise. In many common deployments the IDS/IPS is directly reachable by an attacker. Official resources: suricata.io (home), the Suricata docs site (user + dev guides), a Redmine bug tracker, and a user support forum.

## The QA Process (Why Contribution Is Lengthy)

Because of the stakes above, Suricata runs an extensive multi-stage QA process. The README explicitly sets expectations: acceptance testing is strict and "almost all of the tests above are used as acceptance tests. If something fails, it's up to you to address this in your code."

High-level contribution flow:

1. **GitHub-CI based checks** — run automatically on every pull request.
2. **Review** by team and community devs.
3. **Private QA runs** — OISF team submits builds to a private QA setup (private because of the nature of the test traffic). The final QA takes at least a few hours and generally runs overnight.

What the private QA currently runs:

- Extensive build tests across different OSes, compilers, optimization levels, and configure features
- Static analysis: cppcheck, scan-build
- Runtime analysis: valgrind, AddressSanitizer (ASAN), LeakSanitizer (LSAN)
- Regression tests for past bugs
- Output validation of logging
- Unix socket testing
- pcap-based fuzz testing with ASAN and LSAN
- Traffic-replay-based IDS and IPS tests

Depending on the change, further manual tests may run: multi-gigabit traffic replay, multi-terabyte pcap collection processing, fuzz testing lasting days or weeks, pcap-based and live performance testing. One QA step runs **post-merge**: builds are submitted to the Coverity Scan program (limited to once per day by the free service).

### FAQ Highlights (Governance Norms)

- **PR acceptance** depends on code quality, usefulness (for new features), blast radius on other code, and performance-regression risk. Major/high-risk features may land in the next major version.
- **PRs are replaced, not amended**: "we expect a new pull request for every change." Feedback on a PR is expected to result in an improved replacement PR; closed PRs can still host discussion. A PR closed without comments is likely a QA failure — fix CI immediately unless the failure looks wrong.
- **Zero-warning policy**: the project does not accept warnings or errors to stay. Options are suppressions (where tools like valgrind/DrMemory support them), disabling specific warnings, or in exceptional cases refactoring code to work around a static-checker false positive. Rationale: warnings get ignored and then hide real issues.
- **"I think your QA test is wrong"** — discussable, but "more often it's the code that turns out to be wrong."
- **CLA required**: contributions require signing a contributor license agreement to keep ownership of Suricata in one hand — the Open Information Security Foundation.

## Security Policy (SECURITY.md)

As a security tool itself, Suricata maintains a formal vulnerability policy:

### Severity Levels

| Severity | Definition | Handling |
|----------|------------|----------|
| **CRITICAL** | Tier 1 features enabled by default; disrupts service availability causing severe loss of visibility/availability. Remotely triggerable traffic-based code execution, crashes, or wide-scope evasions | Kept private; triggers a new release of all supported versions; addressed ASAP |
| **HIGH** | Lower risk than critical — disabled-by-default Tier 1, Tier 2/Community features, or less likely exploitable | Kept private; new release of all supported versions; aim for privacy window no longer than a month |
| **MODERATE** | Crashes or evasion in Tier 2/Community features not enabled by default | Private until next release; releases roll up several such flaws at once |
| **LOW** | Issues affecting only command-line utilities or unlikely configurations | Fixed in latest dev versions ASAP; may be backported; changelog security ticket, may not trigger a release |

### CVE / GHSA Handling

- CVE IDs are requested when appropriate; multiple issues may share one CVE.
- OISF works with the GitHub CNA through GitHub Security Advisories (GHSA).
- GHSA advisories are published at least **2 weeks after** the public release addressing the issue, together with the redmine security tickets.
- Severity assessment is based on past experience, versions affected, defaults, exploitation complexity, affected code, and use cases. Affected code carries a support tier (Tier 1, Tier 2, Community, Unmaintained — documented on the support-status page).

### Reporting

Report to `security@oisf.net` with as much detail as possible (pcaps, attack scripts, potential fixes; state whether shared data may enter public CI/QA). OISF assigns severity, shares the assessment, opens a private security ticket, and credits reporters in release notes/announcements/GHSA unless the reporter opts out (a GitHub handle is requested for GHSA credit). Reporters can request CVEs themselves or let OISF do it. **OISF does not participate in bug bounty programs** and offers no rewards for reports.

## Embedding libsuricata (examples/lib/)

Three example programs show how to use the Suricata library with custom packets and threading, each buildable two ways:

- **In-tree**: the build system generates a Makefile — just run `make`.
- **Out-of-tree**: install the library and headers (`make install-library`, `make install-headers`), then `make -f Makefile.example`; for non-standard install locations put `libsuricata-config` on the PATH (e.g. `PATH=/opt/suricata/bin:$PATH`).

The examples:

| Example | Purpose | Run form |
|---------|---------|----------|
| `simple` | Minimal library usage | — |
| `custom` | Own packets and threads; PCAP-driven | `./custom -l . -- filename.pcap` (args before `--` pass through to Suricata; args after `--` go to the example) |
| `live` | Live capture from network interfaces with custom packet handling | `sudo ./live -i eth0 -- -l . -S rules.rules`; multiple `-i` options create one worker thread per interface, up to 16 interfaces |

The `live` example documents the shutdown sequence: each worker thread may call `EngineStop` when its capture ends; the main loop waits for this signal, performs `SuricataShutdown` concurrently with per-thread `SCTmThreadsSlotPacketLoopFinish`, then joins all worker threads before `GlobalsDestroy`.

## Reserved SID Allocations (rules/README.md)

Unless otherwise noted, each component or protocol is allocated **1000 signature IDs**. Reserved blocks include:

- **Components**: Decoder 2200000–2200999, Stream 2210000–2210999, Generic App-Layer 2260000–2260999.
- **App-layer protocols** (1000 SIDs each): SMTP 2220000, HTTP 2221000, NTP 2222000, NFS 2223000, IPsec 2224000, SMB 2225000, Kerberos 2226000, DHCP 2227000, SSH 2228000, MQTT 2229000, TLS 2230000, QUIC 2231000, FTP 2232000, POP3 2236000, LDAP 2237000, DNS 2240000, PGSQL 2241000, mDNS 2242000, MODBUS 2250000, DNP3 2270000, HTTP2 2290000 (each start–end inclusive of its 1000-ID block).

This is the namespace rule custom and built-in rule authors must respect — the practical reason local rule development should stay inside non-reserved SID ranges.

## Relevance to This Vault

- Pairs with the four existing Suricata docs syntheses: those cover *operating* Suricata (install, quickstart, suricata.yaml, inline IPS); this capture covers *project governance and engineering* — QA gates, security disclosure, library embedding, and rule-SID hygiene.
- Useful when standing up or auditing this host's IDS/IPS posture (see the IPS/inline setup page for deployment specifics).
- The strict zero-warning QA + nightly private regression + overnight fuzz cadence is itself a reusable model for high-assurance software projects in this vault.

## Key Insights

1. **QA severity follows threat model**: the entire contribution process (nightly private regression, ASAN/LSAN fuzzing, zero-warning policy) exists because Suricata parses untrusted traffic in security-critical modes — a crash in IPS mode knocks networks offline, and the engine is often directly attacker-reachable.
2. **Zero-warning is enforced by policy, not tooling**: warnings are never left in output; the only escapes are tool-level suppressions or refactoring around checker false positives, because ignored warnings hide real defects.
3. **PRs are replace, not amend**: Suricata expects a fresh pull request per change; a PR closed without comments is almost certainly a QA/CI failure.
4. **Formal tiered disclosure**: four severity levels (CRITICAL/HIGH/MODERATE/LOW) map onto feature tiers (Tier 1/2/Community/Unmaintained) and defaults; GHSA advisories publish ≥2 weeks post-release; no bug bounties — reporting goes to security@oisf.net with pcaps and repro detail.
5. **libsuricata makes Suricata embeddable**: in-tree and out-of-tree builds are both supported via generated Makefiles (`make install-library` / `make -f Makefile.example`), with examples for simple use, custom packet/PCAP handling, and live multi-interface capture (one worker thread per `-i`, up to 16 interfaces, documented EngineStop shutdown sequence).
6. **Reserved SIDs are 1000-ID blocks per protocol**: HTTP 2221000, TLS 2230000, DNS 2240000, etc.; custom rule authors must stay out of these ranges (Decoder/Stream/Generic App-Layer blocks included).
7. **Ownership is centralized via CLA**: contributions require a contributor license agreement keeping Suricata's ownership with the OISF.

## Relationships

- COMPLEMENTS: [[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]] — install paths and build dependencies; this capture adds the project's build/QA governance around those artifacts
- COMPLEMENTS: [[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]] — first-run operation; this capture covers the engineering/QA context behind the engine
- COMPLEMENTS: [[src-121-suricatayaml-mdash-suricata-900-dev-documentation|Suricata Configuration]] — suricata.yaml governs engine behavior; this capture documents how changes to the engine itself are gated
- COMPLEMENTS: [[src-232-setting-up-ipsinline-for-linux-mdash-suricata-900-dev-documentation|Setting Up IPS/Inline for Linux]] — IPS deployment is exactly the mode whose crash/compromise consequences drive the strict QA policy

## Backlinks

[[src-3-installation-mdash-suricata-900-dev-documentation|Suricata Installation]]
[[src-2-quickstart-guide-mdash-suricata-900-dev-documentation|Quickstart Guide to Suricata IDS/IPS]]
[[Suricata Configuration]]
[[Setting Up IPS/Inline for Linux]]
[[src-polarproxy-tls-proxy|Synthesis — PolarProxy: Netresec's Transparent TLS Inspection Proxy (Nine Modes of Operation, PCAP-Output Design, and the TLS-Firewall Rule Engine)]]
