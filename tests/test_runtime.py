from datetime import datetime, timedelta, timezone
import multiprocessing
import pytest
from pies_runtime.runtime import PIESRuntime, PolicyDenied

def order(**kw):
    current = datetime.now(timezone.utc)
    data = {"id":"wo-test","project_id":"pies","repository":"owner/pies",
      "agent_id":"test-agent","profile":"B","task_family":"repo-validation",
      "allowed_paths":["docs/","tests/"],
      "permitted_operations":["read","write_branch","run_tests"],"environment":"branch",
      "max_incremental_cost_usd":0,"starts_at":current.isoformat(),
      "expires_at":(current+timedelta(days=2)).isoformat(),
      "approved_by":"owner","approval_ref":"approval-test"}
    data.update(kw)
    return data

def make_runtime(tmp_path):
    runtime = PIESRuntime(tmp_path/"db.sqlite")
    runtime.register_work_order(order())
    return runtime

def test_enqueue_claim_complete_and_audit_is_append_only(tmp_path):
    runtime = make_runtime(tmp_path)
    task = runtime.enqueue("wo-test","repo-validation",{"check":"docs"},"idem-1",["docs/a.md"],"run_tests")
    assert task["status"] == "queued"
    assert runtime.enqueue("wo-test","repo-validation",{},"idem-1",["docs/a.md"],"run_tests")["duplicate"]
    claimed = runtime.claim("test-agent")
    assert claimed["id"] == task["id"]
    assert claimed["authorized_paths"] == ["docs/a.md"]
    assert claimed["authorized_operation"] == "run_tests"
    assert runtime.complete(task["id"],"test-agent",{"tests":4})["status"] == "succeeded"
    with runtime.db() as conn, pytest.raises(Exception):
        conn.execute("UPDATE audit_events SET outcome='tampered'")

def test_scope_spend_and_secret_payload_denied(tmp_path):
    runtime = make_runtime(tmp_path)
    with pytest.raises(PolicyDenied):
        runtime.enqueue("wo-test","repo-validation",{},"p",["../.env"],"run_tests")
    with pytest.raises(PolicyDenied):
        runtime.enqueue("wo-test","repo-validation",{"nested":{"api_key":"x"}},"s",["docs/a.md"],"run_tests")
    with pytest.raises(PolicyDenied):
        runtime.register_work_order(order(id="paid",max_incremental_cost_usd=1))

def test_agent_and_task_family_bound_to_work_order(tmp_path):
    runtime = make_runtime(tmp_path)
    with pytest.raises(PolicyDenied):
        runtime.enqueue("wo-test","marketing",{},"wrong",["docs/a.md"],"run_tests")
    runtime.enqueue("wo-test","repo-validation",{},"ok",["docs/a.md"],"run_tests")
    assert runtime.claim("another-agent") is None

def test_bounded_retry_dead_letters(tmp_path):
    runtime = make_runtime(tmp_path)
    task = runtime.enqueue("wo-test","repo-validation",{},"fail",["tests/a.py"],"run_tests",max_attempts=1)
    runtime.claim("test-agent")
    assert runtime.fail(task["id"],"test-agent","failure")["status"] == "dead_letter"

def test_schedule_enqueues_due_tasks_only_in_scope(tmp_path):
    runtime = make_runtime(tmp_path)
    runtime.add_schedule("wo-test","hourly",3600,"repo-validation",{"kind":"docs"},["docs/a.md"],"run_tests")
    assert runtime.tick_schedules()["created_count"] == 1
    assert runtime.tick_schedules()["created_count"] == 0
    with pytest.raises(PolicyDenied):
        runtime.add_schedule("wo-test","bad",3600,"repo-validation",{},[],"run_tests")

def test_profile_c_and_production_denied(tmp_path):
    runtime = PIESRuntime(tmp_path/"db.sqlite")
    with pytest.raises(PolicyDenied):
        runtime.register_work_order(order(profile="C"))
    with pytest.raises(PolicyDenied):
        runtime.register_work_order(order(id="prod",environment="production"))

@pytest.mark.parametrize("paths",[[],[""],["../secret"],["/etc/passwd"],["docs/../../.env"],["docs\\\\..\\\\.env"],["docs/file\\\\evil"],["docs//file.md"],["docs/./file.md"]])
def test_invalid_or_empty_paths_are_denied(tmp_path, paths):
    runtime = make_runtime(tmp_path)
    with pytest.raises(PolicyDenied):
        runtime.enqueue("wo-test","repo-validation",{},"bad-"+str(paths),paths,"run_tests")

