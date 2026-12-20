"""
OPEN MIND SELF-EVOLUTION ENGINE
Rollback Tests
Version 0.1.0
"""

import unittest
import tempfile
from pathlib import Path

from open_mind.evolution.rollback import RollbackManager


class TestRollbackManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.project_root = Path(self.temp_dir.name)

        self.manager = RollbackManager(
            self.project_root
        )

        self.test_file = self.project_root / "test.txt"
        self.test_file.write_text(
            "Original content",
            encoding="utf-8"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_backup(self):
        backup = self.manager.create_backup("test.txt")

        self.assertTrue(backup.is_file())
        self.assertEqual(
            backup.read_text(encoding="utf-8"),
            "Original content"
        )

    def test_restore_backup(self):
        backup = self.manager.create_backup("test.txt")

        self.test_file.write_text(
            "Changed content",
            encoding="utf-8"
        )

        result = self.manager.restore_backup(
            "test.txt",
            backup
        )

        self.assertTrue(result)
        self.assertEqual(
            self.test_file.read_text(encoding="utf-8"),
            "Original content"
        )

    def test_reject_unsafe_path(self):
        with self.assertRaises(ValueError):
            self.manager.create_backup("../outside.txt")

    def test_reject_backup_outside_directory(self):
        outside_backup = self.project_root / "outside.txt"
        outside_backup.write_text("Unsafe", encoding="utf-8")

        with self.assertRaises(ValueError):
            self.manager.restore_backup(
                "test.txt",
                outside_backup
            )

    def test_backup_history(self):
        self.manager.create_backup("test.txt")

        self.assertEqual(
            len(self.manager.get_history()),
            1
        )


if __name__ == "__main__":
    unittest.main()
