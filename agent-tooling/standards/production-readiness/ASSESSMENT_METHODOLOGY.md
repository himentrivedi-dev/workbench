# Production Readiness Assessment Methodology

## Assessment model

A readiness review is a structured evidence assessment across two independent axes and three cross-cutting views.

| View | Core question | Evidence examples |
|---|---|---|
| Functional/specification | Does the change do the right thing? | Requirements, acceptance criteria, contracts, user journeys, tests |
| Technical/engineering | Is it implemented safely and sustainably? | Source, architecture, security controls, performance, reliability, telemetry |
| Blast radius | What else can this change affect? | Callers, consumers, schemas, events, shared libraries, configuration |
| Test adequacy | Have meaningful failure modes been checked? | Automated tests, CI, integration tests, manual evidence |
| Release readiness | Can it be rolled out, observed and recovered safely? | Rollout plan, migration, rollback, alerts, runbooks, ownership |

## Evidence labels

- **Verified:** directly inspected or executed and recorded.
- **Observed:** present in repository/tool output but not independently validated.
- **Inferred:** reasoned from available evidence; state the reasoning.
- **Assumed:** temporary premise supplied by a person or necessary to proceed.
- **Unknown:** unavailable or not established.

A finding should cite the narrowest useful evidence location. Record exact refs/SHAs and distinguish current source from stale documentation.

## Review sequence

1. Establish scope and evidence boundary.
2. Classify the change and choose review depth.
3. Assess functional/specification compliance.
4. Assess engineering quality.
5. Trace blast radius and compatibility.
6. Derive tests independently and compare with actual coverage/execution.
7. Assess rollout, monitoring and recovery.
8. Validate findings and synthesize a human-facing recommendation.

## Recommendation definitions

- **Ready for human approval:** no known material blocker within the inspected scope; required checks have evidence; remaining risk is explicit and acceptable for a human decision.
- **Conditionally ready:** no unresolved critical blocker, but named conditions must be met before merge/release.
- **Not ready:** one or more material defects, safety gaps or unmet requirements block progression.
- **Insufficient evidence:** scope, source, requirements, checks or operational evidence is too incomplete to support a reliable conclusion.

These are review recommendations, not automated approvals.

## Severity

Use the repository's review severity standard. In addition, describe likelihood, exposure, detectability and reversibility. Do not inflate severity solely because a failure is imaginable; ground it in the change and system context.
