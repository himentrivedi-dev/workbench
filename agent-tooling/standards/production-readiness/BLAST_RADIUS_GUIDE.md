# Blast Radius Guide

## Trace from each changed element

For every material changed file, symbol, contract or configuration item, ask:

1. Who calls or imports it?
2. Which services, jobs, queues, event consumers or external clients depend on it?
3. Which schemas, persisted records, caches or indexes does it read or write?
4. Which user journeys, business rules and tenant boundaries rely on it?
5. Which configuration, feature flags, secrets, IAM policies or deployment units affect it?
6. What happens during mixed-version rollout, partial failure and rollback?

## Impact dimensions

| Dimension | Inspect |
|---|---|
| Code | Direct callers, shared utilities, inheritance, dynamic dispatch, plugin/tool registries |
| Contracts | API schemas, event payloads, serialization, error semantics, versioning |
| Data | Reads/writes, migrations, backfills, retention, consistency, cache invalidation |
| Runtime | Queues, schedulers, concurrency, retries, timeouts, resource limits |
| Security | Authentication, authorization, tenant isolation, secrets, sensitive data |
| Product | Journeys, business rules, pricing/booking/payment or other critical outcomes |
| Operations | Deploy order, feature flags, monitoring, alerting, rollback and ownership |

## Evidence discipline

Record each affected surface as:
- Confirmed: direct evidence exists.
- Plausible: dependency path is credible but not fully confirmed.
- Unknown: repository visibility or runtime evidence is insufficient.

A repository search returning no match is not proof that no external consumer exists. State search scope and limitations. Use an explicit unknowns list.

## Output matrix

Use `agent-tooling/templates/production-readiness/BLAST_RADIUS_MATRIX.md`. Include changed component, dependency/consumer, impact mechanism, evidence, confidence, compatibility concern and mitigation.
