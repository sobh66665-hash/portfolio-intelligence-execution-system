# PIES Work Execution, Timebox, Handover & KPI Enforcement

**Purpose:** Make work traceable from assignment through receiver acknowledgement and evidence-based acceptance.
**Coverage:** Loqta Main (70%), San3a (20%), CFO Insights Website (10%). Project-specific scope and approvals remain controlling.

## Mandatory assignment contract
Every work item records Work ID, parent request, project, role, accountable owner, sender, receiver, distinct reviewer, scope-in/out, authority state, risk, dependencies, cost limit, acceptance criteria, evidence references, next owner, status, estimated minutes, maximum minutes, planned start/end, due timestamp and timezone.

All timestamps must be timezone-aware ISO-8601. The maximum timebox cannot be below the estimate. At the stop point, the owner records actual effort, variance, evidence, blocker and a re-sequencing recommendation. Do not silently extend a timebox.

## Handover
The sender remains accountable until the named receiver acknowledges or returns the packet with an exact reason. The handover records sent time, receipt state, acknowledged-by identity and timestamp. ACCEPTED/CLOSED requires receiver acknowledgement, actual minutes, evidence and an acceptance record. The executor cannot accept their own work.

## Lifecycle
RECEIVED → VALIDATING → READY → IN_PROGRESS → SUBMITTED → UNDER_REVIEW → ACCEPTED → CLOSED.
Exceptions: BLOCKED, RETURNED_FOR_CORRECTION, REJECTED, UNAVAILABLE. Submission is not acceptance.

## KPI contract
Every KPI record requires name, formula, numerator, denominator, population, period, exclusions, source, owner, cadence, target rationale and data-quality grade. Grades: VERIFIED, PARTIAL, ESTIMATED, UNAVAILABLE, NOT_INSTRUMENTED. UNAVAILABLE/NOT_INSTRUMENTED require a limitation; neither is reported as zero. Baselines precede numeric targets.

Common measures: on-time accepted delivery, first-pass acceptance, evidence completeness, handover acknowledgement latency, rework rate, timebox variance, blocker age, cost per accepted deliverable, duplicate-work rate and role-specific business outcomes.

## Operational status honesty
The validator checks packet completeness; it does not create assignments, persist locks, dispatch agents, independently authenticate a reviewer, measure actual elapsed time, or prove business execution. Those require a connected runtime and attributable evidence. The CI check is a contract test only.

## Implementation
Run:
`python -m unittest tests.test_work_item_validation -v`

The validator is deliberately fail-closed for accepted/closed packets. Store actual work packets in a governed register only after privacy, access and retention controls are established.
