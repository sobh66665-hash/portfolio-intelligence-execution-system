#!/usr/bin/env python3
"""Generate a deterministic, read-only portfolio health snapshot from local PIES records."""
from __future__ import annotations
import csv, datetime as dt, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def build_report(as_of: dt.date | None = None) -> dict:
    as_of = as_of or dt.datetime.now(dt.timezone.utc).date()
    registry = json.loads((ROOT / "registry/repositories.json").read_text(encoding="utf-8"))
    repos = registry.get("repositories", [])
    verified = dt.date.fromisoformat(registry["last_verified_utc"])
    age = (as_of - verified).days
    missing_lifecycle = [r["repository_full_name"] for r in repos if not r.get("lifecycle_status")]
    unknown_visibility = [r["repository_full_name"] for r in repos if r.get("visibility") not in {"public", "private"}]
    costs_path = ROOT / "costs/cost_ledger.csv"
    with costs_path.open(newline="", encoding="utf-8") as f:
        costs = list(csv.DictReader(f))
    unfilled_costs = [r.get("item", "unnamed") for r in costs if r.get("status") == "TO_FILL" or not r.get("amount_usd")]
    checks = {
        "registry_freshness": {"status": "PASS" if 0 <= age <= 30 else "WARN", "detail": f"last verified {age} days ago"},
        "lifecycle_coverage": {"status": "PASS" if not missing_lifecycle else "WARN", "detail": f"{len(missing_lifecycle)} records missing lifecycle_status", "items": missing_lifecycle},
        "visibility_metadata": {"status": "PASS" if not unknown_visibility else "WARN", "detail": f"{len(unknown_visibility)} records have unknown/invalid visibility", "items": unknown_visibility},
        "cost_completeness": {"status": "PASS" if not unfilled_costs else "NOT_MEASURED", "detail": f"{len(unfilled_costs)} cost rows remain unfilled; blank is not zero", "items": unfilled_costs},
    }
    overall = "WARN" if any(v["status"] == "WARN" for v in checks.values()) else ("NOT_MEASURED" if any(v["status"] == "NOT_MEASURED" for v in checks.values()) else "PASS")
    return {"generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "as_of_date": as_of.isoformat(), "overall_status": overall, "repository_count": len(repos), "checks": checks, "limitations": ["This report reads repository-local records only; it does not call GitHub APIs or prove anonymous reachability.", "A passing report is not an independent review, runtime/agent execution proof, or approval.", "Unfilled costs are unknown, never treated as zero."]}

def render_markdown(report: dict) -> str:
    lines = ["# Weekly PIES Portfolio Health", "", f"- Generated (UTC): {report['generated_at_utc']}", f"- Overall: **{report['overall_status']}**", f"- Registered repositories: {report['repository_count']}", "", "| Check | Status | Detail |", "|---|---|---|"]
    for name, item in report["checks"].items():
        lines.append(f"| {name} | {item['status']} | {item['detail']} |")
    lines += ["", "## Limitations"] + [f"- {x}" for x in report["limitations"]]
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    report = build_report()
    out = ROOT / "reports/generated"
    out.mkdir(parents=True, exist_ok=True)
    (out / "weekly-portfolio-health.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (out / "weekly-portfolio-health.md").write_text(render_markdown(report), encoding="utf-8")
    print(render_markdown(report))
