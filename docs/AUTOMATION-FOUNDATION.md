# PIES Automation Foundation — v0.1

**Status:** Governance automation merged to `main`; runtime MVP developed separately on `feat/pies-orchestration-runtime-mvp`.  
**Runtime status:** A local SQLite queue/scheduler control-plane MVP now exists. It does not connect to agents or execute tools.  
**Incremental spend:** USD 0 by design.

## 1. Processes created

### A. Change-triggered validation
- Trigger: pushes to relevant branches and pull requests targeting `main`.
- Actions: validate the repository registry, read-only access invariants, governance policy markers, architecture guardrails, and secret-ignore rules.
- Result: a GitHub Actions run with pass/fail output and a job summary.
- Permissions: `contents: read` only.

### B. Daily governance health check
- Trigger: daily at 07:00 UTC (10:00 Asia/Riyadh), plus manual dispatch.
- Actions: repeat the same non-mutating checks and publish the result only to the workflow run summary.
- No email, chat message, issue creation, external notification, agent dispatch, or repository write occurs.

## 2. Guardrails

- Existing repositories remain read-only in the PIES registry.
- No credentials, secrets, tokens, or environment values are read.
- No production deployment, publishing, external communication, or paid service is invoked.
- The workflow does not install or activate Ruflo.
- A failed check reports a visible failure; it does not change repository data or stop agents.
- The schedule is a health-check cadence, not a claim that a daily AI council brief is being generated.

## 3. Verification

The workflow itself runs:
1. `scripts/validate_registry.py`
2. `scripts/validate_automation.py`

The second validator checks duplicate repository entries, read-only access flags, explicit runtime state, required policy/architecture guardrails, `.env` ignore patterns, and the workflow's limited scope.

## 4. Runtime MVP update

See [ORCHESTRATION-RUNTIME-MVP.md](ORCHESTRATION-RUNTIME-MVP.md). The MVP adds bounded work orders, queueing, idempotency, leases, retries, dead-letter handling, recurring schedule ticks and append-only audit events. It is awaiting review and is not live-connected.

## 5. Next runtime milestones

These are not included in this change:
1. Work-order data model and persistence (requires schema/database design review).
2. Policy enforcement middleware for every task and sub-action.
3. Isolated Profile B executor with repository/path allow-lists.
4. Queue, idempotency ledger, leases, bounded retries and dead-letter recovery.
5. Scheduler/orchestration adapter and one zero-cost sandbox pilot.
6. Runtime negative tests for approval denial, cross-project isolation, expiry, cost, and owner-only agent lifecycle controls.

No new database, integration, OAuth scope, secret, permission, or paid service is authorized by this repository automation change.
