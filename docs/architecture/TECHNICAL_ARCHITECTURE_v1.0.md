# PIES — Technical Architecture v1.0

**Portfolio Intelligence & Execution System**  
**Date:** 3 December 2026  
**Status:** Architecture baseline; hardened SQLite orchestration MVP remains on a review branch, with no live agent execution enabled  
**Operating model:** Central Hub + Hybrid Execution  
**Portfolio spending ceiling:** USD 200/month, inclusive of existing project costs

## 1. Executive summary
PIES is the portfolio control plane coordinating existing projects and agents. It does not replace project repositories. It provides portfolio visibility, bounded autonomy, policy enforcement, approvals, task orchestration, isolated memory, cost tracking and auditability. Ruflo remains an evaluation candidate pending a sandbox proof of concept.

The operating principle is pre-approved autonomy with controlled escalation: agents complete safe internal work within owner-approved work orders without repeated approval for each sub-step. Consequential actions remain gated.

## 2. Goals
- Unified view of projects, agents, tasks, risks, decisions, costs and outcomes.
- Reuse existing agents and avoid role duplication.
- Keep project data and memory isolated by default.
- Automate recurring allow-listed internal tasks.
- Allow bounded internal edits and tests under standing work orders.
- Require explicit approval for consequential actions.
- Record recommendations, approvals, executions, evidence and outcomes.
- Keep total portfolio spending within USD 200/month.

## 3. Scope
PIES is a control plane, not a replacement for project systems of record. Its intended components include a CEO/Chief of Staff control room, project and agent registry, task and decision tracking, policy/approval gate, isolated memory gateway, scheduler/orchestration adapter, cost ledger, audit trail and controlled pilots.

Out of scope without separate approval: production changes/deployments, external messaging, publishing, payments, purchases, new subscriptions, expanded permissions, secret access and agent self-elevation.

## 4. Permission profiles
| Profile | Permitted work | Approval model |
|---|---|---|
| A — Advisory | Read, research, analyze, recommend, draft | No write tools |
| B — Internal executor | Scoped branch/sandbox edits and non-destructive tests | One bounded owner-approved work order |
| C — Guarded operations | Production, external communication, publication, spend, secrets, permissions, integrations, destructive actions | Separate explicit owner approval |
| D — Owner-reserved | Budget ceiling, governance root, owner privileges, stop/disable/delete agents | Owner only |

Every Profile B work order must define project, agent, task family, allowed resources, permitted operations, environment, validation, rollback, cost cap, expiry and audit destination.

## 5. Current implementation boundary
The SQLite MVP on `feat/pies-orchestration-runtime-mvp` includes bounded Profile B work orders, task queueing, idempotency, leases, retries, dead-letter handling, schedule ticks and application-level append-only audit events. The hardening revision adds per-task path/operation constraints and stricter lease/path validation.

It is not a live agent runtime. Owner approvals and worker IDs are not authenticated identities; no LLM/agent executor, persistent worker or scheduler daemon, webhook/API server, connected project executor or per-tool enforcement exists. Scheduler ticks enqueue only when invoked. Ruflo is not installed or activated. No production service, external communication, paid service or new credential was created. A real Profile B pilot remains gated on authenticated approvals, isolated worker identity, per-tool enforcement and security tests.
