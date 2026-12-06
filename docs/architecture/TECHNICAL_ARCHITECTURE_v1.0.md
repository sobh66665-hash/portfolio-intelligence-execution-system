# PIES — Technical Architecture v1.0

**Portfolio Intelligence & Execution System**  
**Date:** 3 December 2026  
**Status:** Architecture baseline; SQLite orchestration control-plane MVP is implemented on a review branch, but no live agent execution is enabled  
**Operating model:** Central Hub + Hybrid Execution  
**Portfolio spending ceiling:** USD 200/month, inclusive of existing project costs

## 1. Executive summary
PIES is the portfolio control plane coordinating existing projects and agents. It does not replace or merge project repositories. It provides portfolio visibility, bounded autonomy, policy enforcement, approvals, task orchestration, isolated memory, cost tracking, and auditability. Ruflo is an orchestration candidate, not a mandatory dependency; it must pass a sandbox proof of concept before adoption.

The operating principle is **pre-approved autonomy with controlled escalation**: agents complete safe internal work within owner-approved work orders without repeated approval for each sub-step. Consequential actions remain gated.

## 2. Goals
- Unified view of projects, agents, tasks, risks, decisions, costs, and outcomes.
- Reuse existing agents and avoid role duplication.
- Keep project data and memory isolated by default.
- Automate recurring, allow-listed internal tasks.
- Allow bounded internal edits and tests under standing work orders.
- Require explicit approval for consequential actions.
- Record recommendations, approvals, executions, evidence, and outcomes.
- Keep total portfolio spending within USD 200/month.

## 3. Scope
MVP includes a Portfolio CEO / Chief of Staff control room, project and agent registry, task and decision tracking, policy and approval gate, isolated memory gateway, GitHub connector with read-only default plus branch-scoped writes under approved work orders, replaceable scheduler/orchestration adapter, cost ledger, audit trail, and controlled pilots with Loqta and CFO Insight.

Out of scope without separate approval: production changes/deployments, external messaging, publishing, payments, purchases, new subscriptions, expanded permissions, secret access, and agent self-elevation.

## 4. Logical architecture
```text
Human Owner
    |
Portfolio Control Room
    +-- Portfolio CEO / Chief of Staff
    +-- Policy & Approval Gate ---- Owner-controlled Dispatch Hold
    +-- Registry: Projects / Repositories / Agents / Tasks / Work Orders
    +-- Scheduler: recurring tasks / bounded retries / monitoring
    +-- Orchestration Adapter: Ruflo candidate / existing workflows
    +-- Memory Gateway: Portfolio / Project-isolated / Agent
    +-- Cost & Usage Ledger
    +-- Audit / Quality / Risk
             |
       Project-scoped Connectors
       (read-only by default; scoped branch writes under Profile B)
```

PIES is a control plane, not a replacement for project systems of record. It stores only the minimum information needed for coordination and reporting.

## 5. Permission profiles
| Profile | Permitted work | Approval model |
|---|---|---|
| A — Advisory | Read, research, analyze, recommend, draft | No write tools |
| B — Internal executor | Scoped file edits, task branches, non-destructive tests, internal updates, scheduled work | One bounded owner-approved work order; no repeated approval for safe sub-steps |
| C — Guarded operations | Production, external communication, publication, spend, secrets, permissions, integrations, destructive actions | Separate explicit owner approval per consequential action |
| D — Owner-reserved | Budget ceiling, governance root, owner privileges, stop/disable/delete agents | Owner only |

Every Profile B work order defines project, agent, task family, allowed paths/resources, permitted operations, environment, validation, rollback, incremental cost ceiling (default USD 0), expiry, and audit destination.

## 6. Core control components
| Component | Responsibility | Required control |
|---|---|---|
| Portfolio Registry | Projects, agents, owners, repositories | Stable IDs and explicit project scope |
| Work-order service | Defines standing bounded authorizations | Owner approval, expiry, resource allow-list |
| Task Orchestrator | Routes and tracks work | Policy check before every task and sub-action |
| Scheduler | Recurring jobs, monitoring, retries | Owner-approved schedule, quotas, bounded retries |
| Policy Engine | Classifies action and risk | Deny by default when unclear; continue unrelated safe work |
| Approval Service | Captures human approval | Approval bound to exact guarded action |
| Memory Gateway | Retrieves permitted context | Project isolation and negative tests |
| Cost Ledger | Attributes usage and cost | Alerts, quotas, hard block on unapproved spend |
| Audit Ledger | Records actions and results | Append-only evidence |
| Connector Layer | GitHub and project tools | Least privilege; read-only default; scoped branch writes for Profile B |

## 7. Execution policy
**Automatic inside an active Profile B work order:** read approved repositories; edit only allowed paths on task branches/sandboxes; run non-destructive tests; prepare draft PRs; update internal task/evidence records; run scheduled internal jobs and safe retries; monitor costs.

**Separate approval required:** merge to protected branches where not already explicitly included; production application/database changes; production deployments; external messages; publication/campaigns; new integrations or expanded scopes; any spend; secret/key access or changes; permission changes; money movement; destructive deletion; and work outside the work order.

