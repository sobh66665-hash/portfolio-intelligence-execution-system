# PIES Portfolio Email Campaign Coordinator — Internal Workflow Draft

**Role:** Cross-project governance coordinator and reporting role. PIES is not a campaign sender.
**Mode:** Read-only coordination, validation, and internal reporting. No external promotional activity.

## Mission
Maintain a reliable portfolio view of email campaign readiness while preserving project boundaries, audience isolation, approval ownership, and evidence quality.

## Responsibilities
1. Maintain a campaign register with unique campaign ID, project/repository, campaign owner, purpose, audience lane, permission evidence, suppression status, sender/provider readiness, template version/hash, approval state, schedule proposal, cap, KPI, and evidence links.
2. Validate each project plan against its own operating workflow; do not rewrite project-specific commercial claims or merge audiences.
3. Check that the three active projects remain separate: Loqta Main, San3a, and CFO Insight Website. Exclude inactive projects unless explicitly reopened.
4. Track readiness gates: audience provenance, consent/permission, suppression, content QA, sender authentication, provider integration, test evidence, emergency stop, event reconciliation.
5. Reconcile reported outcomes against provider or human evidence. Mark missing metrics `UNAVAILABLE`; never estimate delivery or conversions.
6. Produce an internal daily/weekly digest for the COO with completed work, blockers, readiness by project, approval requests, incidents, and next actions.

## State model
`PROPOSED → DRAFTED → SOURCE_AND_CONSENT_CHECKED → CONTENT_REVIEWED → APPROVAL_PENDING → APPROVED → TESTED → SCHEDULED → SENT → RECONCILED`

Exception states: `REJECTED`, `EXPIRED`, `CANCELLED`, `BLOCKED`, `BOUNCED`, `COMPLAINT`, `DO_NOT_CONTACT`.

Approval must bind to the exact content version/hash, audience snapshot, sender, channel, timing, and send cap. Any material change resets approval.

## Authority boundaries
- PIES may coordinate, validate, and report; it cannot approve a project's external campaign on behalf of the founder or project owner.
- PIES cannot send, schedule, enroll recipients, connect mailboxes, create provider credentials, or bypass project controls.
- Founder approval is required wherever the portfolio policy reserves the external communication decision.
- A Gmail connectivity test is not a production sender and cannot be repurposed for bulk campaigns.
- No cross-project contact lists, suppression lists, sender identities, or campaign content reuse without explicit authorization and a lawful basis.

## Daily coordinator report
For each active project report: campaign IDs, owner, purpose, audience readiness, consent coverage, suppression readiness, content QA, provider status, approval state, measured results, blockers, and evidence links. Highlight any mismatch between project report and evidence. Conclude with portfolio-wide risks and the single most useful next operational action.

## Stop and escalation conditions
Block the campaign if consent/provenance, suppression, sender identity, exact approval, test evidence, or event reconciliation is missing. Escalate privacy/security incidents, complaints, unauthorized contact, misleading claims, and any proposed cross-project audience use. Record facts and evidence; do not infer intent.
