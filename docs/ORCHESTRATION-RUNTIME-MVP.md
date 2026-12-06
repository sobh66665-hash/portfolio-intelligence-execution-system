# PIES Orchestration Runtime MVP — v0.1

**Implementation:** pies_runtime package on feat/pies-orchestration-runtime-mvp  
**Storage:** SQLite; no external database or service  
**Runtime dependencies:** Python 3.11+ standard library; tests use pytest  
**Incremental service spend:** USD 0  
**Status:** Local control-plane MVP implemented and unit-tested; awaiting PR review.

## Implemented
- Profile B work-order registration: project/repository/agent/task-family scope, path and operation allow-lists, branch/sandbox-only environment, expiry, approver/reference fields, USD 0 cap.
- Policy checks before enqueue; denies production, Profile A/C/D, out-of-scope paths/operations/task families, nonzero spend and secret-like payload field names.
- Durable SQLite task queue, idempotency keys and agent-bound claims.
- Expiring leases, lease recovery, bounded retries (1–5), dead-letter state, completion/failure transitions.
- Recurring schedule records and scheduler tick that enqueues due tasks only; interval bounded to 1 hour–30 days and cannot outlive its work order.
- Append-only audit table protected by SQLite update/delete triggers.
- CLI for work orders, schedules, queue operations, health and audit inspection.

## Explicit limitations — not production-ready
- No authenticated owner identity or cryptographic approval service. approved_by and approval_ref are operator-supplied attestations, not proof of identity. Do not expose this CLI to untrusted users.
- No LLM/agent executor, GitHub write connector, webhook/API server, persistent worker, scheduler daemon, notification, deployment, OAuth scope, or secret integration.
- claim returns a task envelope; it does not execute it. A separately reviewed adapter must authenticate workers and enforce policy on every tool call.
- Scheduler ticks are invoked with pies-runtime tick-scheduler by a trusted operator/host scheduler. No recurring host job is enabled in this PR.
- SQLite triggers protect against application-level edits; they are not tamper-proof against an administrator who can replace the database file.
- No work order is pre-approved by this change. The example JSON is a template only.

## Local verification
    python -m pip install -e .
    python -m pip install pytest
    python -m pytest -q
    pies-runtime health

## Safe next gates
1. Review threat model and approve a trusted execution host.
2. Add authenticated owner approval (not a plain JSON assertion).
3. Add an isolated worker adapter with per-tool policy checks and project-scoped credentials.
4. Add persistent scheduler service and monitoring only after host and permissions review.
5. Run negative tests for lease expiry, concurrent claims, expired orders, cross-project access and worker identity spoofing.
6. Only then pilot one non-production task under a real owner-approved standing work order.
