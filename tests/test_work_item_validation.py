import unittest
from scripts.validate_work_item import validate_work_item

def valid_item():
    return {
        "work_id":"PIES-2026-0001","project":"Loqta Main","role_id":"growth",
        "owner":"executor-role","sender":"coo","receiver":"results-monitor",
        "reviewer":"independent-reviewer","scope_in":["review SOP"],"scope_out":["send campaigns"],
        "authority_state":"PLANNING_ONLY","status":"ACCEPTED","estimate_minutes":60,"max_minutes":90,
        "planned_start":"2026-12-31T09:00:00+03:00","planned_end":"2026-12-31T10:00:00+03:00",
        "due_at":"2026-12-31T11:00:00+03:00","next_owner":"coo",
        "acceptance_criteria":["SOP exists","tests pass"],"evidence_refs":["https://github.com/example/repo/commit/abc"],
        "actual_minutes":55,"acceptance_record":{"accepted_by":"independent-reviewer","accepted_at":"2026-12-31T10:15:00+03:00"},
        "handover":{"sent_at":"2026-12-31T10:05:00+03:00","receipt_status":"ACKNOWLEDGED","acknowledged_by":"results-monitor","acknowledged_at":"2026-12-31T10:10:00+03:00","return_reason":""},
        "kpis":[{"name":"evidence completeness","formula":"evidence present / required evidence","numerator":"2","denominator":"2","population":"this work item","period":"2026-12-31","exclusions":"none","source":"handover packet","owner":"results-monitor","cadence":"per handoff","target_rationale":"baseline control","data_quality":"VERIFIED"}]
    }

class WorkItemValidationTests(unittest.TestCase):
    def test_accepts_complete_packet(self):
        self.assertEqual(validate_work_item(valid_item()), [])
    def test_rejects_missing_handover_ack_on_close(self):
        item=valid_item(); item["handover"]["receipt_status"]="PENDING"
        self.assertTrue(any("requires receiver acknowledgement" in e for e in validate_work_item(item)))
    def test_rejects_self_review(self):
        item=valid_item(); item["reviewer"]=item["owner"]
        self.assertTrue(any("cannot review own work" in e for e in validate_work_item(item)))
    def test_rejects_naive_timestamp(self):
        item=valid_item(); item["planned_start"]="2026-12-31T09:00:00"
        self.assertTrue(any("timezone offset required" in e for e in validate_work_item(item)))
    def test_rejects_max_below_estimate(self):
        item=valid_item(); item["max_minutes"]=30
        self.assertTrue(any("cannot be below estimate" in e for e in validate_work_item(item)))
    def test_requires_kpi_limitation_if_not_instrumented(self):
        item=valid_item(); item["kpis"][0]["data_quality"]="NOT_INSTRUMENTED"
        self.assertTrue(any("limitation required" in e for e in validate_work_item(item)))
    def test_rejects_owner_accepting_own_work(self):
        item=valid_item(); item["acceptance_record"]["accepted_by"]=item["owner"]
        self.assertTrue(any("owner cannot accept own work" in e for e in validate_work_item(item)))
    def test_requires_evidence_for_accepted(self):
        item=valid_item(); item["evidence_refs"]=[]
        self.assertTrue(any("at least one evidence reference" in e for e in validate_work_item(item)))

if __name__ == "__main__":
    unittest.main()
