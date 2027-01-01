# Bounded Autonomy — Implementation Plan

**Status:** Policy and a local SQLite control-plane MVP are implemented on `main`; hosted orchestration and authenticated agent execution are not implemented. Last reconciled: 1 January 2027.
**Objective:** Deliver evidence-based recurring internal agent work within bounded permissions, while retaining explicit control over consequential actions.
**Budget:** USD 0 incremental spend for the initial pilot; total portfolio ceiling remains USD 200/month.

## 1. What changes
- Use one central PIES control plane for work orders, task queue, leases, retries, evidence and audit events.
- Reuse existing project agents and workflows; do not duplicate roles or treat CI checks as agent execution.
- Permit only task-scoped operations and paths.
- Block actions outside the approved envelope and continue unrelated safe work.
- External communication, publication, production deployment, paid commitments, secrets, permission changes, money movement, destructive deletion and agent lifecycle changes remain gated or owner-reserved.

Hub advisory skills remain read-only. Execution-capable workers must have distinct roles and enforceable tool allow-lists.

## 2. Delivery status and sequence

### Phase 0 — Policy and inventory
- [x] Define permission profiles A–D and bounded work-order envelope.
- [x] Preserve read-only Hub advisor skills.
- [x] Define owner-only agent stop/disable/delete authority.
- [ ] Reconcile every agent/repository registry entry against live GitHub state.
- [ ] Identify existing executors without duplicating roles.

### Phase 1 — Local control-plane data model
- [x] SQLite-backed work orders, task queue, leases, idempotency, bounded retries and dead-letter handling exist in `pies_runtime/` on `main`.
- [x] Task-level authorized paths/operation are persisted and returned in claim envelopes.
- [x] Local application-level audit events exist.
- [ ] Complete end-to-end schedule -> enqueue -> claim -> execute -> evidence -> completion tests.
- [ ] Reconcile registry agent identities and task families with actual repository capabilities.

### Phase 2 — Policy enforcement
- [x] Local worker rejects non-read operations and unauthorized paths.
- [x] Local runtime validates path constraints and lease ownership.
- [ ] Add/verify negative tests for cross-project access, expired work orders, unauthorized tools, unapproved spend, secret access and agent lifecycle actions.
- [ ] Authenticate owner approvals and worker identities; caller-supplied IDs and approval references are not authentication.
- [ ] Enforce policy before every tool invocation.
- [ ] Obtain independent security review before any live executor.

### Phase 3 — Scheduler and orchestration
- [x] Local schedule-tick and queue primitives exist.
- [ ] Add a safe, non-overlapping scheduled pilot with duplicate protection, bounded retries, monitoring and evidence artifact.
- [ ] Add authenticated worker adapter and reliable dispatch only after identity and per-tool enforcement gates pass.
- [ ] No hosted service, webhook, persistent GitHub App, paid API or new credentials are currently connected.
- Ruflo remains an evaluation candidate; do not install it into live projects during the zero-cost pilot.

### Phase 4 — One low-risk pilot
- [ ] Select one existing non-production repository audit with explicit paths, read-only operation, clear owner/reviewer, zero incremental spend and rollback.
- [ ] Demonstrate a complete scheduled run, evidence capture, failure handling and correct escalation.
- [ ] Label deterministic file auditing accurately; do not call it an autonomous AI agent.

### Phase 5 — Controlled expansion
- [ ] Expand to Loqta Main, San3a and CFO Insights Website journey checks only after the pilot passes security, quality, cost and non-duplication gates.
- [ ] Keep Khidma and Loqta Modah out of the active scope.
- [ ] Review actual monthly costs against the USD 200 ceiling.

## 3. Acceptance criteria
- Safe internal work runs without repeated approval prompts inside a valid work order.
- Out-of-scope actions are blocked and logged.
- External communication, production deployment, paid commitments, secret/permission changes and destructive actions cannot proceed without required approval.
- No agent can stop, disable, delete or materially suspend another agent.
- Project memory and connector access remain isolated.
- Every run has an auditable result and evidence; failed work is never reported as complete.
- Recurring jobs and retries obey quotas and the zero-incremental-spend pilot cap.
- Every handoff records owner, reviewer, status, outputs, evidence, timestamps, duration, risks, blockers and next owner.

## 4. Current limitations (verified 1 January 2027)
- `main` contains a local SQLite control-plane MVP and a deterministic read-only worker; the worker has no LLM, network, GitHub-write, shell or arbitrary-tool capability.
- The CLI performs one local worker iteration; it is not a persistent daemon.
- No hosted runtime, persistent worker, authenticated owner approval, authenticated worker identity, webhook, live agent executor or per-tool enforcement is connected.
- The scheduled PIES governance workflow validates registry/policy; it does not dispatch or execute project agents.
- Runtime branches are materially diverged from `main`; reconcile and test before proposing any merge.
- The local MVP is not production-ready. Independent security review and identity enforcement are mandatory before live execution.

## 5. Next execution record
Track implementation and evidence in [PIES issue #11](https://github.com/sobh66665-hash/portfolio-intelligence-execution-system/issues/11). Do not mark a phase complete based on documentation, workflow green status or an unexecuted test plan.
