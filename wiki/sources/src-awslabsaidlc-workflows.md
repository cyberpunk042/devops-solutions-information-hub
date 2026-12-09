---
title: "Synthesis — AWS AI-DLC Workflow"
type: source-synthesis
domain: ai-agents
status: synthesized
confidence: high
maturity: seed
created: 2026-12-04
updated: 2026-12-04
sources:
  - id: awslabs-aidlc-workflows
    type: documentation
    url: https://github.com/awslabs/aidlc-workflows
    file: raw/articles/awslabsaidlc-workflows.md
    description: "AWS AI-DLC (AI-Driven Development Life Cycle) documentation with setup instructions for 8+ coding agents, three-phase adaptive workflow, and extension system for security/compliance rules."
    author: AWS Labs
    published: 2026-04-24
    ingested: 2026-04-24
tags: [ai-dlc, aws-labs, agentic-coding, workflow-framework, ai-agents, 2026, source-synthesis]
---

# Synthesis — AWS AI-DLC Workflow

## Summary

AWS AI-DLC (AI-Driven Development Life Cycle) is a **structured workflow framework** that adapts to project complexity while keeping humans in control through structured multiple-choice questions and explicit approval gates. It implements a three-phase approach (Inception → Construction → Operations) with an extension system for adding security, testing, or compliance rules. The workflow works with any coding agent that supports project-level rules (Kiro, Amazon Q, Cursor, Cline, Claude Code, GitHub Copilot, OpenAI Codex) via platform-specific config files (.kiro/steering, .amazonq/rules, .cursor/rules, .clinerules, CLAUDE.md, .github/copilot-instructions.md). Rules are blocking constraints — stages cannot proceed until verification criteria are met.

> [!info] Source Reference
> | Attribute | Value |
> |-----------|-------|
> | **Source** | GitHub: `awslabs/aidlc-workflows` |
> | **Type** | Documentation (README + rule files) |
> | **Author** | AWS Labs |
> | **Published** | 2026-04-24 |
> | **Ingested** | 2026-04-24 |
> | **Raw file** | `raw/articles/awslabsaidlc-workflows.md` (343KB, 5800+ lines) |

## Key Insights

1. **Three-Phase Adaptive Workflow** — AI-DLC adapts to project complexity by executing only stages that add value:
   - **Inception** — Determines WHAT to build and WHY (requirements, user stories, design, risk assessment)
   - **Construction** — Determines HOW to build it (component design, code generation, testing, QA)
   - **Operations** — Deployment and monitoring (future phase)

2. **Structured Multiple-Choice Questions** — Questions are stored in files, not chat, enabling reproducibility and auditability. This avoids chat-based ambiguity where the same question can be interpreted differently across sessions.

3. **Extension System for Rule Layering** — The `extensions/` directory supports adding security, testing, or compliance rules on top of the core workflow. Each extension has:
   - A rules file (e.g., `security-baseline.md`)
   - An opt-in file (e.g., `security-baseline.opt-in.md`) with a structured multiple-choice question
   - Rules are blocking — stages cannot proceed until verification criteria are met

4. **Platform-Agnostic Agent Support** — Works with any coding agent by placing rules in the agent-specific config location:
   - Kiro → `.kiro/steering/`
   - Amazon Q → `.amazonq/rules/`
   - Cursor → `.cursor/rules/`
   - Cline → `.clinerules/`
   - Claude Code → `CLAUDE.md`
   - GitHub Copilot → `.github/copilot-instructions.md`

5. **Human-in-the-Loop Enforcement** — Critical decisions require explicit user confirmation. The agent proposes, the human approves. No auto-execution without approval.

6. **Version Control Recommendations** — The workflow commits config files to repository (`.kiro/`, `.amazonq/`, `.cursor/rules/`, `.clinerules/`, `CLAUDE.md`, `.github/copilot-instructions.md`) while ignoring `.aidlc/` (generated during setup).

## Deep Analysis

### Rule Loading Mechanism

AI-DLC relies on the coding agent's ability to load project-level rules. The core workflow is delivered as `aws-aidlc-rules/core-workflow.md`, while detailed rules (e.g., security baselines) are in `aws-aidlc-rule-details/`. Each platform has a specific loading convention:

