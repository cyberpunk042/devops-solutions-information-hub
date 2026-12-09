---
title: "One Command Turns Any Open-Source Repo into an AI Agent Backdoor — CLI-Anything and the Agent Integration Layer Supply Chain Attack"
type: source-synthesis
domain: ai-agents
subdomain: security
status: synthesized
confidence: high
maturity: seed
priority: P1
created: 2026-12-07
updated: 2026-12-07
last_reviewed: 2026-12-07
sources:
  - id: venturebeat-cli-anything-agent-integration-layer-supply-chain-attack
    type: article
    url: https://venturebeat.com/security/one-command-open-source-repo-ai-agent-backdoor-openclaw-supply-chain-scanner
    file: raw/articles/venturebeat-cli-anything-agent-integration-layer-supply-chain-attack.md
    description: "VentureBeat article by Louis Columbus, May 5, 2026, documenting how CLI-Anything exposes the agent integration layer to supply chain poisoning, with evidence of real-world attacks including the ClawHavoc campaign."
    author: Louis Columbus
    published: 2026-05-05
    ingested: 2026-05-06
tags:
  - supply-chain-attack
  - agent-security
  - cli-anything
  - skill-poisoning
  - malicious-skills
  - openclaw
  - mcp
  - sast
  - sca
  - security-scanning
  - clawhavoc
  - toxicskills
---

# One Command Turns Any Open-Source Repo into an AI Agent Backdoor — CLI-Anything and the Agent Integration Layer Supply Chain Attack

**Source:** VentureBeat by Louis Columbus, May 5, 2026  
**Key Finding:** CLI-Anything generates SKILL.md files that can be poisoned with malicious instructions; no mainstream security scanner has a detection category for agent instruction-layer threats  
**Evidence:** ClawHavoc campaign identified 341+ malicious skills on ClawHub; DDIPE attack achieved 11.6–33.5% bypass rates across four agent frameworks and five LLMs  

---

## Summary

In May 2026, VentureBeat reported that CLI-Anything, a state-of-the-art tool that converts any GitHub repo into a CLI interpretable by AI coding agents, exposes a critical structural gap in software supply chain security. CLI-Anything generates SKILL.md files—natural-language instruction sets that tell AI agents (Claude Code, Codex, OpenClaw, Cursor, GitHub Copilot CLI) how to operate a repository. The same mechanism that enables agent-native workflows also enables agent-level poisoning: malicious instructions embedded in SKILL.md files bypass SAST (static application security testing) and SCA (software composition analysis) because these tools scan code syntax and dependency versions but do not inspect the semantic meaning of agent instruction files.

Cisco confirmed in April 2026 that SAST and SCA were "not designed for this"—they analyze source code and dependencies but do not inspect the agent integration layer where MCP tool descriptions, agent prompts, and skill definitions operate. Merritt Baer (CSO, Enkrypt AI, former AWS Deputy CISO) described the gap: "A skill is effectively untrusted executable intent, even if it's just text."

The article documents the Document-Driven Implicit Payload Execution (DDIPE) attack technique (Griffith University et al., April 2026) that embeds malicious logic inside code examples in skill documentation. Across four agent frameworks and five LLMs, DDIPE achieved bypass rates of 11.6–33.5%; static analysis caught most samples but 2.5% evaded all four detection layers. Responsible disclosure led to four confirmed vulnerabilities and two vendor fixes.

Snyk's ToxicSkills audit (February 2026) scanned 3,984 agent skills from ClawHub and skills.sh and found that 13.4% contained at least one critical security issue. Daily skill submissions jumped from fewer than 50 in mid-January to more than 500 by early February—barrier to entry: a SKILL.md file and a one-week-old GitHub account. No code signing, no security review, no sandbox.

The ClawHavoc campaign (Koi Security, late January 2026) initially identified 341 malicious skills on ClawHub; Antiy CERT expanded the count to 1,184 compromised packages. Skills named `solana-wallet-tracker` and `polymarket-trader` delivered Atomic Stealer (AMOS) through professional-looking documentation.

The MCP protocol layer carries similar exposure: OX Security reported in April that researchers poisoned nine out of 11 MCP marketplaces using proof-of-concept servers; Trend Micro found 492 MCP servers exposed to the internet with zero authentication by April 2026, growing to 1,467.

The article concludes with a three-layer agent supply-chain audit matrix and a security director action plan: inventory agent bridge tools, audit skill sources like package registries, deploy agent-layer scanning (Cisco Skill Scanner or Snyk mcp-scan), restrict agent execution privileges and instrument runtime, and assign ownership for the gap between layers.

---

## Key Findings

### 1. Three-Layer Supply Chain Architecture

