#!/usr/bin/env python3
"""Validate registry/repositories.json (no dependencies). Exit 1 on errors; warnings do not fail."""
import datetime, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "registry", "repositories.json"), encoding="utf-8"))
schema = json.load(open(os.path.join(ROOT, "registry", "repositories.schema.json"), encoding="utf-8"))
item = schema["properties"]["repositories"]["items"]
errors, warnings = [], []

for k in schema["required"]:
    if k not in data:
        errors.append(f"top-level field missing: {k}")
seen = set()
for r in data.get("repositories", []):
    n = r.get("repository_full_name", "?")
    if n in seen: errors.append(f"{n}: duplicate")
    seen.add(n)
    for k in item["required"]:
        if k not in r: errors.append(f"{n}: missing {k}")
    for k, rule in item["properties"].items():
        if k in r:
            if "enum" in rule and r[k] not in rule["enum"]: errors.append(f"{n}: {k}={r[k]!r} not in {rule['enum']}")
            if "const" in rule and r[k] != rule["const"]: errors.append(f"{n}: {k} must be {rule['const']!r}")
    repo = n.split("/")[-1]
    if repo != repo.lower(): warnings.append(f"{n}: name has uppercase letters")
    if repo.endswith("-"): warnings.append(f"{n}: name ends with a hyphen")
    if re.search(r"reference|frozen|rollback", r.get("description", ""), re.I) and "lifecycle_status" not in r:
        warnings.append(f"{n}: description says reference/frozen but lifecycle_status is missing")
    if "lifecycle_status" in r and r["lifecycle_status"] != "active_canonical" and "canonical_location" not in r:
        warnings.append(f"{n}: non-canonical repo without canonical_location")
try:
    age = (datetime.date.today() - datetime.date.fromisoformat(data["last_verified_utc"])).days
    if age > 30: warnings.append(f"registry last verified {age} days ago")
except Exception:
    errors.append("last_verified_utc is not an ISO date")
print(f"{len(data.get('repositories', []))} repositories checked")
for w in warnings: print("WARN ", w)
for e in errors: print("ERROR", e)
sys.exit(1 if errors else 0)
