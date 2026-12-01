# Test Adequacy Guide

## Derive tests from risk

Do not equate added tests or line coverage with adequate verification. Independently derive scenarios from requirements, changed paths, data contracts and failure modes.

| Area | Candidate checks |
|---|---|
| Core behaviour | Happy path, expected outputs, state transitions, acceptance criteria |
| Boundaries | Empty, null, maximum/minimum, malformed and unusual-but-valid input |
| Errors | Dependency unavailable, timeout, malformed response, partial result, exception propagation |
| Security | Unauthorized access, privilege boundaries, tenant isolation, sensitive-data exposure |
| Data | Schema compatibility, constraints, duplicate handling, idempotency, migration and rollback |
| Concurrency | Race conditions, duplicate events, ordering, locking, retry safety |
| Compatibility | Existing clients, old/new versions, serialization, feature-flag states |
| Resilience | Retry/backoff, circuit breaking, recovery, degraded mode and cancellation |
| Regression | Previously failing path and adjacent behaviours likely to be affected |

## Evidence states

- **Present:** test exists in source.
- **Executed:** execution evidence exists for the reviewed revision.
- **Passed:** execution result is successful for that revision.
- **Failed:** execution result is unsuccessful.
- **Not run / unavailable:** no valid execution evidence.
- **Gap:** a material risk has no adequate test or compensating control.

Never promote Present to Passed. Record command/CI job, revision, environment and result when available.

## Test gap register

Use `agent-tooling/templates/production-readiness/TEST_GAP_REGISTER.md`. Prioritise gaps by impact and likelihood; explain whether each is a merge blocker, release condition or follow-up.
