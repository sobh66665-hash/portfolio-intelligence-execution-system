# Portfolio Agent Reference & KPI Operating System
**Version:** 1.0 | **Effective:** 2026-12-29 | **Status:** Owner-directed governance baseline; operational execution is evidenced separately.
**Coverage:** Every agent, role, skill, manager, reviewer and repository in the account, whether active, inactive, proposed, archived or placeholder. Operational priority remains Loqta Main 70%, San3a 20%, CFO Insights Website 10%; excluded projects are reference-only unless reactivated.

## 1. Mandatory agent charter
Every agent/role must have an individual charter containing: (1) mission and boundaries; (2) measurable outcomes; (3) inputs and acceptance checks; (4) outputs and required schema; (5) upstream providers and downstream recipients; (6) escalation route; (7) source register with exact title/version/official URL; (8) role-specific KPI definitions; (9) review and evidence rules; (10) authority restrictions. A role without a completed charter is DOCUMENTED_INCOMPLETE, not silently treated as operational.

## 2. Handoff contract — mandatory fields
Every handoff must carry: Work ID and parent ID; sender and receiver role; purpose; source links and checked dates; FACT / INFERENCE / ASSUMPTION / UNKNOWN labels; scope-in/out; required input and its completeness; deliverable format; acceptance criteria; risk/priority; dependencies; deadline/review point; approval/authority status; cost status; evidence links; open questions; next owner. Receiver acknowledges receipt or returns a structured missing-input list. No implicit acceptance.

## 3. Standard status vocabulary
PROPOSED_NOT_EXECUTED; DOCUMENTED_NOT_ACTIVE; ACTIVE_ASSIGNMENT; IN_PROGRESS; EXECUTED_EVIDENCE_PENDING; EXECUTED_AND_VERIFIED; ATTEMPTED_NOT_COMPLETED; BLOCKED; UNAVAILABLE; NOT_CHECKED; SUPERSEDED_OR_WITHDRAWN; ARCHIVED. APPROVED_FOR_PLANNING is not execution authorization. A draft is not a sent message. A workflow success is not business acceptance.

## 4. Reference lifecycle and weekly update system
Each source record must include: Source ID; exact title; publisher/owner; jurisdiction and subject; version/edition; status (current/draft/withdrawn/under revision); official URL/feed; authoritative location (clause/section/page if verified); date/time checked UTC; reviewer; evidence (official page/version notice/release note); outcome; change summary; applicability; affected roles/processes/tests/training/KPIs; action owner and due date.
Weekly statuses:
- UPDATED — official change verified; record new version/date and impact.
- NO_NEW_UPDATE_FOUND — official source page/feed checked; no new release/update found as of timestamp. State that this is a finding, not an explanation for why publisher issued nothing.
- POSSIBLE_UPDATE_REQUIRES_REVIEW — draft, notice, errata or proposed change found; applicability not yet settled.
- UNAVAILABLE_TO_VERIFY — official source inaccessible/paywalled/broken/ambiguous; say exactly why; do not infer no update.
- SUPERSEDED_OR_WITHDRAWN — official withdrawal/replacement confirmed.
- NOT_CHECKED — not examined; exception, never equivalent to no update.
Review every source weekly on Friday (or next working day if schedule unavailable); critical/regulatory alerts are checked immediately when identified. Use official publisher pages, release feeds, regulator gazettes and standards-body catalogues. Search snippets, third-party summaries, unchanged URLs and cached copies are not evidence of currency. Paid standards: do not claim full-text review when only catalogue metadata is accessible.
A changed source triggers a documented impact assessment; external guidance does not automatically amend company policy. Version-pin sources used in decisions and tests. Keep historical versions and change log; never overwrite history.

## 5. Role-specific reference families
- Portfolio governance/COO/dispatch: PMI PMBOK Guide 8th ed (Nov 2025); ISO 9001:2026; ISO 31000:2018 while ISO/DIS 31000 is draft; COSO Internal Control—Integrated Framework 2013 and ERM 2017; applicable contract/authority policy.
- Internal audit/GRC/controls: IIA Global Internal Audit Standards 2024 (effective 9 Jan 2025), IIA Topical Requirements as applicable; COSO ICIF 2013; COSO ERM 2017; ISACA COBIT 2019; ISO 31000:2018 / successor only when final.
- Software/product/UX/QA: W3C WCAG 2.2; WAI-ARIA Authoring Practices; OWASP ASVS 5.0.0 stable; OWASP Top 10 current release; platform vendor docs (GitHub, Lovable, Supabase) pinned to version/date.
- Food marketplace/restaurant growth (Egypt): Egyptian NFSA official regulations/guidance; Egyptian Consumer Protection Agency; Egyptian Data Protection Law 151/2020 and official executive/regulatory status; Ministry of Supply/Commerce and tax authorities where applicable; official platform policies; GS1 standards for traceability only where applicable. Legal applicability must be confirmed by qualified counsel; do not invent local obligations.
- Professional networking / lead research: LinkedIn User Agreement and Professional Community Policies; applicable privacy/data protection laws by target market; official company pages and public professional sources; no restricted scraping or automated outreach.
- Freelance/finance advisory: IIA standards, COSO, IFRS issued standards and local endorsed standards (SOCPA for KSA, relevant Egyptian authority for Egypt); local tax/business licensing guidance; professional ethics and engagement terms. Do not present unlicensed regulated services as authorized.
- Courses/education: official accreditation/licensing rules by country, copyright/licensing terms, assessment design references, accessibility WCAG where digital.
- CFO website: WCAG 2.2, WAI-ARIA, OWASP ASVS 5.0.0, applicable privacy law by actual target jurisdiction, IFRS/management accounting references only for factual finance content. Website review scope only unless owner expands it.
- San3a service marketplace: local consumer, commercial, labor/contractor, privacy, identity-verification and payment rules for each launch jurisdiction; official technical/product sources; WCAG 2.2; OWASP ASVS 5.0.0; ISO 31000/COSO for risk/control design.