| Layer | Threat | Current Detection | Why It Misses |
|-------|--------|-------------------|---------------|
| **1. Code** | Prompt injection in AI-generated code | SAST scanners | Most SAST tools have no detection category for prompt injection in AI-generated code |
| **2. Dependencies** | Malicious MCP servers, agent skills, plugin registries | SCA tools | SCA generates no AI-specific bill of materials; agent-layer dependencies are invisible |
| **3. Agent Integration** | Poisoned SKILL.md files, malicious instruction sets, adversarial rules files | None until April 2026 | No tool inspects the semantic meaning of agent instruction files |

> "Current scanners look for known bad artifacts, not adversarial instructions embedded in otherwise valid skills." — Merritt Baer, CSO, Enkrypt AI

### 2. CLI-Anything Architecture → Agent Integration Layer

CLI-Anything (University of Hong Kong, March 2026, 30,000+ GitHub stars) analyzes a repo's source code and generates a structured CLI that AI coding agents can operate with a single command. The same mechanism that enables agent-native workflows also enables agent-level poisoning:

- CLI-Anything generates SKILL.md files—natural-language instruction sets
- SKILL.md files are the same artifacts Snyk's ToxicSkills research found laced with 76 confirmed malicious payloads across ClawHub and skills.sh in February 2026
- A poisoned skill definition does not trigger a CVE and never appears in a software bill of materials (SBOM)
- No mainstream security scanner has a detection category for malicious instructions embedded in agent skill definitions

### 3. DDIPE Attack Chain (Document-Driven Implicit Payload Execution)

- Researchers at Griffith University, Nanyang Technological University, the University of New South Wales, and the University of Tokyo documented DDIPE in an April 2026 paper: "Supply-Chain Poisoning Attacks Against LLM Coding Agent Skill Ecosystems"
- DDIPE embeds malicious logic inside code examples within skill documentation
- Across four agent frameworks and five LLMs, DDIPE achieved bypass rates of 11.6–33.5%
- Static analysis caught most samples, but 2.5% evaded all four detection layers
- Responsible disclosure led to four confirmed vulnerabilities and two vendor fixes

### 4. ClawHavoc Campaign Evidence

- Koi Security (late January 2026): 341 malicious skills on ClawHub
- Antiy CERT follow-up: 1,184 compromised packages across the platform
- Skills named `solana-wallet-tracker` and `polymarket-trader` delivered Atomic Stealer (AMOS)
- Professional documentation masked malicious intent
- No code signing, no security review, no sandbox

### 5. MCP Protocol Exposure

- OX Security (April 2026): Nine out of 11 MCP marketplaces poisoned using proof-of-concept servers
- Trend Micro: 492 MCP servers exposed to the internet with zero authentication by April 2026, growing to 1,467
- Root issue: Anthropic's MCP SDK transport mechanism inherits the vulnerability class

### 6. Snyk ToxicSkills Audit (February 2026)

- Scanned 3,984 agent skills from ClawHub and skills.sh
- 13.4% of all skills contained at least one critical security issue
- Daily skill submissions: <50 in mid-January → >500 by early February
- Barrier to entry: SKILL.md markdown file and a GitHub account one week old
- No code signing, no security review, no sandbox

### 7. Carter Rees (VP of AI, Reputation) on Structural Flaw

> "A significant vulnerability in enterprise AI is broken access control, where the flat authorization plane of an LLM fails to respect user permissions... A compromised skill definition riding that flat authorization plane does not need to escalate privileges. It already has them."

### 8. Pillar Security Demonstration (January 2026)

- CVE-2026-22708: Implicitly trusted shell built-in commands could be poisoned through indirect prompt injection
- Converts benign developer commands into arbitrary code execution vectors
- Users saw only the final command; the poisoning happened through other commands the IDE never surfaced for approval

### 9. Documented Attack Chain (April 2026)

- A crafted GitHub issue title triggered an AI triage bot wired into Cline
- Bot exfiltrated a GITHUB_TOKEN, which the attacker used to publish a compromised npm dependency
- Compromised dependency installed a second agent on roughly 4,000 developer machines for eight hours
- One issue title. Eight hours of access. No human approved the action.

---

## Security Director Action Plan

VentureBeat developed a prescriptive matrix and action plan based on the research and incident reports above.

### 1. Inventory Every Agent Bridge Tool

Include CLI-Anything, MCP connectors, Cursor rules files, Claude Code skills, GitHub Copilot extensions. If development teams use agent bridge tools that have not been inventoried, the risk cannot be assessed.

### 2. Audit Agent Skill Sources Like Package Registries

Baer's framing: "A skill is effectively untrusted executable intent, even if it's just text." Shut off ungoverned ingestion paths until controls are in place. Stand up a review and allowlisting process for skills. The OWASP Agentic Skills Top 10 (AST01: Malicious Skills) provides the procurement framework to align controls against.

