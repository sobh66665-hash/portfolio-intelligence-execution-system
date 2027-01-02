import datetime as dt
import unittest
from unittest.mock import patch
from scripts.weekly_portfolio_health import build_report, render_markdown

class WeeklyPortfolioHealthTests(unittest.TestCase):
    def test_report_distinguishes_unknown_costs_from_zero(self):
        with patch("scripts.weekly_portfolio_health.ROOT") as root:
            root.__truediv__.side_effect = lambda p: {
                "registry/repositories.json": FakePath('{"last_verified_utc":"2027-01-01","repositories":[{"repository_full_name":"a/b","visibility":"public","lifecycle_status":"active_canonical"}]}'),
                "costs/cost_ledger.csv": FakePath("item,amount_usd,status\nHosting,,TO_FILL\n")
            }[p]
            report = build_report(dt.date(2027, 1, 2))
        self.assertEqual(report["checks"]["cost_completeness"]["status"], "NOT_MEASURED")
        self.assertIn("blank is not zero", report["checks"]["cost_completeness"]["detail"])

    def test_stale_registry_warns_and_anonymous_check_is_explicitly_limited(self):
        with patch("scripts.weekly_portfolio_health.ROOT") as root:
            root.__truediv__.side_effect = lambda p: {
                "registry/repositories.json": FakePath('{"last_verified_utc":"2026-11-01","repositories":[{"repository_full_name":"a/b","visibility":"public","lifecycle_status":"active_canonical"}]}'),
                "costs/cost_ledger.csv": FakePath("item,amount_usd,status\n")
            }[p]
            report = build_report(dt.date(2027, 1, 2))
        self.assertEqual(report["checks"]["registry_freshness"]["status"], "WARN")
        self.assertIn("does not call GitHub APIs", report["limitations"][0])
        self.assertIn("WARN", render_markdown(report))

class FakePath:
    def __init__(self, content): self.content = content
    def read_text(self, encoding="utf-8"): return self.content
    def open(self, *args, **kwargs):
        import io
        return io.StringIO(self.content)

if __name__ == "__main__":
    unittest.main()
