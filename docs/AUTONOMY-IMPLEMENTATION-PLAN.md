# Bounded Autonomy — Implementation Plan

**Status:** Design approved by the owner on 3 December 2026; implementation not started.  
**Objective:** Deliver useful recurring agent execution without repeated approvals for safe sub-steps, while retaining explicit owner control over consequential actions.  
**Budget:** USD 0 incremental spend for the initial proof of concept; total portfolio ceiling remains USD 200/month.

## 1. What changes
Move from approval-per-action to a bounded work-order model:
- Owner approves the project, agent, task family, resources, environment, allowed operations, cost cap, tests, rollback, and expiry once.
- The assigned executor may complete safe internal steps and recurring work inside that envelope.
- The system blocks only the action that crosses a guardrail and continues unrelated authorized work.
- External communication, publication, production deployment, paid commitments, secrets, permission changes, money movement, destructive deletion, and agent lifecycle changes remain gated or owner-reserved.

Hub advisory skills remain read-only. PIES will coordinate separate execution-capable agents with distinct roles and tool allow-lists.

## 2. Delivery sequence

### Phase 0 — Policy and inventory (documentation)
- [x] Define permission profiles A–D.
- [x] Define the bounded work-order envelope.
- [x] Preserve read-only Hub advisor skills.
- [x] Define owner-only agent stop/disable/delete authority.
- [ ] Reconcile all agent and repository records with actual GitHub state.
- [ ] Identify which existing agents can safely serve as executors without duplicating roles.

### Phase 1 — Work-order data model
Create and validate schemas for:
- agents and permission profiles;
- project assignments and resource/path allow-lists;
- work orders, expiry, cost caps, and approval references;
- task runs, evidence, test results, failures, and audit events.

No production database creation or external integration is included in this phase without separate approval.

### Phase 2 — Policy enforcement prototype
In an isolated sandbox:
- Validate every task and sub-action against its active work order.
- Enforce project isolation and path/resource allow-lists.
- Permit task-specific branch writes and non-destructive tests.
- Deny protected-branch merges and Profile C/D actions.
- Test that a blocked subtask does not cancel unrelated safe tasks.
- Add negative tests for cross-project access, expired work orders, unapproved spend, secret access, and agent lifecycle actions.

### Phase 3 — Scheduler and orchestration proof of concept
- Implement recurring internal tasks, bounded retries, monitoring, and owner-controlled dispatch hold.
- Compare Ruflo with existing workflows behind a replaceable adapter.
- Test safe recovery, audit evidence, resource usage, and cost attribution.
- Do not install Ruflo in a live project or use production credentials during the proof of concept.

### Phase 4 — One low-risk pilot
Select one existing workflow with:
- clear owner and non-duplicated agent role;
- no external messages or publication;
- no production writes;
- no secrets or expanded permissions;
- zero incremental spend;
- measurable success criteria and rollback.

The pilot must demonstrate a full scheduled run, evidence capture, failure handling, and correct escalation before expanding.

### Phase 5 — Controlled expansion
Add projects and executor agents only after the pilot passes security, quality, cost, and non-duplication gates. Review actual monthly costs against the USD 200 ceiling.

## 3. Acceptance criteria
- Safe internal work runs without repeated approval prompts inside a valid work order.
- Out-of-scope actions are blocked and logged.
- External communication, production deployment, paid commitments, secret/permission changes, and destructive actions cannot proceed without the required approval.
- No agent can stop, disable, delete, or materially suspend another agent.
- Project memory and connector access remain isolated.
- Every run has an auditable result and evidence; failed work is not reported as complete.
- Recurring jobs and retries obey quotas and the zero-incremental-spend pilot cap.

## 4. Current limitations
The current PIES repository is still a documentation and registry baseline. It has no executable runtime, scheduler, database, webhook, persistent GitHub App, or active Ruflo installation. This plan does not claim those capabilities exist. Runtime implementation, credentials, production integration, paid services, and deployment require their own scoped decisions and approvals.