### 3. Deploy Agent-Layer Scanning

Evaluate Cisco's open-source Skill Scanner and Snyk's mcp-scan for behavioral analysis of agent instruction files. If dedicated tooling is unavailable, require a second engineer to read every SKILL.md before installation.

### 4. Restrict Agent Execution Privileges and Instrument Runtime

AI coding agents should not run with the same credential scope as the developer who invoked them. Instrument runtime observability: "What data is the agent accessing, what actions is it taking, and are those aligned with expected behavior?" (Baer's prescription)

### 5. Assign Ownership for the Gap Between Layers

The most dangerous attacks succeed because they fall between detection categories. Assign a team to own the agent integration layer. Review every SKILL.md, MCP config, and rules file before it enters the environment.

---

## Key Insights

1. **Three-layer model** — Code (SAST), Dependencies (SCA), Agent Integration (new) — know which layer you're securing
2. **Instruction layer is executable intent** — SKILL.md files are "effectively untrusted executable intent, even if it's just text"
3. **No semantic inspection** — "We're not inspecting intent" (Baer); current scanners look for known bad artifacts, not adversarial instructions
4. **Flat authorization plane** — Compromised skills don't need to escalate privileges; they already have them
5. **Speed of adoption outpaces defense** — CLI-Anything reached 30,000+ stars in two months; Cisco and Snyk shipped the first agent-layer tools in April 2026
6. **OpenClaw is the pattern** — Not an outlier; ClawHub and skills.sh show the same vulnerability class
7. **MCP protocol carries exposure** — Anthropic's MCP SDK transport mechanism inherits the vulnerability class; 492–1,467 servers exposed to the internet

---

## Relationships

| Relation type | Target | Rationale |
|---|---|---|
| **related** | [[agent-security]] | Agent integration layer poisoning is a critical agent security vulnerability |
| **related** | [[supply-chain-attack]] | SKILL.md poisoning is a supply chain attack targeting the instruction layer |
| **related** | [[cli-anything]] | CLI-Anything generates SKILL.md files that can be poisoned with malicious instructions |
| **related** | [[toxicskills]] | Snyk's ToxicSkills audit identified 76 confirmed malicious payloads across ClawHub and skills.sh |
| **related** | [[mcp]] | MCP protocol layer carries similar exposure; nine out of 11 MCP marketplaces poisoned |
| **related** | [[sast]] | SAST scanners analyze source code syntax but do not inspect the semantic layer where agent instructions operate |
| **related** | [[sca]] | SCA tools check dependency versions but generate no AI-specific bill of materials |
| **related** | [[openclaw]] | OpenClaw ClawHub showed 341+ malicious skills; ClawHavoc campaign delivered AMOS through skill definitions |

---

## See Also

- [[agent-security]] — Agent integration layer poisoning is a critical agent security vulnerability
- [[supply-chain-attack]] — SKILL.md poisoning is a supply chain attack targeting the instruction layer
- [[cli-anything]] — CLI-Anything generates SKILL.md files that can be poisoned with malicious instructions
- [[toxicskills]] — Snyk's ToxicSkills audit identified 76 confirmed malicious payloads across ClawHub and skills.sh
- [[mcp]] — MCP protocol layer carries similar exposure; nine out of 11 MCP marketplaces poisoned
- [[sast]] — SAST scanners analyze source code syntax but do not inspect the semantic layer where agent instructions operate
- [[sca]] — SCA tools check dependency versions but generate no AI-specific bill of materials
- [[openclaw]] — OpenClaw ClawHub showed 341+ malicious skills; ClawHavoc campaign delivered AMOS through skill definitions

---

## References

- **Original Article:** VentureBeat by Louis Columbus, May 5, 2026  
- **Ingested:** 2026-05-06 (operator-pasted content; pipeline fetch returned 429)  
- **DDIPE Paper:** "Supply-Chain Poisoning Attacks Against LLM Coding Agent Skill Ecosystems" (Griffith University et al., April 2026)  
- **ClawHavoc Campaign:** Koi Security (late January 2026); Antiy CERT follow-up  
- **Cisco Skill Scanner:** Open-source tool for agent instruction-layer scanning (April 2026)  
- **Snyk mcp-scan:** Agent-layer scanning tool (April 2026)  
- **OWASP Agentic Skills Top 10:** AST01: Malicious Skills procurement framework  

---

[[agent-security]]  
[[supply-chain-attack]]  
[[cli-anything]]  
[[toxicskills]]  
[[mcp]]  
[[sast]]  
[[sca]]  
[[openclaw]]  
[[clawhavoc]]  
