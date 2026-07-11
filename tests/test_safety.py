import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ees_sdk.safety import InteractionGuard, SafetyLimitExceeded, SafetyLimits


class SafetyTests(unittest.TestCase):
    def test_no_progress_stops(self):
        guard = InteractionGuard(SafetyLimits(5, 1, 60, 10, max_no_progress_steps=2))
        guard.record_step("a", progress=False)
        with self.assertRaises(SafetyLimitExceeded):
            guard.record_step("b", progress=False)

    def test_progress_resets_window(self):
        guard = InteractionGuard(SafetyLimits(5, 1, 60, 10, max_no_progress_steps=2))
        guard.record_step("a", progress=False)
        guard.record_step("b", progress=True)
        guard.record_step("a", progress=False)
        self.assertEqual(guard.no_progress_steps, 1)

    def test_retry_limit_stops(self):
        guard = InteractionGuard(SafetyLimits(5, 0, 60, 10))
        with self.assertRaises(SafetyLimitExceeded):
            guard.record_retry()


if __name__ == "__main__":
    unittest.main()
