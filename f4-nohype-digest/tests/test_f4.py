"""Unit tests for F4 No-Hype Weekly Filter."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("f4_collector", HERE / "collector.py")
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


class TestF4Digest(unittest.TestCase):
    def test_seed_issue_structure(self) -> None:
        p = mod.load_or_update_archive()
        self.assertGreaterEqual(p["archive_weeks"], 1)
        self.assertLessEqual(p["archive_weeks"], 52)
        latest = p["issues"][0]
        self.assertEqual(len(latest["worth_5_min"]), 3)
        self.assertEqual(len(latest["hype_to_ignore"]), 10)
        self.assertGreaterEqual(len(latest["wrapper_savings"]), 3)
        self.assertGreater(p["illustrative_wrapper_cost_sum_usd_mo"], 0)

    def test_stale_week_reports_no_new_issue(self) -> None:
        from datetime import datetime, timezone
        p = mod.load_or_update_archive(datetime(2027, 1, 13, 12, 0, tzinfo=timezone.utc))
        self.assertLess(p["latest_issue_week"], p["current_iso_week"])
        self.assertEqual(p["issue_status"], "no_new_issue_this_week")

    def test_upcoming_issue_unlocks_on_shanghai_iso_week(self) -> None:
        from datetime import datetime, timezone
        w52 = mod.load_or_update_archive(datetime(2026, 12, 23, 17, 5, tzinfo=timezone.utc))
        self.assertEqual(w52["current_iso_week"], "2026-W52")
        self.assertEqual(w52["latest_issue_week"], "2026-W52")
        self.assertEqual(w52["archive_weeks"], 1)
        self.assertGreaterEqual(w52["scheduled_upcoming_weeks"], 1)

        w53 = mod.load_or_update_archive(datetime(2026, 12, 27, 17, 5, tzinfo=timezone.utc))
        self.assertEqual(w53["current_iso_week"], "2026-W53")
        self.assertEqual(w53["latest_issue_week"], "2026-W53")
        self.assertEqual(w53["archive_weeks"], 2)
        self.assertEqual(w53["issue_status"], "current_week_published")


if __name__ == "__main__":
    unittest.main()
