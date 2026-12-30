# Portfolio Email Campaign Governance

**Status:** Governance specification only. PIES is not an email-marketing sender and does not connect project mailboxes.
**Purpose:** Coordinate and control project-specific email campaigns without mixing audiences, approvals, secrets, or project data.

## 1. Portfolio campaign register

Every campaign must have a unique `campaign_id` and these minimum fields:

- Project and canonical repository.
- Campaign owner and accountable approver.
- Campaign lane: promotional, requested follow-up, service/transactional, or internal digest.
- Audience definition, source, permission/consent evidence, and suppression snapshot.
- Sender identity and sending provider.
- Subject/body/template version and content hash.
- CTA, links, claims and evidence.
- Schedule, send limit, and campaign expiry.
- Approval status and approval reference.
- Test-send evidence, batch outcome, bounce/complaint/opt-out metrics.
- Actual provider cost or `UNAVAILABLE`.

## 2. Project-specific boundaries

| Project/repository | Permitted email use case | Approval boundary |
|---|---|---|
| Loqta Main — `loqta-restaurant-growth-agent` | Seller discovery, seller education, opt-in customer offers/newsletter | Founder approval of exact message, recipient/audience, channel, terms, timing and batch |
| San3a — `san3a-platform` | Provider/contractor discovery, customer education, opt-in updates | Explicit COO/founder authorization as applicable; no job/income guarantees |
| CFO Insight — `cfo-insight-website` | Enquiry acknowledgements, opt-in finance education, consultation nurture | Separate opt-in; privacy/security review; no client financial data in promotional mail |
| PIES — `portfolio-intelligence-execution-system` | Internal campaign status digest and governance alerts only | No external promotional audience; internal reporting only |

Khidma, Loqta Modah, and other inactive portfolio repositories are outside the active three-project scope unless the founder explicitly reopens them.

## 3. Shared lifecycle and gates

`PROPOSED → DRAFTED → SOURCE_AND_CONSENT_CHECKED → CONTENT_REVIEWED → APPROVAL_PENDING → APPROVED → TESTED → SCHEDULED → SENT → RECONCILED`

Terminal or exception states: `REJECTED`, `EXPIRED`, `CANCELLED`, `BLOCKED`, `BOUNCED`, `COMPLAINT`, `DO_NOT_CONTACT`.

- Approval is exact-version and exact-audience specific.
- Approval to design or prepare a campaign is not approval to send.
- No silent opt-in, purchased lists, guessed addresses, or cross-project audience reuse.
- Suppression and unsubscribe status take precedence over campaign membership.
- Material content, audience, sender, schedule, or offer changes invalidate approval.
- No campaign can be sent until the project has an approved provider integration, verified sender domain, tested suppression controls, and an auditable event trail.
- The founder's one-off Gmail connectivity test is not a portfolio campaign provider and must never be reused for bulk sending.

## 4. Responsibilities

| Role | Responsibility |
|---|---|
| Project marketing owner | Defines audience, objective, content, and success metric |
| Research/lead role | Supplies source-backed, permission-appropriate audience records |
| Product/privacy/security reviewer | Checks claims, data minimization, consent, links, and security |
| COO | Coordinates cross-project readiness and resolves operational conflicts |
| Founder | Approves reserved external communications and commercial claims |
| Sending provider | Executes only an approved batch and returns delivery events |
| Results monitor | Reconciles actual sends, replies, bounces, complaints, opt-outs, and outcomes |

No agent may claim to have sent an email unless provider evidence or a verified human send record exists.

## 5. Cross-project KPI dashboard

Show metrics separately by project and campaign: eligible audience, consent coverage, attempted, accepted by provider, delivered where available, hard bounces, complaints, unsubscribes, clicks, replies, qualified conversations, meetings, conversion, and cost. Do not combine project audiences or hide denominator differences.

## 6. Security and compliance controls

- Store provider credentials only in approved secret stores; never in source files, logs, issues, or campaign exports.
- Use least-privilege provider credentials and rotate/revoke them when exposure is suspected.
- Apply rate limits, idempotency keys, test mode, batch caps, and emergency stop controls.
- Never send sensitive personal, financial, identity, or customer case data in promotional mail.
- Respect applicable law, platform terms, recipient preferences, and opt-outs.
- Keep transactional/service messages separate from promotional messages.
- Retain only the minimum campaign evidence needed for audit and operational reporting.

## 7. Readiness checklist before any project activation

1. Project owner and audience are defined.
2. Permission/consent evidence and suppression process are verified.
3. Sender domain and provider are approved and authenticated.
4. Template claims and CTA are reviewed.
5. Exact version, audience snapshot, timing, and send cap are approved.
6. Internal test succeeds without exposing real prospect/customer data.
7. Bounce, complaint, unsubscribe, reply, and emergency-stop paths are tested.
8. Reconciliation report is available.

**Current implementation truth:** This is a governance standard. It does not create a connected runtime, email integration, or automatic sender. Project repositories remain responsible for their own implementation and approval records.
