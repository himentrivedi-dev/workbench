# Release Readiness Guide

Assess controls in proportion to change risk. Mark unavailable evidence as unknown rather than assuming the control exists.

## Controls

- **Rollout:** staged/canary strategy, blast-radius limits, feature flags, deployment order and ownership.
- **Compatibility:** mixed-version operation, API/event versioning, client upgrade requirements.
- **Data change:** migration sequencing, backup/restore, backfill validation, dual-read/write where needed, rollback limitations.
- **Recovery:** rollback or forward-fix path, triggers, time bounds, data-loss implications and decision owner.
- **Observability:** relevant logs, metrics, traces, dashboards, alerts and actionable thresholds.
- **Operations:** runbook, on-call ownership, dependency readiness, capacity and support communication.
- **Security/privacy:** access control, secret handling, audit trail, retention and incident response.
- **Validation:** smoke tests, post-deploy checks, success criteria and stop/rollback conditions.

## Irreversible or high-impact changes

For destructive migrations, financial/booking flows, identity/authorization changes, tenant boundaries or broad shared contracts, require explicit human review of sequencing, recovery and monitoring. A code-level review cannot establish operational safety without the necessary deployment and runtime evidence.

## Decision

Document controls as verified, observed, inferred, assumed or unknown. A missing critical control may result in Not ready or Insufficient evidence. A readiness report never authorizes deployment.
