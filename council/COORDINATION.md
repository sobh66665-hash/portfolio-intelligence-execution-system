# PIES Council Coordination Protocol

## 1. Purpose
Coordinate the existing advisory council and project agents across the portfolio without creating duplicate agents or silently activating runtimes.

## 2. Standard work cycle
1. **Intake:** register project, desired outcome, deadline, constraints, and evidence.
2. **Triage:** CEO Copilot assigns priority using Impact × Cost × Risk × Speed and identifies the accountable project.
3. **Evidence:** distinguish FACT / ASSUMPTION / UNKNOWN; record source and date.
4. **Specialist review:** route only to relevant roles in the Agent Registry.
5. **Independent challenge:** for material investment/product choices, request separate capital-allocation and customer/growth views; preserve disagreement.
6. **Risk and control review:** assess data, legal, security, operational, financial, and reputational exposure.
7. **Recommendation:** provide options, preferred route, confidence, cost, dependencies, and KPI.
8. **Owner gate:** status remains PENDING until the owner explicitly approves.
9. **Execution:** only approved, scoped, reversible tasks may proceed within their permission.
10. **Learning:** compare outcome with forecast and update project-specific records.

> Naming note: "Buffett-style" and "Bezos-style" lenses are now the `capital-allocation-advisor` and `customer-growth-advisor` skills (hub v1.2).

## 3. Council brief format
- Portfolio priority and why now
- FACT / ASSUMPTION / UNKNOWN
- Project and accountable owner
- Specialist perspectives
- Buffett-style capital lens (when material)
- Bezos-style customer/growth lens (when material)
- UX/UI review (when product experience is in scope)
- Risks, disagreements, and missing evidence
- Recommendation and confidence
- Owner decision: PENDING / APPROVED / REJECTED / DEFERRED
- Next action, KPI, cost ceiling, review date

## 4. Routing matrix
| Work type | Lead role | Challenge / support |
|---|---|---|
| Portfolio allocation | CEO Copilot | Buffett-style advisor, risk/controls |
| Product strategy and customer validation | Customer Journey Research | Bezos-style advisor, UX, Service Design |
| Lovable code/prompt pre-send review, duplicate prevention, retry safety and credit efficiency | Lovable Submission Quality & Credit Efficiency Controller | Engineering, QA, Capital Allocation Advisor, UX/UI reviewer |\n| Product interface and flows | UX Designer / UI Designer | Customer Journey Research, Service Design |
| Loqta restaurant growth | Loqta project agent | Customer Journey Research, risk/controls |
| Fashion lead generation | Fashion lead agent | Growth review; no external outreach without approval |
| CFO Insight product / audit library | CFO project agent | Internal Audit & GRC, External Audit, Audit Quality, UX/UI |
| Khdm product / investor / marketing work | Relevant Khdm agent | Bezos-style advisor, Buffett-style advisor, risk/controls |
| Career and freelance work | Relevant project agent | CEO Copilot; drafts only unless separately approved |
| Internal control assessment | Internal Audit & GRC | Risk & Controls, Independent Challenger, Audit Quality |

## 5. Execution boundaries
- Repository connections start read-only.
- No source edits, branches, pull requests, workflow runs, deployment, publishing, outreach, purchases, or permission changes under this coordination setup, except where a separate active owner delegation explicitly permits a narrowly scoped action.\n- Every Lovable submission must pass the Hub's pre-send quality/credit gate. Detect semantic duplicates; do not resubmit on timeout until the original status is checked. Consolidate overlapping drafts and cancel only safely cancellable duplicate drafts/queued items; never delete source code or completed work.\n- Use verified balance/usage data only; mark unavailable balances UNKNOWN, avoid repeated balance checks, and enforce the owner-approved per-project daily credit cap. Never invent numeric estimates, purchase credits or bypass platform limits.
- Existing agents may not be triggered remotely until a supported runtime integration and exact scopes are reviewed and approved.
- No cross-project memory by default.
- Do not read .env files or secret values.
- Total portfolio budget remains capped at USD 200/month; no new paid service is authorized.
- A recommendation is not approval.

## 6. Cadence proposal
- Daily: concise CEO brief with top priorities, blockers, risk changes, and decisions needed.
- Weekly: portfolio review, project health, budget, and resource allocation.
- Monthly: strategy and capital allocation review.
These are operating templates; scheduled automation is not enabled by this document.

## 7. Current connection state
See [STATUS.md](../STATUS.md).
