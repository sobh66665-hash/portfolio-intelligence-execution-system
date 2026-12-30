"""Fail-closed validation for PIES work-item, timebox, handover and KPI packets."""
from __future__ import annotations
from datetime import datetime
from typing import Any

REQUIRED = (
    "work_id", "project", "role_id", "owner", "sender", "receiver", "reviewer",
    "scope_in", "scope_out", "authority_state", "status", "estimate_minutes",
    "max_minutes", "planned_start", "planned_end", "due_at", "next_owner",
    "acceptance_criteria", "evidence_refs", "kpis", "handover",
)
VALID_STATUS = {
    "RECEIVED", "VALIDATING", "READY", "IN_PROGRESS", "SUBMITTED",
    "UNDER_REVIEW", "ACCEPTED", "CLOSED", "BLOCKED",
    "RETURNED_FOR_CORRECTION", "REJECTED", "UNAVAILABLE",
}
TERMINAL_ACCEPTED = {"ACCEPTED", "CLOSED"}


def _timestamp(value: Any, field: str, errors: list[str]) -> datetime | None:
    if not isinstance(value, str):
        errors.append(f"{field}: timezone-aware ISO-8601 timestamp required")
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{field}: invalid ISO-8601 timestamp")
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        errors.append(f"{field}: timezone offset required")
        return None
    return parsed


def validate_work_item(item: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in REQUIRED:
        if field not in item or item[field] is None or item[field] == "":
            errors.append(f"missing required field: {field}")
    if errors:
        return errors

    if item["status"] not in VALID_STATUS:
        errors.append("status: unsupported lifecycle state")
    for field in ("scope_in", "scope_out", "acceptance_criteria", "evidence_refs", "kpis"):
        if not isinstance(item[field], list):
            errors.append(f"{field}: must be a list")
    if errors:
        return errors

    estimate, maximum = item["estimate_minutes"], item["max_minutes"]
    if not isinstance(estimate, int) or estimate <= 0:
        errors.append("estimate_minutes: positive integer required")
    if not isinstance(maximum, int) or maximum <= 0:
        errors.append("max_minutes: positive integer required")
    if isinstance(estimate, int) and isinstance(maximum, int) and maximum < estimate:
        errors.append("max_minutes: cannot be below estimate_minutes")

    start = _timestamp(item["planned_start"], "planned_start", errors)
    end = _timestamp(item["planned_end"], "planned_end", errors)
    due = _timestamp(item["due_at"], "due_at", errors)
    if start and end and end <= start:
        errors.append("planned_end: must be after planned_start")
    if end and due and due < end:
        errors.append("due_at: cannot precede planned_end")

    if not item["owner"] or not item["receiver"] or not item["next_owner"]:
        errors.append("owner, receiver and next_owner must be non-empty")
    if item["reviewer"] == item["owner"]:
        errors.append("reviewer: executor/owner cannot review own work")

    handover = item["handover"]
    if not isinstance(handover, dict):
        errors.append("handover: object required")
        handover = {}
    else:
        for field in ("sent_at", "receipt_status", "acknowledged_by", "acknowledged_at", "return_reason"):
            if field not in handover:
                errors.append(f"handover: missing {field}")
        if handover.get("receipt_status") not in {"PENDING", "ACKNOWLEDGED", "RETURNED"}:
            errors.append("handover.receipt_status: must be PENDING, ACKNOWLEDGED or RETURNED")
        if handover.get("receipt_status") == "ACKNOWLEDGED":
            if handover.get("acknowledged_by") != item["receiver"]:
                errors.append("handover: acknowledgement must come from named receiver")
            _timestamp(handover.get("acknowledged_at"), "handover.acknowledged_at", errors)
        if handover.get("receipt_status") == "RETURNED" and not handover.get("return_reason"):
            errors.append("handover: returned packet requires exact return_reason")
        _timestamp(handover.get("sent_at"), "handover.sent_at", errors)

    for index, kpi in enumerate(item["kpis"]):
        if not isinstance(kpi, dict):
            errors.append(f"kpis[{index}]: object required")
            continue
        for field in ("name", "formula", "numerator", "denominator", "population", "period",
                      "exclusions", "source", "owner", "cadence", "target_rationale", "data_quality"):
            if field not in kpi or kpi[field] in (None, ""):
                errors.append(f"kpis[{index}]: missing {field}")
        if kpi.get("data_quality") not in {"VERIFIED", "PARTIAL", "ESTIMATED", "UNAVAILABLE", "NOT_INSTRUMENTED"}:
            errors.append(f"kpis[{index}]: invalid data_quality")
        if kpi.get("data_quality") in {"UNAVAILABLE", "NOT_INSTRUMENTED"} and not kpi.get("limitation"):
            errors.append(f"kpis[{index}]: limitation required when value unavailable or not instrumented")

    if item["status"] in TERMINAL_ACCEPTED:
        if not isinstance(item.get("actual_minutes"), int) or item["actual_minutes"] < 0:
            errors.append("actual_minutes: required for ACCEPTED/CLOSED")
        if not item["evidence_refs"]:
            errors.append("evidence_refs: at least one evidence reference required for ACCEPTED/CLOSED")
        if handover.get("receipt_status") != "ACKNOWLEDGED":
            errors.append("handover: ACCEPTED/CLOSED requires receiver acknowledgement")
        if not item.get("acceptance_record"):
            errors.append("acceptance_record: required for ACCEPTED/CLOSED")
        elif item["acceptance_record"].get("accepted_by") in {item["owner"], item["reviewer"]}:
            # Reviewer and executor must be separate; acceptance actor may be reviewer only if separate.
            if item["acceptance_record"].get("accepted_by") == item["owner"]:
                errors.append("acceptance_record: owner cannot accept own work")
    return errors