**Owner-only:** change portfolio budget ceiling or governance root, grant owner-level privileges, and stop/disable/delete/materially suspend agents.

If a subtask is blocked by a guardrail, pause only that subtask and continue unrelated authorized work. Do not treat silence as approval.

## 8. Memory and data isolation
Three layers: portfolio memory (shared goals, budget, principles, approved cross-project decisions, aggregated KPIs); project memory (project-specific requirements, decisions, data, logs); and agent memory (scoped work context).

Every record carries tenant scope, project ID, and classification. No cross-project access by default. Portfolio summaries exclude secrets, customer details, and restricted content. Cross-project access requires a documented reason and explicit authorization. Secrets must never enter memory, prompts, or logs. Negative isolation tests are mandatory before persistent memory is enabled.

## 9. Initial data model
| Entity | Key fields |
|---|---|
| projects | id, name, status, owner, budget_cap, risk_level |
| repositories | id, project_id, provider, external_id, default_branch, access_mode |
| agents | id, name, role, project_scope, status, model_policy, permission_profile |
| agent_assignments | agent_id, project_id, permissions |
| work_orders | id, owner, agent_id, project_id, task_family, resource_allowlist, environment, cost_cap, expires_at, status |
| tasks | id, project_id, owner_agent, work_order_id, status, priority, risk |
| task_runs | task_id, started_at, ended_at, result, evidence_refs |
| approvals | task_id, action_hash, approver, status, expires_at |
| decisions | project_id, decision, rationale, status, impact |
| memory_records | project_id, scope, classification, source_ref, content_ref |
| cost_events | project_id, agent_id, provider, usage, amount, currency |
| audit_events | actor, action, resource, timestamp, outcome, approval_ref, work_order_ref, evidence_ref |

This is a conceptual model, not a finalized database schema. Schema creation requires separate review and approval.

## 10. Orchestration evaluation
Keep orchestration behind an adapter. Before adopting Ruflo, test installation compatibility, agent lifecycle, routing, recovery, MCP authentication, permission boundaries, memory isolation, auditability, observability, cost attribution, safe hold/resume behavior, and actual resource use. Use a sandbox only; do not install in a live project repository or use production credentials during the proof of concept.

## 11. Repository integration
Start with read-only access. Register repositories explicitly. Profile B may write only to task-specific branches and allow-listed paths under an active work order. Protected-branch merges and production changes remain separately gated. Never read .env contents or secret values. Reuse existing agents from i-skills-agents-hub- rather than recreating equivalent roles.

## 12. Budget policy
The total portfolio ceiling is USD 200/month, including existing subscriptions and operating costs. Profile B has a default incremental spend cap of USD 0. PIES has no independent spending entitlement. Any new subscription, paid API, hosting, or usage increase requires an impact assessment, revised portfolio total, and explicit approval.

## 13. Delivery phases
1. Foundation: governance, permission profiles, work-order schema, registry reconciliation.
2. Read-only integration: GitHub metadata and repository inventory.
3. Internal execution prototype: scoped branches, path allow-lists, tests, work-order enforcement, audit events.
4. Scheduler and orchestration proof of concept: compare Ruflo with existing workflows in a sandbox; include recurring jobs and bounded retries.
5. Isolated pilot: one low-risk workflow with Profile B, zero incremental spend, and measurable acceptance criteria.
6. Controlled expansion: add projects and agents only after security, cost, quality, and non-duplication gates pass.

## 14. Risk controls
| Risk | Control |
|---|---|
| Cross-project leakage | Project-scoped access and negative isolation tests |
| Agent overreach | Work-order envelope and deny-by-default policy engine |
| Secret exposure | No secret reads; redaction; no secrets in prompts/logs |
| Uncontrolled cost | Global ledger, alerts, quotas, hard block |
| Orchestration lock-in | Adapter interface and replaceability tests |
| False completion claims | Evidence references and explicit status |
| Project disruption | Task branches/sandboxes; validation and rollback |
| Unauthorized production change | Profile C approval gate |
| Agent silently stopped | Owner-only lifecycle control and audit |

## 15. Current implementation boundary
A first SQLite-backed control-plane MVP now exists on `feat/pies-orchestration-runtime-mvp`; see [ORCHESTRATION-RUNTIME-MVP.md](../ORCHESTRATION-RUNTIME-MVP.md). It implements bounded Profile B work orders, task queueing, idempotency, agent-bound leases, bounded retries, dead-letter handling, recurring schedule ticks and append-only audit events.

This is not a live agent runtime. There is no authenticated owner approval service, LLM/agent executor, persistent worker or scheduler daemon, webhook/API server, persistent GitHub App, or connected project executor. The scheduler tick enqueues due tasks only when invoked. Ruflo is not installed or activated. No production service, project database, external communication, paid service, or new credential was created. A real Profile B pilot remains gated on authenticated approvals, isolated worker identity, per-tool enforcement and security tests.
