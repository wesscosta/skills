import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills" / "architecture-evolution"
SUITE = json.loads((ROOT / "evals/scenarios.json").read_text())
IDS = [row["id"] for row in SUITE["scenarios"]]


class EvaluationGateTests(unittest.TestCase):
    def run_gate(self, rows, version=SUITE["version"]):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "results.json"
            path.write_text(json.dumps({"skill_version": version, "cases": rows}))
            return subprocess.run(
                [sys.executable, str(ROOT / "scripts/evaluate_results.py"), "--results", str(path)],
                capture_output=True, text=True,
            )

    def passes(self):
        return [{"id": i, "status": "pass", "evidence": "synthetic fixture"} for i in IDS]

    def test_complete(self):
        self.assertEqual(self.run_gate(self.passes()).returncode, 0)

    def test_missing(self):
        self.assertNotEqual(self.run_gate([]).returncode, 0)

    def test_failure(self):
        rows = self.passes()
        rows[0]["status"] = "fail"
        self.assertNotEqual(self.run_gate(rows).returncode, 0)

    def test_duplicate(self):
        rows = self.passes()
        self.assertNotEqual(self.run_gate(rows + rows[:1]).returncode, 0)

    def test_unknown(self):
        rows = self.passes()
        rows.append({"id": "unknown", "status": "pass", "evidence": "fixture"})
        self.assertNotEqual(self.run_gate(rows).returncode, 0)

    def test_version(self):
        self.assertNotEqual(self.run_gate(self.passes(), "9.9.9").returncode, 0)

    def test_no_evidence(self):
        rows = self.passes()
        rows[0]["evidence"] = ""
        self.assertNotEqual(self.run_gate(rows).returncode, 0)
