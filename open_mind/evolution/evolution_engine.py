"""
OPEN MIND SELF-EVOLUTION ENGINE
Central Evolution Engine
Version 0.2.0
"""

from pathlib import Path

from open_mind.evolution.monitor import SelfMonitor
from open_mind.evolution.error_detector import ErrorDetector
from open_mind.evolution.self_repair import SelfRepair
from open_mind.evolution.safe_executor import SafeExecutor
from open_mind.evolution.rollback import RollbackManager
from open_mind.evolution.change_validator import ChangeValidator


class EvolutionEngine:

    def __init__(self, project_root=None):

        if project_root is None:
            project_root = Path(__file__).resolve().parents[2]

        self.project_root = Path(project_root).resolve()

        self.monitor = SelfMonitor()
        self.error_detector = ErrorDetector()
        self.self_repair = SelfRepair()
        self.executor = SafeExecutor()

        self.rollback_manager = RollbackManager(
            self.project_root
        )

        self.change_validator = ChangeValidator(
            self.project_root
        )

    def diagnose_error(self, error):

        if error is None:
            return None

        self.monitor.record_event("error", str(error))
        self.error_detector.detect(error)

        plan = self.self_repair.create_repair_plan(error)

        self.monitor.record_event(
            "repair_plan",
            "Repair plan created"
        )

        return plan

    def validate_change(self, relative_path, new_content):

        result = self.change_validator.validate_change(
            relative_path,
            new_content
        )

        status = (
            "change_approved"
            if result["valid"]
            else "change_rejected"
        )

        self.monitor.record_event(
            status,
            str(relative_path)
        )

        return result

    def run_validation(self):

        self.monitor.record_event(
            "validation",
            "Tests started"
        )

        report = self.executor.run_tests()

        status = (
            "validation_passed"
            if report["success"]
            else "validation_failed"
        )

        self.monitor.record_event(
            status,
            "Test execution completed"
        )

        return report

    def create_backup(self, relative_path):

        backup = self.rollback_manager.create_backup(
            relative_path
        )

        self.monitor.record_event(
            "backup",
            str(relative_path)
        )

        return backup

    def restore_backup(self, relative_path, backup_path):

        result = self.rollback_manager.restore_backup(
            relative_path,
            backup_path
        )

        self.monitor.record_event(
            "rollback",
            str(relative_path)
        )

        return result

    def get_status(self):

        return {
            "events": self.monitor.get_events(),
            "errors": self.error_detector.get_errors(),
            "repair_plans": self.self_repair.get_repair_history(),
            "test_runs": self.executor.get_history(),
            "backups": self.rollback_manager.get_history()
        }
