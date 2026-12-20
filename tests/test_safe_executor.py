"""
OPEN MIND SELF-EVOLUTION ENGINE
Safe Executor Tests
Version 0.1.0
"""

import unittest
from unittest.mock import patch, Mock

from open_mind.evolution.safe_executor import SafeExecutor


class TestSafeExecutor(unittest.TestCase):

    def test_successful_execution(self):
        executor = SafeExecutor()

        mock_result = Mock()
        mock_result.returncode = 0
        mock_result.stdout = "Tests passed"
        mock_result.stderr = ""

        with patch(
            "open_mind.evolution.safe_executor.subprocess.run",
            return_value=mock_result
        ):
            report = executor.run_tests()

        self.assertTrue(report["success"])
        self.assertEqual(report["return_code"], 0)

    def test_failed_execution(self):
        executor = SafeExecutor()

        mock_result = Mock()
        mock_result.returncode = 1
        mock_result.stdout = ""
        mock_result.stderr = "Test failed"

        with patch(
            "open_mind.evolution.safe_executor.subprocess.run",
            return_value=mock_result
        ):
            report = executor.run_tests()

        self.assertFalse(report["success"])
        self.assertEqual(report["return_code"], 1)

    def test_execution_history(self):
        executor = SafeExecutor()

        mock_result = Mock()
        mock_result.returncode = 0
        mock_result.stdout = "OK"
        mock_result.stderr = ""

        with patch(
            "open_mind.evolution.safe_executor.subprocess.run",
            return_value=mock_result
        ):
            executor.run_tests()

        self.assertEqual(len(executor.get_history()), 1)


if __name__ == "__main__":
    unittest.main()
