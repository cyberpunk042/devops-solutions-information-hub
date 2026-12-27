---
title: "Ground-truth probe 2026-12-27 (hub-evolve) — Decision: Methodology Stage Extension Decisions vs live carriers: 9 models / 5 universal stages unchanged since April; decision 3's status-report template was NEVER created; decision 4's drift-detection cron never built; decision 1's 'summary IS the charter' carrier exists in epic.md; decision 2's Deploy-stage annotations live only on the chain page, not in methodology.yaml"
type: note
domain: log
status: synthesized
confidence: high
created: 2026-12-27
updated: 2026-12-27
authorship_note: "agent-authored evidence log by unattended evolution agent (lane 1 stale-knowledge refresh); read-only probes, no wiki/sovereign-os mutation beyond this log + banner"
sources:
  - id: probe-methodology-yaml-2026-12-27
    type: observation
    file: "wiki/config/methodology.yaml (stages:, models: blocks)"
    description: "Live read 2026-12-27: stages: defines exactly 5 universal stages (document, design, scaffold, implement, test) with readiness ranges 0-25/25-50/50-80/80-95/95-100. models: defines exactly 9 models (feature-development, research, knowledge-evolution, documentation, bug-fix, refactor, hotfix, integration, project-lifecycle) — matching the decision page's premise ('the methodology already has 9 models and 5 stages'). No 'initiation' or 'deploy' stage exists anywhere in the file; no drift-detection model. File last substantively touched by E003 schema additions; the 9-model/5-stage skeleton is stable."
  - id: probe-templates-2026-12-27
    type: observation
    file: "wiki/config/templates/methodology/ + wiki/config/templates/epic.md"
    description: "Live listing 2026-12-27: wiki/config/templates/methodology/ contains adr, design-plan, gap-analysis, infrastructure-analysis, requirements-spec, tech-spec, test-plan — SEVEN templates, and NO status-report.md. git log --all --diff-filter=A for any '*status-report*' path returns zero commits: the template named as decision 3's deliverable was never created (declarations-aspirational pattern). Decision 1's carrier, by contrast, IS live: wiki/config/templates/epic.md line 29 states 'The summary IS the charter — it defines scope boundaries.' — verbatim the fold-initiation-into-Document principle. Status reporting is practiced in ad-hoc form (wiki/log/2026-05-15-*backlog-status-report*.md exists as a named log) but not via a template."
  - id: probe-cron-2026-12-27
    type: observation
    file: "crontab -l + repo scripts/"
    description: "Live check 2026-12-27: user crontab is empty; no drift-detection or periodic-monitoring job exists on ai-workstation for this vault or sovereign-os. tools/ contains no drift checker (grep 'drift' in tools/ hits only lint.py/gateway.py string usage, not drift detection). Decision 4's 'schedule via cron/manual triggers' remains unbuilt — drift detection in the hub is currently ad-hoc (this very lane's staleness probes are the closest living analogue)."
  - id: probe-chain-page-2026-12-27
    type: observation
    file: "wiki/domains/cross-domain/methodology-artifacts/chains/domain-chain-infrastructure.md"
    description: "Live read 2026-12-27 (updated 2026-12-26, banner-borne): the chain page carries the optional deploy-stage artifacts as TABLE ROWS (artifact #18 Production Apply 'terraform apply (production)', #19 Runbook, #20 Monitoring Config) and states 'Unique to infra: Optional deploy stage (production apply), drift detection, state management, cost estimation' — so decision 2's dependency ('updating the Infrastructure domain profile and chain page') was fulfilled at the chain-doc level, but methodology.yaml itself has no deploy stage (by design — the decision kept it out of the universal model). The chain page's sole ecosystem example (devops-control-plane) is historical: ~/devops-control-plane absent per the 2026-12-26 absence probe."
tags: [evidence-log, ground-truth, methodology, stage-extension, deploy-stage, status-report, drift-detection, "2026-12-27", evolution-agent]
---

# Ground-truth probe — Methodology Stage Extension Decisions vs live carriers (2026-12-27)

## Summary

Read-only probe supporting the 2026-12-27 layered refresh of
[[methodology-stage-extension-decisions|Decision — Methodology Stage Extension Decisions]]
(frozen `updated: 2026-04-13`, empty `sources:`), flagged by `pipeline evolve
--stale` this run as the top stale evolved page (sources 'Initiation and
Planning Artifacts' 2026-12-22 and 'Deployment, Closure, and Monitoring
Artifacts' 2026-12-24 both moved). The four decisions' reasoning is unchanged
and internally consistent; what needed verification is which of their
declared carriers actually exist eight-plus months later.

## Findings

1. **The premise held: 9 models, 5 stages, unchanged.** methodology.yaml
   `stages:` still defines exactly the universal 5 (document/design/scaffold/
   implement/test) and `models:` exactly 9 — the 'minimal change with
   documented upgrade path' premise (no 6th stage, no 10th model) is intact.
   Neither `initiation` nor `deploy` nor any drift model was ever added — the
   decisions' NO/defer positions are what the live config actually reflects.

2. **Decision 1 (fold initiation into Document) has a live carrier.**
   `wiki/config/templates/epic.md`: "The summary IS the charter — it defines
   scope boundaries." The operator-directive-traceability requirement sits in
   the same template block. No initiation stage exists — consistent with the
   decision.

3. **Decision 3 (status-report template) was never fulfilled.** The named
   deliverable `wiki/config/templates/methodology/status-report.md` does not
   exist; git history shows it was never created at any path. The
   deployment-closure source page's open question was marked "RESOLVED: Yes —
   lightweight template" but the template is absent — another instance of the
   hub's recurring "declarations are aspirational until infrastructure
   verifies them" pattern (same verdict class as the 2026-12-27
   execution-mode and quality-tier probes). Status reporting happens ad-hoc
   in logs (e.g. the 2026-05-15 backlog-status-report log) without a template.

4. **Decision 4 (drift as periodic monitoring task) has no scheduler.**
   User crontab empty; no drift tooling in tools/ or scripts/. The bug-fix
   modeling stands as doctrine; the "periodic scheduling is a tooling
   concern" deferral is still a deferral — closest living analogue is this
   lane's own staleness/drift probes against live ground truth.

5. **Decision 2 (optional Deploy stage) is documented but unexecutable.**
   The chain page carries the deploy-stage artifact rows (#18-#20) as
   decided, but (a) methodology.yaml has no deploy stage (by design), and
   (b) the domain it was built for — devops-control-plane / Terraform
   production applies — has no live instance on ai-workstation (absent per
   the 2026-12-26 absence probe; ~/AICP ~/OpenFleet ~/OpenArms also absent;
   operator directive 2026-12-21 verbatim sacrosanct on the chain page's
   banner). The optional stage has no consumer today.

## Verdict

Decisions stand; the drift is in FULFILLMENT, not reasoning. Decision 1's
carrier is live in epic.md; decisions 2-4 are doctrine awaiting consumers
(no IaC production project on this host, no template created, no cron
scheduled). Creating the status-report template or a drift cron would be
new-lane work (backlog), not a refresh-lane action — surfaced here for
operator/backlog review.