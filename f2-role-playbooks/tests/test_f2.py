"""Unit tests for F2 Living Role Playbooks."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("f2_collector", HERE / "collector.py")
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


class TestF2Playbooks(unittest.TestCase):
    def test_six_roles_with_bilingual_sections(self) -> None:
        p = mod.build_payload()
        self.assertGreaterEqual(p["total_playbooks"], 6)
        slugs = [pb["slug"] for pb in p["playbooks"]]
        self.assertEqual(len(slugs), len(set(slugs)))
        for pb in p["playbooks"]:
            self.assertTrue(pb["role"]["en"] and pb["role"]["zh"])
            self.assertGreater(pb["minutes_saved_est"], 0)
            self.assertEqual(len(pb["verify_checklist_3step"]["en"]), 3)
            self.assertEqual(len(pb["verify_checklist_3step"]["zh"]), 3)
            self.assertTrue(pb["copy_paste_template"]["en"])
            self.assertTrue(pb["copy_paste_template"]["zh"])
            self.assertGreaterEqual(len(pb["never_paste_redlines"]["en"]), 3)
            self.assertGreaterEqual(len(pb["changelog"]), 1)
            self.assertEqual(pb["template_verification"]["result"], "PASS")
        self.assertGreaterEqual(p["telemetry_sync"]["sources_checked"], 1)


if __name__ == "__main__":
    unittest.main()
