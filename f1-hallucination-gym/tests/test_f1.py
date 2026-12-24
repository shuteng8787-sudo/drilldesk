"""Unit tests for F1 Hallucination & Privacy Gym."""

from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("f1_collector", HERE / "collector.py")
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


class TestF1Drills(unittest.TestCase):
    def test_minimum_count_and_unique_ids(self) -> None:
        p = mod.build_payload(datetime(2026, 12, 23, tzinfo=timezone.utc))
        self.assertGreaterEqual(p["total_drills"], 15)
        ids = [d["id"] for d in p["drills"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_bilingual_fields_and_answer_index(self) -> None:
        p = mod.build_payload(datetime(2026, 12, 23, tzinfo=timezone.utc))
        for d in p["drills"]:
            self.assertIn(d["category"], ("spot_hallucination", "redact_pii", "fix_prompt"))
            for field in ("title", "scenario", "explanation"):
                self.assertTrue(d[field]["en"].strip())
                self.assertTrue(d[field]["zh"].strip())
            opts_en = d["options"]["en"]
            opts_zh = d["options"]["zh"]
            self.assertEqual(len(opts_en), len(opts_zh))
            self.assertGreaterEqual(len(opts_en), 3)
            self.assertTrue(0 <= d["answer_index"] < len(opts_en))

    def test_deterministic_daily_rotation(self) -> None:
        a = mod.build_payload(datetime(2026, 12, 23, 17, 5, tzinfo=timezone.utc))
        b = mod.build_payload(datetime(2026, 12, 24, 14, 0, tzinfo=timezone.utc))
        self.assertEqual(a["daily_date_shanghai"], "2026-12-24")
        self.assertEqual(b["daily_date_shanghai"], "2026-12-24")
        self.assertEqual(a["daily_challenge_id"], b["daily_challenge_id"])
        ids = {d["id"] for d in a["drills"]}
        self.assertIn(a["daily_challenge_id"], ids)

    def test_incremental_backlog_loaded_and_validated(self) -> None:
        p = mod.build_payload(datetime(2026, 12, 23, 17, 5, tzinfo=timezone.utc))
        self.assertGreaterEqual(p["total_drills"], 20)
        self.assertGreaterEqual(p["incremental_drills_count"], 3)
        with tempfile.TemporaryDirectory() as tmp:
            extra = Path(tmp) / "custom_backlog.json"
            extra.write_text(json.dumps({
                "drills": [
                    {
                        "id": "hal-01",
                        "category": "spot_hallucination",
                        "difficulty": "easy",
                        "title": {"en": "dup", "zh": "重复"},
                        "scenario": {"en": "dup", "zh": "重复"},
                        "options": {"en": ["a", "b", "c"], "zh": ["甲", "乙", "丙"]},
                        "answer_index": 0,
                        "explanation": {"en": "dup", "zh": "重复"},
                    },
                    {"id": "bad-01", "category": "invalid"},
                    {
                        "id": "hal-99",
                        "category": "spot_hallucination",
                        "difficulty": "easy",
                        "title": {"en": "Custom", "zh": "自定义"},
                        "scenario": {"en": "Scenario", "zh": "场景"},
                        "options": {"en": ["A", "B", "C"], "zh": ["甲", "乙", "丙"]},
                        "answer_index": 2,
                        "explanation": {"en": "Because", "zh": "原因"},
                    },
                ]
            }, ensure_ascii=False), encoding="utf-8")
            custom = mod.build_payload(datetime(2026, 12, 23, 17, 5, tzinfo=timezone.utc), extra_file=extra)
            self.assertEqual(custom["total_drills"], custom["seed_drills_count"] + 1)
            self.assertIn("hal-99", {d["id"] for d in custom["drills"]})

    def test_no_fixed_position_guessing_bias(self) -> None:
        p = mod.build_payload(datetime(2026, 12, 23, tzinfo=timezone.utc))
        total = p["total_drills"]
        for pos in range(4):
            hits = sum(1 for d in p["drills"] if d["answer_index"] == pos)
            self.assertLessEqual(hits / total, 0.5, f"Position {pos} over-represented: {hits}/{total}")
        for d in p["drills"]:
            idx = d["option_ids"].index(d["correct_option_id"])
            self.assertEqual(idx, d["answer_index"])


if __name__ == "__main__":
    unittest.main()
