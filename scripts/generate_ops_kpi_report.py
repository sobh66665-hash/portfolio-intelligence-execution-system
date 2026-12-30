"""Generate an evidence-aware KPI summary from PIES operational work-item records."""
from __future__ import annotations
import argparse, json
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean, median
try:
    from .validate_work_item import validate_work_item
except ImportError:  # Direct script execution from the scripts/ directory.
    from validate_work_item import validate_work_item


def parse_ts(value):
    if not value:
        return None
    try:
        dt=datetime.fromisoformat(value.replace("Z","+00:00"))
        return dt if dt.tzinfo else None
    except (TypeError, ValueError):
        return None


def safe_ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def metric(value, numerator, denominator, unit="ratio", note=None):
    if denominator == 0 or denominator is None:
        return {"status":"NOT_MEASURED","value":None,"numerator":numerator,"denominator":denominator,"unit":unit,"note":note or "No eligible records."}
    return {"status":"MEASURED","value":value,"numerator":numerator,"denominator":denominator,"unit":unit,"note":note}


def build_report(items, as_of):
    accepted=[x for x in items if x.get("status") in {"ACCEPTED","CLOSED"}]
    due=[x for x in items if (parse_ts(x.get("due_at")) and parse_ts(x["due_at"]) <= as_of)]
    on_time=[x for x in due if x.get("status") in {"ACCEPTED","CLOSED"} and parse_ts((x.get("acceptance_record") or {}).get("accepted_at")) and parse_ts((x.get("acceptance_record") or {})["accepted_at"]) <= parse_ts(x["due_at"])]
    reviewed=[x for x in items if x.get("status") in {"ACCEPTED","CLOSED","RETURNED_FOR_CORRECTION","REJECTED"}]
    first_pass=[x for x in accepted if int(x.get("rework_count",0)) == 0]
    required=sum(int(x.get("required_evidence_count",0)) for x in items)
    present=sum(len(x.get("evidence_refs",[])) for x in items)
    handoffs=[x.get("handover",{}) for x in items if parse_ts((x.get("handover") or {}).get("sent_at")) and parse_ts((x.get("handover") or {}).get("acknowledged_at"))]
    latencies=[(parse_ts(h["acknowledged_at"])-parse_ts(h["sent_at"])).total_seconds()/60 for h in handoffs]
    variances=[int(x["actual_minutes"])-int(x["estimate_minutes"]) for x in items if isinstance(x.get("actual_minutes"),int) and isinstance(x.get("estimate_minutes"),int)]
    blockers=[(parse_ts(x["blocker_opened_at"])) for x in items if x.get("status")=="BLOCKED" and parse_ts(x.get("blocker_opened_at"))]
    blocker_ages=[max(0,(as_of-t).total_seconds()/3600) for t in blockers]
    known_costs=[x.get("actual_cost") for x in accepted]
    cost_available=bool(accepted) and all(isinstance(v,(int,float)) and v>=0 for v in known_costs)
    cost_metric=metric(sum(known_costs)/len(accepted) if cost_available else None,
                       sum(known_costs) if cost_available else None,len(accepted) if cost_available else None,
                       "currency/accepted item",None if cost_available else "At least one accepted item lacks evidenced actual_cost.")
    return {
      "as_of":as_of.isoformat(),
      "record_count":len(items),
      "metrics":{
        "on_time_accepted_delivery":metric(safe_ratio(len(on_time),len(due)),len(on_time),len(due)),
        "first_pass_acceptance":metric(safe_ratio(len(first_pass),len(accepted)),len(first_pass),len(accepted)),
        "evidence_completeness":metric(safe_ratio(present,required),present,required),
        "handover_ack_latency_median_minutes":metric(median(latencies) if latencies else None,len(latencies),len(handoffs),"minutes"),
        "rework_rate":metric(safe_ratio(sum(1 for x in reviewed if int(x.get("rework_count",0))>0),len(reviewed)),sum(1 for x in reviewed if int(x.get("rework_count",0))>0),len(reviewed)),
        "timebox_variance_average_minutes":metric(mean(variances) if variances else None,len(variances),len(variances),"minutes"),
        "blocker_age_max_hours":metric(max(blocker_ages) if blocker_ages else None,len(blocker_ages),len(blocker_ages),"hours"),
        "cost_per_accepted_deliverable":cost_metric
      },
      "data_quality_note":"Only committed work-item records are included. Missing telemetry is NOT_MEASURED/UNAVAILABLE, never zero. Validate source records and sample before management use."
    }


def render_markdown(report):
    lines=["# PIES Operational KPI Snapshot", "", f"As of: {report['as_of']}", f"Work-item records: {report['record_count']}", "", "| KPI | Status | Value | Numerator | Denominator | Unit |", "|---|---|---:|---:|---:|---|"]
    for name,data in report["metrics"].items():
        value="—" if data["value"] is None else f"{data['value']:.3f}" if isinstance(data["value"],float) else str(data["value"])
        lines.append(f"| {name} | {data['status']} | {value} | {data['numerator'] if data['numerator'] is not None else '—'} | {data['denominator'] if data['denominator'] is not None else '—'} | {data['unit']} |")
    lines += ["", report["data_quality_note"]]
    return "\n".join(lines)+"\n"


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--input",default="registry/operations/work_items.json")
    parser.add_argument("--output-dir",default="reports/generated")
    parser.add_argument("--as-of",default=None)
    args=parser.parse_args()
    as_of=parse_ts(args.as_of) if args.as_of else datetime.now(timezone.utc)
    if as_of is None:
        raise SystemExit("--as-of must be timezone-aware ISO-8601")
    items=json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not isinstance(items,list):
        raise SystemExit("work_items.json must contain a JSON array")
    for index, item in enumerate(items):
        errors = validate_work_item(item)
        if errors:
            raise SystemExit(f"work_items[{index}] invalid: " + "; ".join(errors))
    report=build_report(items,as_of)
    out=Path(args.output_dir); out.mkdir(parents=True,exist_ok=True)
    (out/"ops-kpi-summary.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (out/"ops-kpi-summary.md").write_text(render_markdown(report),encoding="utf-8")
    print(render_markdown(report))

if __name__=="__main__":
    main()
