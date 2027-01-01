import unittest
from scripts.virtual_reviewer import classify_path, evaluate, find_secret_marker

class VirtualReviewerTests(unittest.TestCase):
    def test_documentation_is_low_risk(self):
        self.assertEqual(classify_path("docs/architecture/runtime.md"), "LOW")
    def test_application_code_is_medium_risk(self):
        self.assertEqual(classify_path("src/router.tsx"), "MEDIUM")
    def test_migrations_and_workflows_are_high_risk(self):
        self.assertEqual(classify_path("supabase/migrations/0001.sql"), "HIGH")
        self.assertEqual(classify_path(".github/workflows/release.yml"), "HIGH")
    def test_known_secret_markers_are_detected(self):
        self.assertTrue(find_secret_marker("token=gh" + "p_" + "A" * 36))
        self.assertTrue(find_secret_marker("-" * 5 + "BEGIN " + "PRIVATE KEY" + "-" * 5))
    def test_pending_checks_are_not_failures(self):
        pr = {"body": "## Summary\nchange\n## Validation\nunit tests\n## Risks\nnone"}
        report = evaluate(pr, [{"filename": "docs/plan.md", "patch": "+safe"}], [{"name": "build", "status": "in_progress"}])
        self.assertIn("INFO", report)
        self.assertNotIn("Risk classification: HIGH", report)

    def test_failed_completed_check_is_high_risk(self):
        pr = {"body": "## Summary\nchange\n## Validation\nunit tests\n## Risks\nnone"}
        report = evaluate(pr, [{"filename": "docs/plan.md", "patch": "+safe"}], [{"name": "build", "status": "completed", "conclusion": "failure"}])
        self.assertIn("Risk classification: HIGH", report)

    def test_report_is_comment_only(self):
        pr = {"body": "## Summary\nchange\n## Validation\nunit tests\n## Risks\nnone"}
        report = evaluate(pr, [{"filename": "docs/plan.md", "patch": "+safe"}], [])
        self.assertIn("COMMENT ONLY; NOT AN APPROVAL", report)
        self.assertIn("does not replace", report)
        self.assertNotIn("APPROVED", report)

if __name__ == "__main__":
    unittest.main()
