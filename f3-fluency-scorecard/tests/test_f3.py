"""Unit tests for F3 AI Fluency Scorecard."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("f3_collector", HERE / "collector.py")
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


class TestF3Scorecard(unittest.TestCase):
    def test_questions_and_dimensions(self) -> None:
        p = mod.build_payload()
        self.assertEqual(p["questions_count"], 12)
        dim_keys = {d["key"] for d in p["dimensions"]}
        self.assertEqual(len(dim_keys), 5)
        for q in p["questions"]:
            self.assertIn(q["dimension"], dim_keys)
            self.assertEqual(len(q["options"]["en"]), len(q["scores"]))
            self.assertEqual(len(q["options"]["zh"]), len(q["scores"]))
            self.assertEqual(max(q["scores"]), 2)
        self.assertEqual(p["max_score"], 24)

    def test_no_fixed_position_scores_high(self) -> None:
        p = mod.build_payload()
        for pos in range(4):
            total = sum(q["scores"][pos] for q in p["questions"])
            pct = (total / p["max_score"]) * 100
            self.assertLessEqual(pct, 50.0, f"Always picking position {pos} scored {pct:.1f}%!")


if __name__ == "__main__":
    unittest.main()
