import unittest
from datetime import datetime, timezone
from scripts.generate_ops_kpi_report import build_report

ASOF=datetime.fromisoformat("2026-12-30T12:00:00+00:00")

class KpiReportTests(unittest.TestCase):
    def test_empty_register_is_not_measured_not_zero(self):
        report=build_report([],ASOF)
        self.assertEqual(report["record_count"],0)
        self.assertEqual(report["metrics"]["first_pass_acceptance"]["status"],"NOT_MEASURED")
        self.assertIsNone(report["metrics"]["first_pass_acceptance"]["value"])
    def test_computes_on_time_and_first_pass(self):
        item={"status":"ACCEPTED","due_at":"2026-12-30T11:00:00+00:00","acceptance_record":{"accepted_at":"2026-12-30T10:00:00+00:00"},"rework_count":0,"actual_minutes":50,"estimate_minutes":60,"required_evidence_count":1,"evidence_refs":["commit"],"handover":{"sent_at":"2026-12-30T09:00:00+00:00","acknowledged_at":"2026-12-30T09:10:00+00:00"},"actual_cost":20}
        report=build_report([item],ASOF)
        self.assertEqual(report["metrics"]["on_time_accepted_delivery"]["value"],1.0)
        self.assertEqual(report["metrics"]["first_pass_acceptance"]["value"],1.0)
        self.assertEqual(report["metrics"]["handover_ack_latency_median_minutes"]["value"],10.0)
        self.assertEqual(report["metrics"]["cost_per_accepted_deliverable"]["value"],20.0)
    def test_missing_cost_is_unavailable_not_zero(self):
        item={"status":"ACCEPTED","due_at":"2026-12-30T11:00:00+00:00","acceptance_record":{"accepted_at":"2026-12-30T10:00:00+00:00"},"rework_count":0,"actual_minutes":50,"estimate_minutes":60,"required_evidence_count":1,"evidence_refs":["commit"],"handover":{"sent_at":"2026-12-30T09:00:00+00:00","acknowledged_at":"2026-12-30T09:10:00+00:00"}}
        report=build_report([item],ASOF)
        self.assertEqual(report["metrics"]["cost_per_accepted_deliverable"]["status"],"NOT_MEASURED")
        self.assertIn("lacks evidenced",report["metrics"]["cost_per_accepted_deliverable"]["note"])
    def test_counts_blocker_age(self):
        item={"status":"BLOCKED","blocker_opened_at":"2026-12-30T10:00:00+00:00"}
        report=build_report([item],ASOF)
        self.assertEqual(report["metrics"]["blocker_age_max_hours"]["value"],2.0)

if __name__=="__main__":
    unittest.main()
