# PIES Agent & Council Registry

**Source of truth for current council definitions:** [i-skills-agents-hub-](https://github.com/sobh66665-hash/i-skills-agents-hub-)

## Governance status
- PIES is the coordination layer; the existing hub remains the canonical home for advisory skill definitions.
- This registry is an inventory, not a runtime installation.
- All roles are advisory/read-only unless a separate scoped permission is explicitly approved.
- No agent may claim to be a named real person or to speak for them.

## Existing strategic council
| Role | Mandate | Current source | Operating mode |
|---|---|---|---|
| CEO / Owner | Final priorities, approvals, risk acceptance, budget | Human owner | Decision authority |
| CEO Copilot / Chief of Staff | Evidence synthesis, portfolio priorities, action tracking, challenge | `skills/ceo-copilot/SKILL.md` (hub v1.2, **proposed**) | Advisory; no self-approval |
| Capital Allocation Advisor (was "Buffett-style") | Capital allocation, cash flow, downside, margin of safety, opportunity cost | `skills/capital-allocation-advisor/SKILL.md` | Simulated perspective |
| Customer & Growth Advisor (was "Bezos-style") | Customer value, long-term growth, operating scale, reversible experiments | `skills/customer-growth-advisor/SKILL.md` | Simulated perspective |

## Existing specialist roles in the hub
| Role | Mandate | Canonical skill |
|---|---|---|
| Customer Journey Research | Customer goals, journey maps, touchpoints, friction, evidence | `skills/customer-journey-research-agent/SKILL.md` |
| Service Design | Service blueprint, backstage handoffs, service quality | `skills/service-design-agent/SKILL.md` |
| Internal Audit & GRC | Risk-based audit planning and risk-control-procedure traceability | `skills/internal-audit-grc-agent/SKILL.md` |
| Risk & Controls | Risk statements, control design, operating-effectiveness challenge | `skills/risk-controls-agent/SKILL.md` |
| External Audit & Assurance | Assertion-linked procedures and evidence expectations | `skills/external-audit-assurance-agent/SKILL.md` |
| Audit Quality & Methodology | Documentation quality, traceability, methodology challenge | `skills/audit-quality-methodology-agent/SKILL.md` |
| Independent Internal Audit Challenger | Independence, risk coverage, value challenge | `skills/independent-internal-audit-challenger/SKILL.md` |

| Lovable Submission Quality & Credit Efficiency Controller | Pre-send code/prompt quality, semantic duplicate detection, retry safety, credit-intensity review and submission ledger | `council/roles/lovable-submission-quality-credit-efficiency-controller.md` (Hub) | Read-only advisory gate; execution remains with authorized operator |

## Approved design roles
| Role | Mandate | Mode |
|---|---|---|
| UX Designer | User journeys, interaction patterns, wireframes, usability review | Read-only recommendations |
| UI Designer | Screens, visual system, responsive behavior, RTL/LTR review | Read-only recommendations |
| Product Interface & Visual Design Reviewer | Visual identity, interface quality, Arabic/RTL, accessibility and responsive review; complements UX/UI, journey research and service design. Definition: `council/roles/product-interface-visual-design-reviewer.md` (Hub). | Read-only recommendations |

The hub registry documents UX/UI as approved council roles but does not establish that they have been installed as separate executable agents.

## Reconciliation note
The current skills directory contains **14 skill folders**: the 2 strategic advisors, CEO Copilot (proposed), specialist skills, Lovable submission controller, Portfolio Task Dispatcher and Task Outcome Controller. This count is a directory inventory, not a count of installed or independently executing agents. UX/UI remain documented design roles unless their installation/runtime is separately evidenced.

## Role assignment rules
1. Assign work by project and task, not by giving every agent access to every project.
2. Reuse canonical skills; do not copy or fork them into PIES.
3. For material decisions, obtain independent capital-allocation and customer/growth reviews where relevant.
4. UX and UI roles review existing product journeys and screens without editing the app.
5. Risk, audit, and quality roles challenge assumptions and evidence; they do not approve their own findings.
6. CEO Copilot consolidates disagreement and recommendations; only the owner decides.


## Portfolio-wide competency and reference controls
All roles and advisory skills assigned to active portfolio projects are governed by the [Portfolio Agent Competency & Reference Currency Standard](../docs/governance/PORTFOLIO_AGENT_COMPETENCY_AND_REFERENCE_STANDARD.md) and its [project coverage matrix](../docs/governance/PORTFOLIO_AGENT_EXAM_AND_REFERENCE_MATRIX.md). These documents define assessment and reporting requirements; they do not activate a runtime or establish that any exam/reference scan has run.


## Mandatory role charter, reference and KPI governance
- Portfolio-wide operating standard: [PORTFOLIO_AGENT_REFERENCE_AND_KPI_OPERATING_SYSTEM.md](../docs/governance/PORTFOLIO_AGENT_REFERENCE_AND_KPI_OPERATING_SYSTEM.md)
- Skill-by-skill Hub charters: [SHARED_SKILL_CHARTERS_REFERENCES_KPIS.md](https://github.com/sobh66665-hash/i-skills-agents-hub-/blob/main/governance/SHARED_SKILL_CHARTERS_REFERENCES_KPIS.md)
- San3a 21-role charters and handoffs: [ROLE_CHARTERS_IO_AND_KPI.md](https://github.com/sobh66665-hash/san3a-platform/blob/main/governance/roles/ROLE_CHARTERS_IO_AND_KPI.md)
- Project-specific charters and source packs are stored in each applicable agent repository under governance/.
- All documented and inactive roles remain in the reference register; performance grading requires actual assigned work and evidence. Weekly reference currency checks remain required even when a role is not assigned work.