## 6. KPI dictionary and rules
KPIs must be defined before measurement with formula, numerator/denominator, population, period, exclusions, source, owner, target rationale and data-quality grade. Establish baseline for first 30 days; do not fabricate targets or report missing telemetry as zero.
Common mandatory KPIs:
1. On-time delivery = accepted deliverables by due date / deliverables due.
2. First-pass acceptance = deliverables accepted without material rework / reviewed deliverables.
3. Evidence completeness = required evidence fields present / required evidence fields.
4. Handoff acceptance latency = median time from sent to acknowledged/accepted-or-returned.
5. Rework rate = returned deliverables requiring correction / reviewed deliverables.
6. Blocker age = median and max age of open blockers.
7. Reference currency coverage = sources with completed weekly official check / sources due.
8. Reference change impact SLA = changed sources with impact assessment within 5 working days / changed sources.
9. Source traceability = material claims with source URL/date/version / material claims sampled.
10. Critical failure count = verified critical control/competency failures (report count and severity; no averaging away).
11. Cost per accepted deliverable = evidenced direct cost / accepted deliverables; if cost data unavailable mark UNAVAILABLE.
12. Duplicate work rate = confirmed duplicate work items / work items sampled.
13. User-journey defect escape rate = material defects found after acceptance / defects found in the measured release window (only if release evidence exists).
14. Outcome metric per agent (role-specific below); never use activity volume alone as success.
No vanity KPI, no fabricated denominator, no target without baseline or justified external benchmark. Every KPI report includes source timestamp, owner, sample size, limitations and confidence.

## 7. Reporting cadence
Daily: each assigned role reports work completed, attempted, blocked, proposed; exact evidence; KPI values only where measurable; source changes and next handoff.
Weekly Friday: role competency assessment and source currency review; complete status for every registered source, including NOT_CHECKED exceptions; KPI trend and data quality; independent review; unresolved risks; owner decisions. Roles never assigned work still receive a quarterly readiness review and weekly reference currency check if their source register is maintained; no performance grade without observed work.
Monthly: review KPI usefulness, source relevance, role boundaries, duplicated responsibilities and stale charters.

## 8. Competency and independence
Weekly role-specific exam: four levels, MCQ plus open response, at least 60% applied analysis; strict rubric; no courtesy points; pass 85/100 and at least 70% in every section; critical failures override total score. Independent Reviewer samples all critical failures, borderline/fail cases and at least 20% of other assessments (minimum two when available). A role cannot assess itself. Unassigned/uninstalled roles are NOT_ASSESSED, not passed.

## 9. Governance / authority
This standard does not authorize spending, external communications, data access, code changes, database/auth/RLS/schema/migrations, secrets/scopes, deployment, publishing, production changes or legal commitments. Those remain separately authorized. Do not install a skill or create a runtime merely by committing a definition. Preserve existing project-specific approvals and restrictions.

## 10. Official sources initially registered (currency checked 2026-12-29)
- IIA Global Internal Audit Standards 2024, effective 2025-01-09: https://www.theiia.org/en/content/standards/complete-global-internal-audit-standards/
- COSO Internal Control—Integrated Framework: https://www.coso.org/guidance-on-ic
- PMI PMBOK Guide 8th Edition, publication Nov 2025; errata last updated Apr 2026: https://www.pmi.org/standards/pmbok
- ISO 31000:2018 remains current at checked date, but ISO/DIS 31000 Edition 3 is under development/enquiry and will replace it when finalized: https://www.iso.org/standard/31000 and https://www.iso.org/standard/88574.html
- ISO 9001:2026 announced as published 2026-09-16: https://committee.iso.org/sites/tc176/home/news/content-left-area/news-and-updates/news.html
- W3C WCAG 2.2 Recommendation: https://www.w3.org/TR/WCAG22/
- OWASP ASVS 5.0.0 stable (2025-05-30): https://asvs.owasp.org/
- Egyptian NFSA official portal (verify specific regulations per task): https://www.nfsa.gov.eg/
- Egypt Personal Data Protection Law 151/2020 (official gazette/legal source and executive status require jurisdictional legal verification): https://mcit.gov.eg/
- LinkedIn policies: https://www.linkedin.com/legal/user-agreement and https://www.linkedin.com/legal/professional-community-policies
- IFRS issued standards: https://www.ifrs.org/issued-standards/
- SOCPA: https://www.socpa.org.sa/

## 11. Initial currency assessment
UPDATED/CONFIRMED CURRENT: IIA GIAS 2024 (effective 2025); WCAG 2.2; OWASP ASVS 5.0.0 stable; PMI PMBOK 8th edition (Nov 2025; errata checked Apr 2026); ISO 9001:2026 publication announcement (2026-09-16).
POSSIBLE_UPDATE_REQUIRES_REVIEW: ISO 31000 revision — ISO/DIS 31000 Edition 3 entered enquiry phase in 2026 and will replace 2018 after final publication. Until then ISO 31000:2018 remains the published current edition.
NO_NEW_UPDATE_FOUND: Not assigned to any source unless its official source page/feed was actually checked and timestamped in the weekly register.
UNAVAILABLE_TO_VERIFY / NOT_CHECKED: Local regulatory registers for each market need a separate exact law/regulation-level review; this baseline does not certify legal compliance.
