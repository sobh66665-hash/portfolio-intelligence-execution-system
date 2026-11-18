# Implementation Plan — Zero-Spend First

## Phase 0 — Evidence baseline
- Maintain a verified portfolio inventory with evidence, confidence, and checked dates.
- Import known project names only as provisional records.
- Treat Lovable as a read-only metadata source; no tokens or secrets in source control.

## Phase 1 — Local MVP
- Provider-neutral API and database design.
- Entities: Project, Brand, AudienceSegment, Context, RetrievalCue, Concept, CalendarItem, Experiment, Metric, Evidence, Approval, AuditEvent, Recommendation.
- Arabic RTL default and English support.
- CSV/JSON import/export.
- Tests for evidence status, ethical wording, calendar conflicts, priority scoring, and approval gates.

## Phase 2 — Validate the portfolio
- Review each project manually.
- Identify consumer brands vs internal tools, prototypes, duplicates, and inactive projects.
- Never infer a confirmed brand identity from project names alone.

## Phase 3 — Brand strategy
- Complete one strategy record per confirmed brand.
- Map daily-life contexts to audience needs and functional value.
- Generate cue hypotheses and mark them untested.

## Phase 4 — Annual memory calendar
- Distribute brand moments over 12 months.
- Balance seasonal campaigns with always-on daily-life cues.
- Detect overexposure and overlapping campaigns.

## Phase 5 — Measure learning
- Design small ethical no-logo/no-name recall tests.
- Measure unaided recall and correct attribution first.
- Record limitations; avoid causal claims without suitable design.

## Phase 6 — Optional integrations
- Consider read-only project inventory sync, analytics, and storage/auth only after explicit approval.
- No deployment, paid service, outbound communication, campaign launch, or writes to existing projects without separate approval.

## Prioritization
Priority = (Impact × Speed) / (Cost × Risk), with all inputs scored 1–5 and rationale recorded.
