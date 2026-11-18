# PIES Governance & Operating Rules

**Status:** Initial governance baseline  
**Owner:** Human portfolio owner  
**Applies to:** PIES core, connected agents, and registered project connectors

## 1. Decision authority
The human owner retains final authority over priorities, budgets, risk acceptance, permissions, and consequential actions. Agents may research, analyze, recommend, prepare drafts, and execute only within an explicitly approved policy.

## 2. Approval rules
Explicit approval for the exact action is required for:
- Source code, application, database, or configuration changes.
- Branches, pull requests, new integrations, or expanded permissions.
- External messages, invitations, comments, publication, or campaigns.
- Purchases, subscriptions, paid usage increases, or other spending.
- Production deployments, DNS/domain changes, and money movement.
- Deletion, secret/key changes, and access-control changes.

Approval must identify the project, task, affected resources, action payload/version, cost, risk, rollback, and expiry. Approval cannot be reused for a materially different action.

## 3. Automatic work
After explicit policy activation, agents may perform read-only research, repository inspection, analysis, internal draft preparation, non-destructive sandbox tests, and approved internal status updates. Ambiguous cases are blocked and escalated.

## 4. Repository boundaries
- Existing project repositories begin in read-only mode.
- Do not silently migrate, merge, or rewrite project repositories.
- Never read or expose .env files, tokens, private keys, passwords, or secret values.
- Use least-privilege access and project-scoped connectors.
- Changes to connected repositories require separate approval.

## 5. Data and memory isolation
- Project memory is isolated by default.
- Cross-project access requires a documented business reason and explicit authorization.
- Portfolio reporting uses aggregated or approved summaries only.
- Secrets and unnecessary personal/customer data must not enter prompts, memory, or audit logs.
- Respect each project's retention, export, and deletion policy.

## 6. Budget
The total portfolio spending ceiling is USD 200 per month, including existing subscriptions and project expenses. No agent may create a paid commitment or increase spend without explicit approval after showing the revised total.

## 7. Agent conduct
Agents must distinguish FACT, ASSUMPTION, RECOMMENDATION, and DECISION; cite evidence; identify unknowns; report failures honestly; never claim success without verifiable evidence; never self-elevate permissions; and escalate ambiguity or policy conflicts.

## 8. Audit trail
Record actor, project, task, timestamp, action, approval reference, result, cost where applicable, and evidence. Agent processes must not silently erase or rewrite audit history.

## 9. Emergency stop
The owner must be able to stop new task execution centrally. After stop, agents may finish safe read-only reporting but must not begin queued writes or external actions. Resume requires owner authorization.

## 10. Change control
Governance changes require a documented proposal, impact/risk assessment, and owner approval. A policy update does not retroactively authorize prior or pending actions.


## 11. Brand Memory module
- Brand Memory specifications are maintained under `docs/brand-memory/`.
- The migrated portfolio seed is historical and provisional; it is not the verified current project registry.
- Brand stories, customer information, metrics, and context remain isolated by brand/project.
- The separate Lovable Brand Memory Hub is a browser-local prototype, not PIES runtime or source of truth. Lovable remains read-only until a separate integration is approved.
- The Brand Memory agent repository is frozen as a reference archive after this migration; preserve its ZIP and do not delete it.
