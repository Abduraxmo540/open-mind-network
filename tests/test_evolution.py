"""
OPEN MIND SELF-EVOLUTION ENGINE
Evolution Module Tests
Version 0.1.0
"""

import unittest

from open_mind.evolution.monitor import SelfMonitor
from open_mind.evolution.error_detector import ErrorDetector
from open_mind.evolution.self_repair import SelfRepair


class TestEvolutionEngine(unittest.TestCase):

    def test_monitor_records_event(self):
        monitor = SelfMonitor()

        event = monitor.record_event(
            "info", "System started"
        )

        self.assertEqual(event["type"], "info")
        self.assertEqual(len(monitor.get_events()), 1)

    def test_monitor_clear_events(self):
        monitor = SelfMonitor()
        monitor.record_event("info", "Test")

        monitor.clear_events()

        self.assertEqual(len(monitor.get_events()), 0)

    def test_error_detector_records_error(self):
        detector = ErrorDetector()

        result = detector.detect(ValueError("Test error"))

        self.assertTrue(result)
        self.assertEqual(len(detector.get_errors()), 1)
        self.assertEqual(
            detector.get_errors()[0]["type"],
            "ValueError"
        )

    def test_error_detector_ignores_none(self):
        detector = ErrorDetector()

        self.assertFalse(detector.detect(None))
        self.assertEqual(len(detector.get_errors()), 0)

    def test_self_repair_creates_plan(self):
        repair = SelfRepair()

        plan = repair.create_repair_plan(
            ValueError("Test error")
        )

        self.assertEqual(
            plan["status"],
            "repair_plan_created"
        )
        self.assertFalse(plan["automatic_code_change"])

    def test_self_repair_rejects_none(self):
        repair = SelfRepair()

        self.assertIsNone(repair.create_repair_plan(None))


if __name__ == "__main__":
    unittest.main()
