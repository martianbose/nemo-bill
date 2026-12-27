import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))

from calibration_gate import abstain_mask, expected_calibration_error
from verify_invariants import verify_invoices


class TestNeMoBillEvals(unittest.TestCase):
    def test_golden_fixture_passes(self):
        report = verify_invariants(ROOT / "evals/fixtures/golden_invoices.json")
        self.assertEqual(report["total"], 1)
        self.assertEqual(report["passed"], 1)
        self.assertEqual(report["pass_rate"], 1.0)

    def test_seed_fixture_catches_inv_002(self):
        report = verify_invariants(ROOT / "evals/fixtures/sample_invoices.json")
        self.assertEqual(report["failures"][0]["id"], "inv-002")

    def test_calibration_and_abstention(self):
        ece = expected_calibration_error([0.9, 0.5, 0.1], [1, 0, 0], bins=5)
        self.assertGreaterEqual(ece, 0.0)
        self.assertEqual(abstain_mask([0.9, 0.5, 0.1]), [False, True, False])


if __name__ == "__main__":
    unittest.main()
