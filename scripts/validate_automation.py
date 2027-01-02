#!/usr/bin/env python3
"""Validate PIES automation governance invariants without external dependencies."""
from __future__ import annotations
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors, warnings = [], []

def read_text(relative):
    path = ROOT / relative
    if not path.is_file():
        errors.append(f"required file missing: {relative}")
        return ""
    return path.read_text(encoding="utf-8")

registry = {}
try:
    registry = json.loads((ROOT / "registry/repositories.json").read_text(encoding="utf-8"))
    json.loads((ROOT / "registry/repositories.schema.json").read_text(encoding="utf-8"))
    repos = registry.get("repositories", [])
    names = [item.get("repository_full_name") for item in repos]
    if len(names) != len(set(names)):
        errors.append("repository registry contains duplicate repository_full_name values")
    for item in repos:
        name = item.get("repository_full_name", "<unknown>")
        if item.get("access_mode") != "read_only":
            errors.append(f"{name}: access_mode must remain read_only")
        if item.get("write_authorized") is not False:
            errors.append(f"{name}: write_authorized must remain false")
        if not isinstance(item.get("runtime_connected"), bool):
            errors.append(f"{name}: runtime_connected must be an explicit boolean")
    if not registry.get("last_verified_utc"):
        errors.append("registry last_verified_utc is required")
    print(f"Registry: {len(repos)} repositories inspected; read-only invariants checked.")
except (OSError, json.JSONDecodeError, AttributeError) as exc:
    errors.append(f"registry validation could not run: {exc}")

governance = read_text("docs/GOVERNANCE.md")
architecture = read_text("docs/architecture/TECHNICAL_ARCHITECTURE_v1.0.md")
status = read_text("STATUS.md")
ignore = read_text(".gitignore")
checks = [
 ("governance", governance, ["Profile A", "Profile B", "Profile C", "Profile D", "work-order", "stop, disable, delete"]),
 ("architecture", architecture, ["project data and memory isolated by default", "Cost Ledger", "policy/approval gate", "USD 200/month"]),
 ("status", status, ["Runtime", "not a general PIES project-agent runtime"]),
 (".gitignore", ignore, [".env", ".env.*", "!.env.example"]),
]
for label, content, required in checks:
    for phrase in required:
        if phrase.casefold() not in content.casefold():
            errors.append(f"{label}: required guardrail text missing: {phrase}")

workflow_path = ROOT / ".github/workflows/pies-governance.yml"
if workflow_path.is_file():
    workflow = workflow_path.read_text(encoding="utf-8")
    for forbidden in ["secrets.", "deploy", "publish", "workflow_run"]:
        if forbidden.casefold() in workflow.casefold():
            errors.append(f"workflow contains forbidden operation/reference: {forbidden}")
    if "0 7 * * *" not in workflow:
        errors.append("daily check must remain at 07:00 UTC (10:00 Asia/Riyadh)")
else:
    errors.append("required workflow missing: .github/workflows/pies-governance.yml")

print("Automation governance checks:")
print("- Registry access remains read-only; no executor permission is granted.")
print("- Scheduled job is validation/reporting only; it does not dispatch agents.")
print("- No credentials, external communications, deployments, or paid services are required.")
summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a", encoding="utf-8") as handle:
        handle.write("## PIES automation governance check\n\n")
        handle.write(f"- Repositories checked: {len(registry.get('repositories', []))}\n")
        handle.write("- Scope: read-only validation; no agent dispatch or external side effects\n")
        handle.write(f"- Errors: {len(errors)}\n")
        handle.write(f"- Warnings: {len(warnings)}\n")
        if errors:
            handle.write("\n### Errors\n" + "\n".join(f"- {e}" for e in errors) + "\n")
for warning in warnings: print("WARN:", warning)
for error in errors: print("ERROR:", error)
sys.exit(1 if errors else 0)
