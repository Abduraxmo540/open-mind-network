"""
OPEN MIND SELF-EVOLUTION ENGINE
Change Validator
Version 0.1.0
"""

import re
from pathlib import Path


class ChangeValidator:

    def __init__(self, project_root, max_file_size=100_000):

        self.project_root = Path(project_root).resolve()
        self.max_file_size = max_file_size

        self.allowed_directories = {
            "ai",
            "src",
            "open_mind",
            "tests"
        }

        self.protected_paths = {
            ".env",
            "requirements.txt",
            "ai/security.py"
        }

        self.secret_patterns = [
            r"-----BEGIN .*PRIVATE KEY-----",
            r"api[_-]?key\s*=\s*['\"][^'\"]+['\"]",
            r"password\s*=\s*['\"][^'\"]+['\"]"
        ]

    def validate_change(self, relative_path, new_content):

        reasons = []

        if not isinstance(new_content, str):
            return {
                "valid": False,
                "reasons": ["Content must be text."]
            }

        path = Path(relative_path)

        if path.is_absolute() or ".." in path.parts:
            reasons.append("Unsafe file path.")

        if not path.parts:
            reasons.append("Empty file path.")

        if reasons:
            return {
                "valid": False,
                "reasons": reasons
            }

        target = (self.project_root / path).resolve()

        if not target.is_relative_to(self.project_root):
            reasons.append("Path outside project.")

        if not path.parts[0] in self.allowed_directories:
            reasons.append("Directory is not allowed.")

        if path.as_posix() in self.protected_paths:
            reasons.append("Protected file cannot be changed.")

        if target.suffix != ".py":
            reasons.append("Only Python files are allowed.")

        if len(new_content.encode("utf-8")) > self.max_file_size:
            reasons.append("File is too large.")

        for pattern in self.secret_patterns:
            if re.search(pattern, new_content, re.IGNORECASE):
                reasons.append("Possible secret or private key detected.")
                break

        return {
            "valid": len(reasons) == 0,
            "reasons": reasons
        }
