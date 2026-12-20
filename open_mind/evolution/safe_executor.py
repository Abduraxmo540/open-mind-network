"""
OPEN MIND SELF-EVOLUTION ENGINE
Safe Test Executor
Version 0.1.0
"""

import subprocess
import sys
from pathlib import Path


class SafeExecutor:

    def __init__(self, timeout=120):
        self.timeout = timeout
        self.execution_history = []

    def run_tests(self):

        project_root = Path(__file__).resolve().parents[2]

        command = [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v"
        ]

        try:
            result = subprocess.run(
                command,
                cwd=project_root,
                capture_output=True,
                text=True,
                timeout=self.timeout,
                shell=False
            )

            report = {
                "success": result.returncode == 0,
                "return_code": result.returncode,
                "output": result.stdout,
                "errors": result.stderr
            }

        except subprocess.TimeoutExpired:
            report = {
                "success": False,
                "return_code": None,
                "output": "",
                "errors": "Test execution timed out."
            }

        self.execution_history.append(report)

        return report

    def get_history(self):
        return self.execution_history.copy()
