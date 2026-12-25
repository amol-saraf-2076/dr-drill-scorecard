import json
from pathlib import Path
import unittest
from score import score


class Drill(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("drill.json").read_text())

    def test_mixed(self):
        result = score(self.data)
        self.assertFalse(result["rpo"]["met"])
        self.assertTrue(result["rto"]["met"])

    def test_clock(self):
        self.data["service_verified"] = self.data["last_recovered_write"]
        with self.assertRaises(ValueError):
            score(self.data)

    def test_timezone(self):
        self.data["outage"] = "2026-06-01T13:30:00+05:30"
        self.assertEqual(score(self.data)["rpo"]["seconds"], 330)
