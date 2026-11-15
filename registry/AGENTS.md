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
| CEO Copilot / Chief of Staff | Evidence synthesis, portfolio priorities, action tracking, challenge | PIES coordination design | Advisory; no self-approval |
| Buffett-style advisor | Capital allocation, cash flow, downside, margin of safety, opportunity cost | `skills/warren-buffett-advisor/SKILL.md` | Simulated perspective |
| Bezos-style advisor | Customer value, long-term growth, operating scale, reversible experiments | `skills/jeff-bezos-advisor/SKILL.md` | Simulated perspective |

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

## Approved design roles
| Role | Mandate | Mode |
|---|---|---|
| UX Designer | User journeys, interaction patterns, wireframes, usability review | Read-only recommendations |
| UI Designer | Screens, visual system, responsive behavior, RTL/LTR review | Read-only recommendations |

The hub registry documents UX/UI as approved council roles but does not establish that they have been installed as separate executable agents.

## Reconciliation note
The current hub's default-branch tree contains **9 canonical SKILL.md definitions**: two simulated strategic-advisor skills and seven specialist skills. UX/UI are separately documented design roles. A prior portfolio instruction referred to ten approved GitHub agents; this count is not yet reconciled against the hub's canonical skill files. PIES will not invent or duplicate a tenth agent. Keep it as a registry exception until the owner confirms the intended source.

## Role assignment rules
1. Assign work by project and task, not by giving every agent access to every project.
2. Reuse canonical skills; do not copy or fork them into PIES.
3. For material decisions, obtain independent capital-allocation and customer/growth reviews where relevant.
4. UX and UI roles review existing product journeys and screens without editing the app.
5. Risk, audit, and quality roles challenge assumptions and evidence; they do not approve their own findings.
6. CEO Copilot consolidates disagreement and recommendations; only the owner decides.
