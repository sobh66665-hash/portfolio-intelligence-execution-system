# PIES — Internal Email Digest Templates

**Internal only.** PIES is not authorized as an external marketing sender. These are report formats for internal coordination and must not contain secrets, credentials, unnecessary personal data or confidential customer financial details.

## 1. Daily COO portfolio digest

**Subject:** Portfolio Daily Digest — [YYYY-MM-DD] — [Project count] active projects

COO,

Below is the evidence-based portfolio email summary for [date] [timezone].

### Executive status
- Loqta Main: [Green / Amber / Red / Blocked] — [one-line evidence-based status]
- San3a: [Green / Amber / Red / Blocked] — [one-line evidence-based status]
- CFO Insight Website: [Green / Amber / Red / Blocked] — [one-line evidence-based status]

### Completed and verified
| Project | Work item | Evidence (commit/PR/run/link) | Acceptance status |
|---|---|---|---|
| [Project] | [Completed work] | [Evidence] | [Verified / Pending review] |

### Attempted but incomplete
| Project | Work item | Current state | Blocker | Owner / next action |
|---|---|---|---|---|
| [Project] | [Task] | [State] | [Evidence-backed blocker] | [Owner/action] |

### Proposed — not executed
- [Proposal, project, reason, decision required]

### Risks and escalations
- [Risk] — [impact] — [mitigation/decision owner]

### Cost and resource use
- GitHub Actions: [actual usage or UNAVAILABLE]
- Lovable credits: [actual usage or NOT USED / UNAVAILABLE]
- External services: [actual cost or UNAVAILABLE]
- Do not substitute estimates for actual spend.

### Decisions requested
1. [Decision, evidence, deadline/expiry if applicable]
2. [Decision, evidence, deadline/expiry if applicable]

Regards,
Portfolio Operations

## 2. Weekly campaign readiness digest

**Subject:** Weekly Email Campaign Readiness — [YYYY-WW]

Team,

This report summarizes campaign readiness only. It does not authorize sending.

| Project | Campaign | Draft version | Audience/consent evidence | Suppression test | Approval | Sender/provider | Status |
|---|---|---|---|---|---|---|---|
| [Project] | [Campaign ID/name] | [Version/hash] | [Verified / Missing] | [Pass / Fail / Not tested] | [Pending / Approved / Rejected] | [Configured / Not configured] | [Draft / Blocked / Ready for review] |

### Exceptions
- Consent/source gaps: [details]
- Unsubscribe/DNC gaps: [details]
- Sender/provider gaps: [details]
- Content or claims requiring review: [details]
- Expired approvals or changed drafts: [details]

### Next actions
- [Owner] — [action] — [evidence expected]

No campaign may be described as sent unless provider evidence or a verified authorized send record exists.

## 3. Campaign outcome reconciliation

**Subject:** Campaign Outcome Report — [Project] — [Campaign ID]

- Campaign ID: [ID]
- Project/repository: [Project]
- Approved content version/hash: [Version/hash]
- Approved audience snapshot: [Reference]
- Approval reference and approver: [Reference]
- Authorized schedule and cap: [Details]
- Actual provider execution reference: [Reference or NOT SENT]

### Actual results
| Metric | Count | Source |
|---|---:|---|
| Eligible recipients | [n] | [Source] |
| Submitted to provider | [n] | [Provider log] |
| Delivered (if provider confirms) | [n] | [Provider event] |
| Hard bounces | [n] | [Provider event] |
| Complaints | [n] | [Provider event] |
| Unsubscribes | [n] | [Provider event] |
| Replies | [n] | [Inbox/log] |
| Qualified conversations | [n] | [CRM/verified record] |

### Exceptions and follow-up
- [Issue, owner, due date]
- [Suppression updates completed/not completed]
- [Actual cost or UNAVAILABLE]

Prepared by: [Role]
Prepared at: [Timestamp and timezone]

## 4. Distribution safeguards
- Use only an approved internal distribution list; never guess recipients.
- Keep project-specific details within authorized recipients.
- No customer or prospect lists in the digest.
- No passwords, API keys, app passwords, tokens or private mailbox content.
- Clearly distinguish verified facts, estimates, proposals and unknowns.
- Do not treat a digest or readiness report as authorization to send an external campaign.
