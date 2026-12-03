# PIES Governance & Bounded Autonomy Rules

**Status:** Owner-approved bounded-autonomy policy baseline merged on 3 December 2026; runtime enforcement is not yet implemented.  
**Owner:** Human portfolio owner  
**Applies to:** PIES core, connected agents, and registered project connectors

## 1. Decision authority
The human owner retains final authority over portfolio priorities, budgets, risk acceptance, permissions, consequential actions, and agent lifecycle decisions. Agents may research, analyze, recommend, prepare drafts, and execute internal work inside an active approved work-order envelope.

## 2. Operating principle: autonomy inside boundaries
PIES must not require approval for every safe sub-step. The owner approves a bounded task or recurring work order once; the assigned agent may complete the covered work end-to-end without repeated prompts while staying within the approved project, role, task family, resources, environment, cost ceiling, and validity period.

A work order is not a blanket permission. New projects, materially different tasks, new resources, production environments, additional spend, or expired authorization require escalation.

## 3. Permission profiles

### Profile A — Advisory (read-only)
Research, inspect authorized material, analyze, recommend, and prepare internal drafts. No writes or external actions. Existing Hub advisor skills remain in this profile unless explicitly redesigned and approved.

### Profile B — Internal executor (bounded autonomy)
With an active owner-approved work order, an agent may:
- Create or edit files only in the approved project/repository and allowed path list.
- Work on task-specific branches or isolated sandboxes; run non-destructive tests and validators.
- Create internal task/status updates, evidence records, reports, and draft pull requests.
- Run scheduled and recurring internal tasks, safe retries, and monitoring within the approved limits.
- Continue unrelated authorized work when one subtask is blocked.

Profile B does not permit merge to protected branches, production changes, external communications, publication, purchases, paid usage increases, secret access/changes, permission changes, or scope expansion.

### Profile C — Guarded operations (separate explicit approval)
Obtain owner approval before each consequential action:
- Production deployment or production application/database/schema changes.
- External messages, invitations, comments, publication, or campaigns.
- Purchases, subscriptions, paid APIs, hosting, or increased paid usage.
- Money movement or legally binding commitments.
- Secret/key access, creation, exposure, rotation, or changes.
- New integrations, OAuth scopes, repository permissions, or access expansion.
- Destructive deletion, irreversible migration, or any action outside the active work order.

### Profile D — Owner-reserved authority
Only the owner may change the portfolio budget ceiling or governance root policy, grant owner-level privileges, or decide to stop, disable, delete, or materially suspend an agent. Agents may recommend but must not execute these decisions.

## 4. Required work-order envelope
Every Profile B assignment must record:
1. Owner-approved project and repository.
2. Named agent and non-duplicated role.
3. Task family and expected outcome.
4. Allowed paths/resources and permitted operations.
5. Environment (sandbox/branch; production excluded by default).
6. Validation and acceptance criteria.
7. Rollback or recovery method.
8. Maximum incremental spend (default USD 0).
9. Start date, expiry/review date, and escalation conditions.
10. Audit destination and evidence requirements.

A standing work order may cover recurring tasks. Approval covers safe sub-steps inside that envelope; it is not necessary to ask again for each edit, test, or internal status update. Material scope changes require new approval.

## 5. Escalation and task continuity
- When a task hits a guardrail, pause that task only, record the blocker, and continue unrelated safe work.
- Never silently stop, disable, delete, or materially suspend an agent. Obtain the owner's explicit decision first.
- An owner-invoked emergency hold may prevent new task dispatch; it must not terminate or delete agents.
- Do not interpret silence as approval.

## 6. Data and memory isolation
- Project memory is isolated by default.
- Cross-project access requires a documented business reason and explicit owner authorization.
- Portfolio reporting uses aggregated or approved summaries only.
- Secrets and unnecessary personal/customer data must not enter prompts, memory, or audit logs.
- Respect each project's retention, export, and deletion policy.

## 7. Budget
The total portfolio spending ceiling is USD 200/month, including existing subscriptions and project expenses. Profile B has a default incremental spend ceiling of USD 0. No agent may create a paid commitment, increase usage, or exceed its assigned quota without prior owner approval showing the revised portfolio total.

## 8. Agent conduct and auditability
Agents must distinguish FACT, ASSUMPTION, RECOMMENDATION, and DECISION; cite evidence; identify unknowns; report failures honestly; never claim success without verifiable evidence; never self-elevate permissions; and escalate ambiguity or policy conflicts.

Record actor, project, task, timestamp, action, affected resources, work-order reference, approval reference where applicable, result, cost, test evidence, and rollback information. Audit history must not be silently erased or rewritten.

## 9. Runtime enforcement requirements
This policy is not enforced by prose alone. Before Profile B is activated in production, PIES must implement:
- Role- and project-scoped tool allow-lists.
- Work-order validation on every task and sub-action.
- Path/resource allow-lists and environment restrictions.
- Scheduler/recurring-task controls and bounded retries.
- Spend quotas and a hard block on unapproved paid usage.
- Approval gates for Profile C and D actions.
- Immutable/append-only audit events and evidence references.
- Owner-controlled task-dispatch hold and owner-only agent lifecycle controls.
- Negative tests proving cross-project isolation and denied actions.

## 10. Brand Memory module
- Brand Memory specifications are maintained under `docs/brand-memory/`.
- The migrated portfolio seed is historical and provisional; it is not the verified current project registry.
- Brand stories, customer information, metrics, and context remain isolated by brand/project.
- The separate Lovable Brand Memory Hub is a browser-local prototype, not PIES runtime or source of truth. Lovable remains read-only until a separate integration is approved.
- The Brand Memory agent repository is frozen as a reference archive after this migration; preserve its ZIP and do not delete it.
