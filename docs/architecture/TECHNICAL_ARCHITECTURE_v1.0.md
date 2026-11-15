# PIES — Technical Architecture v1.0

**Portfolio Intelligence & Execution System**  
**Date:** 15 November 2026  
**Status:** Architecture baseline; implementation not yet enabled  
**Operating model:** Central Hub + Hybrid Execution  
**Portfolio spending ceiling:** USD 200/month, inclusive of existing project costs

## 1. Executive summary
PIES is an independent control plane for coordinating the project portfolio and existing agents. It does not replace or merge project repositories. It provides portfolio visibility, policy enforcement, approvals, task orchestration, isolated memory, cost tracking, and auditability. Ruflo is an orchestration candidate, not a mandatory dependency; it must pass a sandbox proof of concept before adoption.

## 2. Goals
- Unified view of projects, agents, tasks, risks, decisions, costs, and outcomes.
- Reuse existing agents and avoid role duplication.
- Keep project data and memory isolated by default.
- Automate only explicitly allow-listed, low-risk tasks.
- Require explicit approval for consequential actions.
- Record recommendations, approvals, executions, evidence, and outcomes.
- Keep total portfolio spending within USD 200/month.

## 3. Scope
MVP includes a Portfolio CEO / Chief of Staff control room, project and agent registry, task and decision tracking, policy and approval gate, isolated memory gateway, read-only GitHub connectors, replaceable orchestration adapter, cost ledger, audit trail, and controlled pilots with Loqta and CFO Insight.

Out of scope: repository mergers, automatic production edits, external messaging, publishing, payments, purchases, new subscriptions, broad personal-account access, and agent self-elevation.

## 4. Logical architecture
```text
Human Owner
    |
Portfolio Control Room
    +-- Portfolio CEO / Chief of Staff
    +-- Policy & Approval Gate ---- Emergency Stop
    +-- Registry: Projects / Repositories / Agents / Tasks / Decisions
    +-- Orchestration Adapter: Ruflo candidate / existing workflows
    +-- Memory Gateway: Portfolio / Project-isolated / Agent
    +-- Cost & Usage Ledger
    +-- Audit / Quality / Risk
             |
       Approved Project Connectors
```

PIES is a control plane, not a replacement for project systems of record. It stores only the minimum information needed for coordination and reporting.

## 5. Core controls
| Component | Responsibility | Required control |
|---|---|---|
| Portfolio Registry | Projects, agents, owners, repositories | Stable identifiers and explicit scope |
| Task Orchestrator | Route and track work | Policy check before every run |
| Policy Engine | Classify action and risk | Deny by default when unclear |
| Approval Service | Capture human approval | Approval bound to exact action payload |
| Memory Gateway | Retrieve permitted context | Project isolation and negative tests |
| Cost Ledger | Attribute usage and cost | Alerts and throttling |
| Audit Ledger | Record actions and results | Append-only from agent perspective |
| Connector Layer | GitHub and project tools | Least privilege; read-only first |

## 6. Hybrid execution policy
**Automatic only after policy activation:** read approved repositories, analyze evidence, prepare reports and drafts, run non-destructive sandbox tests, update internal PIES task status within defined permissions, and monitor costs.

**Explicit approval per action:** source/configuration/database changes, branches or pull requests, permission changes, external messages, publication, campaigns, new integrations, or expanded OAuth scopes.

**Separate heightened approval:** production deployment, DNS/domain changes, any purchase or additional spend, money movement, deletion, secret/key changes, owner privileges, or disclosure of sensitive data.

Every approval must identify project, agent, task, exact action, affected resources, payload version/hash, impact, cost, risk, rollback plan, and expiry. Approval is non-transferable; a changed payload requires new approval.

## 7. Memory and data isolation
Three layers: portfolio memory (shared goals, budget, principles, approved cross-project decisions, aggregated KPIs); project memory (project-specific requirements, decisions, data, logs); and agent memory (scoped work context).

Every record must carry tenant scope, project ID, and classification. No cross-project access by default. Portfolio summaries exclude secrets, customer details, and restricted content. Cross-project access requires a documented reason and explicit authorization. Secrets must never enter memory, prompts, or logs. Negative isolation tests are mandatory before persistent memory is enabled.

## 8. Initial data model
| Entity | Key fields |
|---|---|
| projects | id, name, status, owner, budget_cap, risk_level |
| repositories | id, project_id, provider, external_id, default_branch, access_mode |
| agents | id, name, role, project_scope, status, model_policy |
| agent_assignments | agent_id, project_id, permissions |
| tasks | id, project_id, owner_agent, status, priority, risk |
| task_runs | task_id, started_at, ended_at, result, evidence_refs |
| approvals | task_id, action_hash, approver, status, expires_at |
| decisions | project_id, decision, rationale, status, impact |
| memory_records | project_id, scope, classification, source_ref, content_ref |
| cost_events | project_id, agent_id, provider, usage, amount, currency |
| audit_events | actor, action, resource, timestamp, outcome, evidence_ref |

This is a conceptual model, not a finalized database schema. Schema creation requires separate review and approval.

## 9. Ruflo evaluation
Keep orchestration behind an adapter. Before adoption, test installation compatibility, agent lifecycle, routing, recovery, MCP authentication, permission boundaries, memory isolation, auditability, observability, cost attribution, safe shutdown, and actual resource use. Use a sandbox only; do not install in a live project repository or use production credentials during the proof of concept.

## 10. Repository integration
Start with read-only GitHub access. Register repositories explicitly. Never read .env contents or secret values. Do not write to existing project repositories without separate approval. Reuse existing agents from i-skills-agents-hub- rather than recreating equivalent roles.

## 11. Budget policy
The total portfolio ceiling is USD 200/month, including existing subscriptions and operating costs. PIES has no independent spending entitlement. Any new subscription, paid API, hosting, or usage increase requires an impact assessment, revised portfolio total, and explicit approval.

## 12. Delivery phases
1. Foundation: repository documentation, governance, registry design.
2. Read-only integration: GitHub metadata and repository inventory.
3. Control plane prototype: task, decision, approval, and audit records.
4. Orchestration proof of concept: compare Ruflo with existing workflows in a sandbox.
5. Isolated pilot: one low-risk workflow, initially read-only.
6. Controlled expansion: add projects only after security, cost, and quality gates pass.

## 13. Risk controls
| Risk | Control |
|---|---|
| Cross-project leakage | Project-scoped access and negative isolation tests |
| Agent overreach | Deny-by-default policy and scoped approvals |
| Secret exposure | No secret reads; redaction; no secrets in prompts/logs |
| Uncontrolled cost | Global ledger, alerts, quotas, hard stop |
| Orchestration lock-in | Adapter interface and replaceability tests |
| False completion claims | Evidence references and explicit status |
| Project disruption | Read-only first; separate write approval |
| Unauthorized production change | Heightened approval and deployment gate |

## 14. Current implementation boundary
This documentation step does not install Ruflo, create a database, configure credentials, connect external services, modify existing project repositories, deploy a service, or incur new spending. Each requires a separate decision and approval.
