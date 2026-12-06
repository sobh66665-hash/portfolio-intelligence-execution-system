from datetime import datetime,timedelta,timezone
import pytest
from pies_runtime.runtime import PIESRuntime,PolicyDenied
def order(**kw):
 n=datetime.now(timezone.utc)
 d={"id":"wo-test","project_id":"pies","repository":"owner/pies","agent_id":"test-agent","profile":"B","task_family":"repo-validation","allowed_paths":["docs/","tests/"],"permitted_operations":["read","write_branch","run_tests"],"environment":"branch","max_incremental_cost_usd":0,"starts_at":n.isoformat(),"expires_at":(n+timedelta(days=2)).isoformat(),"approved_by":"owner","approval_ref":"approval-test"}; d.update(kw); return d
def test_enqueue_claim_complete_and_audit_is_append_only(tmp_path):
 r=PIESRuntime(tmp_path/"db.sqlite"); r.register_work_order(order())
 t=r.enqueue("wo-test","repo-validation",{"check":"docs"},"idem-1",["docs/a.md"],"run_tests")
 assert t["status"]=="queued" and r.enqueue("wo-test","repo-validation",{},"idem-1",["docs/a.md"],"run_tests")["duplicate"]
 assert r.claim("test-agent")["id"]==t["id"]; assert r.complete(t["id"],"test-agent",{"tests":4})["status"]=="succeeded"
 with r.db() as c, pytest.raises(Exception): c.execute("UPDATE audit_events SET outcome='tampered'")
def test_scope_spend_and_secret_payload_denied(tmp_path):
 r=PIESRuntime(tmp_path/"db.sqlite"); r.register_work_order(order())
 with pytest.raises(PolicyDenied): r.enqueue("wo-test","repo-validation",{},"p",["../.env"],"run_tests")
 with pytest.raises(PolicyDenied): r.enqueue("wo-test","repo-validation",{"nested":{"api_key":"x"}},"s",["docs/"],"run_tests")
 with pytest.raises(PolicyDenied): r.register_work_order(order(id="paid",max_incremental_cost_usd=1))
def test_agent_and_task_family_bound_to_work_order(tmp_path):
 r=PIESRuntime(tmp_path/"db.sqlite"); r.register_work_order(order())
 with pytest.raises(PolicyDenied): r.enqueue("wo-test","marketing",{},"wrong",["docs/"],"run_tests")
 r.enqueue("wo-test","repo-validation",{},"ok",["docs/"],"run_tests"); assert r.claim("another-agent") is None
def test_bounded_retry_dead_letters(tmp_path):
 r=PIESRuntime(tmp_path/"db.sqlite"); r.register_work_order(order())
 t=r.enqueue("wo-test","repo-validation",{},"fail",["tests/"],"run_tests",max_attempts=1); r.claim("test-agent")
 assert r.fail(t["id"],"test-agent","failure")["status"]=="dead_letter"
def test_schedule_enqueues_due_tasks_only_in_scope(tmp_path):
 r=PIESRuntime(tmp_path/"db.sqlite"); r.register_work_order(order())
 r.add_schedule("wo-test","hourly",3600,"repo-validation",{"kind":"docs"},["docs/"],"run_tests")
 assert r.tick_schedules()["created_count"]==1 and r.tick_schedules()["created_count"]==0
 with pytest.raises(PolicyDenied): r.add_schedule("wo-test","bad",3600,"repo-validation",{},[".env"],"run_tests")
def test_profile_c_and_production_denied(tmp_path):
 r=PIESRuntime(tmp_path/"db.sqlite")
 with pytest.raises(PolicyDenied): r.register_work_order(order(profile="C"))
 with pytest.raises(PolicyDenied): r.register_work_order(order(id="prod",environment="production"))
