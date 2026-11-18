# Initial Data Model

- Project(id, name, description, category, audience, geography, lifecycle, status, confidence, source_url, verified_at, duplicate_of, notes)
- Brand(id, project_id, name, promise, functional_benefit, distinctive_assets, audience_need, competitors, differentiation, guardrails)
- AudienceSegment(id, brand_id, description, needs, contexts)
- Context(id, brand_id, situation, time_or_routine, tension, need, evidence_status)
- RetrievalCue(id, brand_id, context_id, cue_type, cue_text, status, experiment_id, evidence_id)
- Concept(id, brand_id, context_id, emotion, benefit, proof, execution, CTA, channel, recall_variant, approval_status)
- CalendarItem(id, brand_id, month, objective, audience, channel, frequency, effort_estimate, cost_estimate, owner, approval_status)
- Experiment(id, brand_id, cue_id, metric, design, sample_size, baseline, control, result, confidence_or_limitations, completed_at)
- Evidence(id, kind, claim, source_url, captured_at, confidence, notes)
- Approval(id, action_type, target_id, scope, status, approver, timestamp, rationale)
- AuditEvent(id, actor, action, target_type, target_id, timestamp, details)
- Recommendation(id, text, impact, speed, cost, risk, rationale, status)

Suggested statuses: needs_validation / hypothesis / testing / supported / inconclusive / rejected.
