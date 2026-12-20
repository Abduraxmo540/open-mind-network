"""
OPEN MIND SELF-EVOLUTION ENGINE
Central Engine Tests
Version 0.1.0
"""

import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from open_mind.evolution.evolution_engine import EvolutionEngine


class TestEvolutionEngine(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.project_root = Path(self.temp_dir.name)
        self.engine = EvolutionEngine(self.project_root)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_diagnose_error(self):
        error = ValueError("Test error")

        plan = self.engine.diagnose_error(error)

        self.assertEqual(
            plan["status"],
            "repair_plan_created"
        )

        status = self.engine.get_status()

        self.assertEqual(len(status["errors"]), 1)
        self.assertEqual(len(status["repair_plans"]), 1)

    def test_diagnose_none(self):
        self.assertIsNone(
            self.engine.diagnose_error(None)
        )

    @patch(
        "open_mind.evolution.evolution_engine.SafeExecutor.run_tests"
    )
    def test_validation_success(self, mock_run):
        mock_run.return_value = {
            "success": True,
            "return_code": 0,
            "output": "OK",
            "errors": ""
        }

        report = self.engine.run_validation()

        self.assertTrue(report["success"])

    @patch(
        "open_mind.evolution.evolution_engine.SafeExecutor.run_tests"
    )
    def test_validation_failure(self, mock_run):
        mock_run.return_value = {
            "success": False,
            "return_code": 1,
            "output": "",
            "errors": "Test failed"
        }

        report = self.engine.run_validation()

        self.assertFalse(report["success"])

    def test_create_and_restore_backup(self):
        test_file = self.project_root / "sample.txt"
        test_file.write_text(
            "Original",
            encoding="utf-8"
        )

        backup = self.engine.create_backup("sample.txt")

        test_file.write_text(
            "Changed",
            encoding="utf-8"
        )

        self.engine.restore_backup(
            "sample.txt",
            backup
        )

        self.assertEqual(
            test_file.read_text(encoding="utf-8"),
            "Original"
        )


if __name__ == "__main__":
    unittest.main()