def test_fail_rejects_expired_lease(tmp_path):
    runtime = make_runtime(tmp_path)
    task = runtime.enqueue("wo-test","repo-validation",{},"expired",["docs/a.md"],"run_tests")
    runtime.claim("test-agent")
    with runtime.db() as conn:
        conn.execute("UPDATE tasks SET lease_expires_at=? WHERE id=?",
                     ((datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat(),task["id"]))
    with pytest.raises(PolicyDenied):
        runtime.fail(task["id"],"test-agent","late failure")

def test_old_database_schema_is_migrated(tmp_path):
    db = tmp_path/"legacy.sqlite"
    legacy = PIESRuntime(db)
    with legacy.db() as conn:
        conn.execute("INSERT INTO work_orders VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
          ("wo","pies","owner/pies","agent","B","family",'["docs/"]','["read"]',
           "branch",0,datetime.now(timezone.utc).isoformat(),
           (datetime.now(timezone.utc)+timedelta(days=1)).isoformat(),"owner","ref","active",
           datetime.now(timezone.utc).isoformat()))
    reopened = PIESRuntime(db)
    with reopened.db() as conn:
        columns = {row["name"] for row in conn.execute("PRAGMA table_info(tasks)")}
    assert "authorized_paths" in columns and "authorized_operation" in columns


def test_enqueue_rejects_non_object_payload(tmp_path):
    runtime = make_runtime(tmp_path)
    with pytest.raises(PolicyDenied, match="payload must be a JSON object"):
        runtime.enqueue("wo-test", "repo-validation", ["not", "an", "object"], "bad-payload", ["docs/a.md"], "read")


def test_schedule_rejects_non_object_payload(tmp_path):
    runtime = make_runtime(tmp_path)
    with pytest.raises(PolicyDenied, match="payload must be a JSON object"):
        runtime.add_schedule("wo-test", "bad-payload", 3600, "repo-validation", "not-an-object", ["docs/a.md"], "read")


def test_expired_work_order_cannot_dispatch_queued_task(tmp_path):
    runtime = make_runtime(tmp_path)
    task = runtime.enqueue("wo-test", "repo-validation", {}, "expired-order", ["docs/a.md"], "read")
    with runtime.db() as conn:
        conn.execute("UPDATE work_orders SET expires_at=? WHERE id=?",
                     ((datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat(), "wo-test"))
    assert runtime.claim("test-agent") is None
    assert runtime.task(task["id"])["status"] == "queued"


def test_cross_project_task_is_only_claimable_by_its_bound_agent(tmp_path):
    runtime = make_runtime(tmp_path)
    other = order(id="wo-other", project_id="other-project", agent_id="other-agent")
    runtime.register_work_order(other)
    task = runtime.enqueue("wo-other", "repo-validation", {}, "other-project-task", ["docs/other.md"], "read")
    assert runtime.claim("test-agent") is None
    claimed = runtime.claim("other-agent")
    assert claimed["id"] == task["id"]
    assert claimed["project_id"] == "other-project"


def test_concurrent_claimers_cannot_claim_the_same_task(tmp_path):
    from concurrent.futures import ThreadPoolExecutor

    runtime = make_runtime(tmp_path)
    task = runtime.enqueue("wo-test", "repo-validation", {}, "one-task-many-claimers",
                           ["docs/a.md"], "read")
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda _: runtime.claim("test-agent"), range(8)))
    claimed = [result for result in results if result is not None]
    assert len(claimed) == 1
    assert claimed[0]["id"] == task["id"]



def _claim_in_process(db_path, agent_id, results):
    results.put(PIESRuntime(db_path).claim(agent_id))


def test_multiprocess_claimers_cannot_claim_the_same_task(tmp_path):
    runtime = make_runtime(tmp_path)
    task = runtime.enqueue("wo-test", "repo-validation", {}, "one-task-many-processes",
                           ["docs/a.md"], "read")
    context = multiprocessing.get_context("spawn")
    results = context.Queue()
    processes = [
        context.Process(target=_claim_in_process, args=(runtime.db_path, "test-agent", results))
        for _ in range(4)
    ]
    for process in processes:
        process.start()
    for process in processes:
        process.join(timeout=15)
        assert process.exitcode == 0
    claimed = [results.get(timeout=5) for _ in processes]
    nonempty = [result for result in claimed if result is not None]
    assert len(nonempty) == 1
    assert nonempty[0]["id"] == task["id"]



def test_idempotency_keys_are_scoped_to_work_order(tmp_path):
    runtime = make_runtime(tmp_path)
    runtime.register_work_order(order(id="wo-other", project_id="other-project", agent_id="other-agent"))
    first = runtime.enqueue("wo-test", "repo-validation", {}, "same-key", ["docs/a.md"], "read")
    second = runtime.enqueue("wo-other", "repo-validation", {}, "same-key", ["docs/a.md"], "read")
    duplicate = runtime.enqueue("wo-test", "repo-validation", {}, "same-key", ["docs/a.md"], "read")
    assert first["id"] != second["id"]
    assert duplicate["id"] == first["id"]
    assert duplicate["duplicate"] is True



def test_legacy_unscoped_idempotency_key_is_preserved_for_same_work_order(tmp_path):
    runtime = make_runtime(tmp_path)
    original = runtime.enqueue("wo-test", "repo-validation", {}, "legacy-key", ["docs/a.md"], "read")
    with runtime.db() as conn:
        conn.execute("UPDATE tasks SET idempotency_key=? WHERE id=?", ("legacy-key", original["id"]))
    duplicate = runtime.enqueue("wo-test", "repo-validation", {}, "legacy-key", ["docs/a.md"], "read")
    assert duplicate["id"] == original["id"]
    assert duplicate["duplicate"] is True