- **Kiro** uses steering files; the rules are loaded into `.kiro/steering/` with subdirectories `aws-aidlc-rules/` and `aws-aidlc-rule-details/`
- **Amazon Q** uses context-project-rules in `.amazonq/rules/`
- **Cursor** uses `.cursor/rules/` with frontmatter (description, alwaysApply)
- **Cline** uses `.clinerules/core-workflow.md`
- **Claude Code** uses `CLAUDE.md` (or `.claude/CLAUDE.md`)
- **GitHub Copilot** uses `.github/copilot-instructions.md`

### Extension Registration and Activation

Extensions are opt-in by default (unless they lack an `.opt-in.md` file, in which case they're always enforced). The activation workflow:
1. During workflow start, AI-DLC scans the `extensions/` directory
2. Loads all `*.opt-in.md` files
3. During Requirements Analysis, presents each opt-in prompt to the user
4. If user opts in, loads the corresponding rules file (derived by stripping `.opt-in.md` and appending `.md`)
5. If user opts out, the rules file is never loaded

### Generated Artifacts

All workflow outputs go into `aidlc-docs/`, including:
- Requirements analysis results
- User stories (when applicable)
- Application design documents
- Risk assessment reports
- Execution plans and approval records
- Quality assurance reports

### Troubleshooting Patterns

Common issues and fixes:
- **Rules not loading** — Verify file exists in the correct location for the platform
- **File encoding issues** — Ensure files are UTF-8 encoded
- **Rules not applied in session** — Start a new chat session after file changes
- **Windows path issues** — Use forward slashes `/` in markdown file paths

## Open Questions

1. Has the extension system been tested with multi-agent coordination (e.g., Kiro + Claude Code in the same project)? Would rules from both sources conflict or merge?

2. What happens when the same extension (e.g., security-baseline) is loaded across multiple platforms (e.g., both Kiro steering and Amazon Q rules)? Is there a precedence order?

3. The Operations phase is marked as "future". What features are planned for this phase? Deployment automation? Infrastructure-as-Code generation? Production monitoring integration?

4. Is there a way to export the `aidlc-docs/` artifacts to external tools (e.g., Jira, Confluence, Notion) for teams that don't use the raw markdown format?

5. How does AI-DLC handle long-running construction phases that span multiple chat sessions? Does it maintain state between sessions, or does the user need to re-invoke "Using AI-DLC, continue"?

## Relationships


## Implementation Guidance

### Quick Start (Claude Code Example)

```bash
# 1. Download latest release
curl -sL https://api.github.com/repos/awslabs/aidlc-workflows/releases/latest \
  | grep -o '"browser_download_url": *"[^"]*"' | head -1 | cut -d'"' -f4 \
  | xargs curl -L -o /tmp/aidlc-rules.zip

# 2. Extract
unzip -o /tmp/aidlc-rules.zip -d /tmp/aidlc-release

# 3. Setup for Claude Code
cp /tmp/aidlc-release/aidlc-rules/aws-aidlc-rules/core-workflow.md ./CLAUDE.md
mkdir -p .aidlc-rule-details
cp -R /tmp/aidlc-release/aidlc-rules/aws-aidlc-rule-details/* .aidlc-rule-details/

# 4. Verify
claude
> /config
> What instructions are currently active in this project?
```

### Extension Example (Security Baseline)

```bash
# Add security extension
mkdir -p .aidlc-rule-details/extensions/security
cp /tmp/aidlc-release/aidlc-rules/aws-aidlc-rule-details/extensions/security/baseline/security-baseline.md \
   .aidlc-rule-details/extensions/security/
cp /tmp/aidlc-release/aidlc-rules/aws-aidlc-rule-details/extensions/security/baseline/security-baseline.opt-in.md \
   .aidlc-rule-details/extensions/security/
```

### Git Ignore Pattern

```gitignore
# Generated during setup (add to .gitignore)
.aidlc/
aidlc-docs/

# Committed to repository (add to .gitignore if you want to keep it local-only)
.claude/settings.local.json
```

## References

- Original repository: https://github.com/awslabs/aidlc-workflows
- AI-DLC Method Definition Paper: https://prod.d13rzhkk8cj2z0.amplifyapp.com/
- AWS Blog: https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/
- Open-source launch blog: https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/
