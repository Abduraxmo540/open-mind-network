"""
OPEN MIND SELF-EVOLUTION ENGINE
Safe Rollback Module
Version 0.1.0
"""

import shutil
from pathlib import Path


class RollbackManager:

    def __init__(self, project_root):

        self.project_root = Path(project_root).resolve()
        self.backup_dir = self.project_root / ".open_mind_backups"

        self.backup_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        self.history = []

    def _get_safe_path(self, relative_path):

        path = Path(relative_path)

        if path.is_absolute() or ".." in path.parts:
            raise ValueError("Unsafe file path.")

        target = (self.project_root / path).resolve()

        if not target.is_relative_to(self.project_root):
            raise ValueError("Path is outside project.")

        if target == self.backup_dir or self.backup_dir in target.parents:
            raise ValueError("Backup directory is protected.")

        return target

    def create_backup(self, relative_path):

        target = self._get_safe_path(relative_path)

        if not target.is_file():
            raise FileNotFoundError("Target file not found.")

        backup_name = (
            str(len(self.history)) + "_" + target.name
        )

        backup_path = self.backup_dir / backup_name

        shutil.copy2(target, backup_path)

        self.history.append({
            "file": str(relative_path),
            "backup": str(backup_path)
        })

        return backup_path

    def restore_backup(self, relative_path, backup_path):

        target = self._get_safe_path(relative_path)
        backup = Path(backup_path).resolve()

        if not backup.is_relative_to(self.backup_dir.resolve()):
            raise ValueError("Invalid backup location.")

        if not backup.is_file():
            raise FileNotFoundError("Backup not found.")

        target.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        shutil.copy2(backup, target)

        return True

    def get_history(self):
        return self.history.copy()
