"""
OPEN MIND SELF-EVOLUTION ENGINE
Change Validator Tests
Version 0.1.0
"""

import unittest
import tempfile
from pathlib import Path

from open_mind.evolution.change_validator import ChangeValidator


class TestChangeValidator(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.project_root = Path(self.temp_dir.name)

        self.validator = ChangeValidator(
            self.project_root
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_valid_python_change(self):
        result = self.validator.validate_change(
            "ai/example.py",
            "print('Hello')"
        )

        self.assertTrue(result["valid"])

    def test_reject_unsafe_path(self):
        result = self.validator.validate_change(
            "../outside.py",
            "print('Hello')"
        )

        self.assertFalse(result["valid"])

    def test_reject_protected_file(self):
        result = self.validator.validate_change(
            "ai/security.py",
            "print('Hello')"
        )

        self.assertFalse(result["valid"])

    def test_reject_non_python_file(self):
        result = self.validator.validate_change(
            "ai/config.txt",
            "test"
        )

        self.assertFalse(result["valid"])

    def test_reject_secret_pattern(self):
        result = self.validator.validate_change(
            "ai/example.py",
            'api_key = "secret123"'
        )

        self.assertFalse(result["valid"])

    def test_reject_large_file(self):
        result = self.validator.validate_change(
            "ai/example.py",
            "A" * 100001
        )

        self.assertFalse(result["valid"])

    def test_reject_non_text_content(self):
        result = self.validator.validate_change(
            "ai/example.py",
            None
        )

        self.assertFalse(result["valid"])

    def test_valid_python_syntax(self):
        result = self.validator.validate_python_syntax(
            "print('Hello')"
        )

        self.assertTrue(result["valid"])

    def test_invalid_python_syntax(self):
        result = self.validator.validate_python_syntax(
            "def hello("
        )

        self.assertFalse(result["valid"])


if __name__ == "__main__":
    unittest.main()
