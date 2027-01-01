from datetime import datetime, timedelta, timezone
from pathlib import Path
import pytest

from pies_runtime.runtime import PIESRuntime, PolicyDenied
from pies_runtime.worker import LocalWorker, audit_authorized_files


def make_runtime(tmp_path, permitted_operations=("read",)):
    runtime = PIESRuntime(tmp_path / "runtime.sqlite3")
    now = datetime.now(timezone.utc)
    runtime.register_work_order({
        "id": "wo-worker", "project_id": "pilot", "repository": "owner/repo",
        "agent_id": "docs-auditor", "profile": "B", "task_family": "repo-validation",
        "allowed_paths": ["docs/"], "permitted_operations": list(permitted_operations),
        "environment": "sandbox", "max_incremental_cost_usd": 0,
        "starts_at": now.isoformat(),
        "expires_at": (now + timedelta(hours=2)).isoformat(),
        "approved_by": "local-pilot", "approval_ref": "unverified-local-pilot"
    })
    return runtime


def test_worker_claims_executes_and_completes_read_only_task(tmp_path):
    root = tmp_path / "repo"
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
    runtime = make_runtime(tmp_path)
    task = runtime.enqueue("wo-worker", "repo-validation",
        {"checks": ["docs/guide.md"]}, "worker-1", ["docs/guide.md"], "read", max_attempts=1)
    worker = LocalWorker(runtime, "docs-auditor", root)
    output = worker.run_once()
    assert output["status"] == "succeeded"
    assert output["result"]["files_checked"] == ["docs/guide.md"]
    assert output["result"]["read_only"] is True
    assert runtime.task(task["id"])["status"] == "succeeded"
    assert worker.run_once()["status"] == "idle"


def test_worker_rejects_payload_path_outside_authorized_task_paths(tmp_path):
    root = tmp_path / "repo"
    (root / "docs").mkdir(parents=True)
    (root / "private.txt").write_text("private", encoding="utf-8")
    runtime = make_runtime(tmp_path)
    runtime.enqueue("wo-worker", "repo-validation",
        {"checks": ["private.txt"]}, "docs-auditor", ["docs/guide.md"], "read", max_attempts=1)
    worker = LocalWorker(runtime, "docs-auditor", root)
    output = worker.run_once()
    assert output["status"] == "dead_letter"
    assert "outside the task authorization" in output["error"]


def test_worker_rejects_path_traversal_even_if_payload_is_tampered(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    task = {"agent_id": "docs-auditor", "task_family": "repo-validation",
            "authorized_paths": ["docs/../secret.txt"],
            "payload": {"checks": ["docs/../secret.txt"]}}
    with pytest.raises(PolicyDenied):
        audit_authorized_files(task, root)


def test_read_only_worker_refuses_non_read_authorized_operation(tmp_path):
    root = tmp_path / "repo"
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "guide.md").write_text("# Guide\\n", encoding="utf-8")
    runtime = make_runtime(tmp_path, permitted_operations=("read", "run_tests"))
    task = runtime.enqueue("wo-worker", "repo-validation",
        {"checks": ["docs/guide.md"]}, "worker-write-op", ["docs/guide.md"], "run_tests", max_attempts=1)
    worker = LocalWorker(runtime, "docs-auditor", root)
    output = worker.run_once()
    assert output["status"] == "dead_letter"
    assert "read-only worker refuses" in output["error"]
    assert runtime.task(task["id"])["status"] == "dead_letter"



def test_worker_rejects_symlink_that_escapes_project_root(tmp_path):
    root = tmp_path / "repo"
    outside = tmp_path / "outside"
    (root / "docs").mkdir(parents=True)
    outside.mkdir()
    (outside / "private.txt").write_text("private", encoding="utf-8")
    (root / "docs" / "linked").symlink_to(outside, target_is_directory=True)
    task = {"agent_id": "docs-auditor", "task_family": "repo-validation",
            "authorized_paths": ["docs/linked/private.txt"],
            "payload": {"checks": ["docs/linked/private.txt"]}}
    with pytest.raises(PolicyDenied, match="resolved path escapes project root"):
        audit_authorized_files(task, root)

def test_scheduled_read_only_work_item_runs_end_to_end(tmp_path):
    root = tmp_path / "repo"
    (root / "docs").mkdir(parents=True)
    (root / "docs" / "guide.md").write_text("# Guide\\n", encoding="utf-8")
    runtime = make_runtime(tmp_path)

    runtime.add_schedule(
        "wo-worker",
        "daily-docs-audit",
        3600,
        "repo-validation",
        {"checks": ["docs/guide.md"]},
        ["docs/guide.md"],
        "read",
    )
    tick = runtime.tick_schedules()
    assert tick["created_count"] == 1

    worker = LocalWorker(runtime, "docs-auditor", root)
    output = worker.run_once()

    assert output["status"] == "succeeded"
    assert output["result"]["files_checked"] == ["docs/guide.md"]
    assert output["result"]["read_only"] is True
    assert output["result"]["external_calls"] == 0
    stored = runtime.task(output["task_id"])
    assert stored["status"] == "succeeded"
    assert stored["result"]["files_checked"] == ["docs/guide.md"]
    events = runtime.audit(limit=20)
    assert any(event["event_type"] == "task.completed" and event["task_id"] == output["task_id"] for event in events)
