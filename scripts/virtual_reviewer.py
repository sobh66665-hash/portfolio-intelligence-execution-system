"""Non-approving GitHub PR evidence and policy reviewer."""
from __future__ import annotations
import json, os, re, sys, urllib.error, urllib.request

API = "https://api.github.com"
HIGH_RISK = re.compile(r"(^|/)(\.github/workflows/|.*migrations?/|.*secrets?/|.*deploy|.*infra|.*auth|.*payment|.*billing|.*permission)", re.I)
SOURCE_CODE = re.compile(r"\.(py|js|jsx|ts|tsx|sql|sh|yml|yaml|json)$", re.I)
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b"),
]

def classify_path(path: str) -> str:
    normalized = path.replace("\\", "/")
    if normalized.startswith("./"):
        normalized = normalized[2:]
    if HIGH_RISK.search(normalized): return "HIGH"
    if SOURCE_CODE.search(normalized): return "MEDIUM"
    return "LOW"

def find_secret_marker(patch: str) -> bool:
    return any(pattern.search(patch or "") for pattern in SECRET_PATTERNS)

def api_request(token: str, path: str, method: str = "GET", payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(API + path, data=data, method=method, headers={
        "Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28", "Content-Type": "application/json",
        "User-Agent": "PIES-Virtual-Reviewer",
    })
    with urllib.request.urlopen(request, timeout=15) as response:
        raw = response.read()
        return json.loads(raw.decode("utf-8")) if raw else {}

def evaluate(pr: dict, files: list[dict], checks: list[dict]) -> str:
    findings, risk = [], "LOW"
    for item in files:
        path = item.get("filename", "")
        level = classify_path(path)
        if level == "HIGH":
            risk = "HIGH"
            findings.append(f"- HIGH — sensitive path: {path}; explicit human review required.")
        elif level == "MEDIUM" and risk != "HIGH":
            risk = "MEDIUM"
        if find_secret_marker(item.get("patch", "")):
            risk = "HIGH"
            findings.append(f"- HIGH — possible secret marker in {path}; inspect securely; no value reproduced.")
    body = pr.get("body") or ""
    required = {
        "Summary": r"^#+\s+.*summary",
        "Validation": r"^#+\s+.*(validation|tests?)",
        "Risks": r"^#+\s+.*(risk|safety|controls)",
    }
    missing = [label for label, pattern in required.items() if not re.search(pattern, body, re.I | re.M)]
    if missing:
        findings.append("- MEDIUM — PR description missing section(s): " + ", ".join(missing) + ".")
    bad_checks = [c for c in checks if c.get("status") == "completed"
                  and c.get("conclusion") not in {"success", "neutral", "skipped"}]
    pending_checks = [c for c in checks if c.get("status") != "completed"]
    if bad_checks:
        names = ", ".join(f"{c.get('name')}={c.get('conclusion') or c.get('status')}" for c in bad_checks)
        findings.append(f"- HIGH — completed checks failing: {names}.")
        risk = "HIGH"
    if pending_checks:
        names = ", ".join(c.get("name", "unnamed") for c in pending_checks)
        findings.append(f"- INFO — checks still running at review time: {names}; their final result must be rechecked.")
    if not findings:
        findings.append("- No deterministic policy/evidence issue detected. This is not proof of correctness.")
    return "\n".join([
        "## AUTOMATED REVIEW — COMMENT ONLY; NOT AN APPROVAL", "",
        f"Risk classification: {risk}", f"Files inspected: {len(files)}",
        f"Check runs inspected: {len(checks)}", "", "### Findings", *findings, "",
        "### Review boundary",
        "- Checks PR metadata, changed-path risk, selected secret markers, and check status only.",
        "- Does not establish business correctness, application behavior, or runtime execution.",
        "- Never approves, requests changes, merges, or changes permissions.",
        "- This does not replace a genuinely independent human reviewer.",
        "- High-risk paths require genuine human review.",
    ])

def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    event_path = os.environ.get("GITHUB_EVENT_PATH", "")
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not token or not re.fullmatch(r"[^/]+/[^/]+", repository) or not event_path:
        print("Missing required GitHub Actions context.", file=sys.stderr); return 2
    with open(event_path, encoding="utf-8") as handle: event = json.load(handle)
    pr = event.get("pull_request") or {}
    number = pr.get("number")
    if not number or not pr.get("head", {}).get("sha"):
        print("No pull-request head found; reviewer did not run.", file=sys.stderr); return 2
    prefix = f"/repos/{repository}/pulls/{number}"
    files = api_request(token, prefix + "/files?per_page=100")
    checks = api_request(token, f"/repos/{repository}/commits/{pr['head']['sha']}/check-runs?per_page=100").get("check_runs", [])
    report = evaluate(pr, files, checks)
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as handle: handle.write(report + "\n")
    try:
        api_request(token, prefix + "/reviews", "POST",
                    {"body": report, "event": "COMMENT", "commit_id": pr["head"]["sha"]})
        print("Posted a non-approving automated COMMENT review.")
    except urllib.error.HTTPError as error:
        print(f"Could not post PR comment (HTTP {error.code}); report remains in job summary.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
