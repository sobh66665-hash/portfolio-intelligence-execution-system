#!/usr/bin/env python3
"""Check repository visibility using unauthenticated GitHub REST requests only."""
from __future__ import annotations
import json, time, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API = "https://api.github.com/repos/"

def fetch_visibility(full_name: str) -> str:
    request = urllib.request.Request(API + full_name, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "PIES-anonymous-visibility-check",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    try:
        with urllib.request.urlopen(request, timeout=12) as response:
            payload = json.loads(response.read().decode("utf-8"))
            return "private" if payload.get("private") is True else "public"
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return "not_publicly_reachable"
        if exc.code in (403, 429):
            raise RuntimeError(f"GitHub anonymous API rate/permission limit for {full_name}: HTTP {exc.code}") from exc
        raise RuntimeError(f"GitHub anonymous lookup failed for {full_name}: HTTP {exc.code}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error checking {full_name}: {exc.reason}") from exc

def check_registry() -> list[str]:
    registry = json.loads((ROOT / "registry/repositories.json").read_text(encoding="utf-8"))
    mismatches = []
    for item in registry.get("repositories", []):
        name, expected = item["repository_full_name"], item["visibility"]
        actual = fetch_visibility(name)
        print(f"{name}: expected={expected}, anonymous={actual}")
        if expected == "public" and actual != "public":
            mismatches.append(f"{name}: registry says public, anonymous result is {actual}")
        elif expected == "private" and actual == "public":
            mismatches.append(f"{name}: registry says private, anonymous result is public")
        time.sleep(0.15)
    return mismatches

if __name__ == "__main__":
    issues = check_registry()
    if issues:
        raise SystemExit("\n".join(issues))
    print("Anonymous visibility matches registry declarations.")
