"""Local, read-only worker adapter for explicitly scoped PIES tasks.

This pilot executes deterministic repository checks only. It has no LLM,
network, GitHub-write, shell, or arbitrary-tool capability.
"""
from pathlib import Path
from .runtime import PolicyDenied


def _validate_relative_path(value):
    if not isinstance(value, str) or not value or "\\" in value or value.startswith("/"):
        raise PolicyDenied("authorized paths must be non-empty relative POSIX paths")
    parts = value.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise PolicyDenied("path traversal or non-canonical path is not authorized")
    return value


def audit_authorized_files(task, project_root):
    root = Path(project_root).resolve()
    raw_authorized = task.get("authorized_paths") or []
    if not isinstance(raw_authorized, list):
        raise PolicyDenied("authorized_paths must be a list")
    authorized = {_validate_relative_path(item) for item in raw_authorized}
    requested = task.get("payload", {}).get("checks", list(authorized))
    if not isinstance(requested, list) or not requested:
        raise PolicyDenied("payload.checks must be a non-empty list")
    if any(not isinstance(item, str) or item not in authorized for item in requested):
        raise PolicyDenied("worker requested a path outside the task authorization")

    checked, missing, empty = [], [], []
    for relative in requested:
        _validate_relative_path(relative)
        candidate = (root / relative).resolve()
        try:
            candidate.relative_to(root)
        except ValueError as exc:
            raise PolicyDenied("resolved path escapes project root") from exc
        if not candidate.is_file():
            missing.append(relative)
            continue
        checked.append(relative)
        if candidate.stat().st_size == 0:
            empty.append(relative)
    return {
        "agent_id": task["agent_id"],
        "task_family": task["task_family"],
        "files_checked": checked,
        "missing_files": missing,
        "empty_files": empty,
        "read_only": True,
        "external_calls": 0,
    }


class LocalWorker:
    """Claims one task for one fixed agent identity and executes allow-listed handlers."""

    def __init__(self, runtime, agent_id, project_root, handlers=None):
        self.runtime = runtime
        self.agent_id = agent_id
        self.project_root = Path(project_root).resolve()
        self.handlers = {"repo-validation": audit_authorized_files} if handlers is None else handlers

    def run_once(self):
        task = self.runtime.claim(self.agent_id)
        if task is None:
            return {"status": "idle", "agent_id": self.agent_id}
        if task["agent_id"] != self.agent_id:
            self.runtime.fail(task["id"], self.agent_id, "agent identity mismatch")
            return {"status": "denied", "task_id": task["id"]}
        if task.get("authorized_operation") != "read":
            failed = self.runtime.fail(task["id"], self.agent_id, "read-only worker refuses non-read operation")
            return {"status": failed["status"], "task_id": task["id"], "error": "read-only worker refuses non-read operation"}
        handler = self.handlers.get(task["task_family"])
        if handler is None:
            result = self.runtime.fail(task["id"], self.agent_id, "no handler for task family")
            return {"status": result["status"], "task_id": task["id"]}
        try:
            output = handler(task, self.project_root)
            completed = self.runtime.complete(task["id"], self.agent_id, output)
            return {"status": completed["status"], "task_id": task["id"], "result": output}
        except Exception as exc:
            failed = self.runtime.fail(task["id"], self.agent_id, str(exc))
            return {"status": failed["status"], "task_id": task["id"], "error": str(exc)}
