---
name: production-readiness-review
description: Perform an autonomous, evidence-led production-readiness assessment of a pull request or release candidate, including functional behaviour, engineering quality, blast radius, test adequacy, and operational readiness. Use before merge or release of material changes.
---

# Production Readiness Review

## Purpose

Determine whether a specific change is sufficiently understood and verified to be presented for a human production decision. This is an assessment workflow, not an approval, merge, deployment, or release authority.

Use this skill for material PRs and release candidates. For a narrow defect, use Bug Investigation as the primary workflow and invoke this review only when impact warrants it.

## Operating contract

- Inspect the exact base-to-head diff, not only the PR description.
- Work autonomously through repository evidence that is accessible: source, callers, dependency/configuration references, schemas, migrations, tests, CI and operational documentation.
- Reuse Technical Review for the independent specification/behaviour and engineering-quality review; reuse Engineering Quality for service-level quality and release controls; reuse Bug Investigation when a defect/root-cause path is central.
- Do not duplicate those skills' checklists. This skill orchestrates them and adds change classification, blast-radius tracing, independent test derivation and release decision synthesis.
- Read-only by default. Do not edit code, push commits, approve/merge PRs, deploy, or change production systems.
- Human reviewers retain final authority. A positive assessment means “ready for human approval”, not “approved for production”.

## Workflow

1. **Establish review scope**
   - Record repository, PR, base/head refs and SHAs, stated objective, requirements, acceptance criteria, risk class and out-of-scope items.
   - Confirm the diff is available and complete. Identify missing context early.
   - If the base/head cannot be established, stop short of a readiness verdict.

2. **Classify the change**
   - Select one or more: hotfix, defect fix, behaviour change, API/contract change, data/schema migration, dependency/platform change, refactor, configuration/operational change, security/privacy change.
   - Explain why the classification matters to review depth.

3. **Assess two independent axes**
   - **Functional/specification:** intended user and system behaviour, acceptance criteria, business rules, API contracts, state transitions, negative paths, compatibility and regression.
   - **Technical/engineering:** correctness, architecture, security/privacy, data integrity, performance/capacity, reliability/recovery, observability, maintainability, cost and deployability.
   - Report each axis separately. A pass on one cannot compensate for a failure on the other.

4. **Trace blast radius**
   - Follow changed symbols and contracts to callers, consumers, shared libraries, data stores, queues/events, jobs, configuration, feature flags, external services and user journeys.
   - Inspect direct and plausible indirect consumers. Consider tenant/customer boundaries and backward/forward compatibility where applicable.
   - Record confirmed affected surfaces separately from inferred or unknown surfaces. Do not claim “no impact” merely because search found no caller.

5. **Derive test adequacy independently**
   - Derive expected tests from requirements, changed behaviour, risk and failure modes; do not rely only on tests added by the author.
   - Consider happy path, boundaries, invalid input, permissions/tenant isolation, concurrency/idempotency, timeout/retry, partial failure, data migration/rollback and regression where relevant.
   - Map each risk to existing test evidence, missing coverage, or an explicit manual/operational control.
   - Distinguish tests present, tests executed, tests passed, and tests not run.

6. **Assess release and operational readiness**
   - Check rollout strategy, compatibility sequencing, migration safety, rollback/forward-fix plan, feature-flag controls, monitoring, alerting, ownership, runbooks, capacity and dependency readiness in proportion to risk.
   - For high-risk or irreversible changes, require explicit operational evidence or mark readiness as blocked/insufficient.

7. **Validate findings and evidence**
   - Every finding must include evidence location (file/line, test, config, CI result, metric, or linked requirement), impact, severity and recommended action.
   - Separate confirmed defects from risks, questions, assumptions and missing evidence.
   - Do not invent repository facts, test results, metrics, dependency relationships or requirements.
   - Treat tool/search absence as limited evidence, not proof of absence.

8. **Synthesize the decision**
   - Choose exactly one: **Ready for human approval**, **Conditionally ready**, **Not ready**, or **Insufficient evidence**.
   - List blocking findings, conditions, residual risks, unverified checks and required human decisions.
   - State the exact evidence boundary and review timestamp/commit.

## Risk calibration

Prioritise by severity of impact, likelihood, exposure/blast radius, detectability and reversibility. Escalate review depth for auth/security, sensitive data, tenant isolation, money/booking transactions, shared contracts, migrations, concurrency, high-volume paths, irreversible operations and broad fan-out. Do not assign severity from theoretical possibility alone.

## Required report

Use `agent-tooling/templates/production-readiness/REVIEW_REPORT.md`. Include:
- Scope and exact refs/SHAs
- Change classification
- Functional and technical axis outcomes
- Blast-radius summary and unknowns
- Prioritised findings with evidence
- Test adequacy and execution status
- Operational/release controls
- Residual risks and human decisions
- One readiness recommendation

## Guardrails

- Never merge, approve, deploy, or declare a change production-approved.
- Never infer passing CI from a green-looking PR description; inspect actual checks when accessible.
- Never label an unrun test as passed or a missing metric as healthy.
- Never hide uncertainty behind a numeric score.
- Do not block on stylistic preferences or low-impact theoretical concerns.
- If evidence access is incomplete, use **Insufficient evidence** or qualify the conclusion; do not simulate repository inspection.
- Preserve the repository's existing PR review preference: two independent axes. Bug investigation depth remains adaptive; architecture analysis remains targeted.

## Evaluation

Use `agent-tooling/evals/cases/PRODUCTION_READINESS_SCENARIOS.md` with the shared scorecard. Run baseline and skill-assisted comparisons under equivalent context. Scenario definitions are test inputs, not proof of successful evaluation. Do not call this skill validated until runs, scores, regressions and limitations are recorded.
