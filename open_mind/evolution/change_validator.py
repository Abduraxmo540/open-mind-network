
"""
OPEN MIND SELF-EVOLUTION ENGINE
Change Validator
Version 0.2.0
"""

import ast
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

        self.forbidden_modules = {
            "os",
            "subprocess",
            "socket",
            "ctypes",
            "multiprocessing",
            "pickle",
            "marshal",
            "importlib",
            "requests",
            "urllib",
            "http"
        }

        self.forbidden_functions = {
            "eval",
            "exec",
            "compile",
            "__import__"
        }

        self.forbidden_operations = {
            "system",
            "popen",
            "Popen",
            "spawn",
            "execv",
            "execve"
        }

    def validate_python_syntax(self, content):

        try:
            ast.parse(content)

            return {
                "valid": True,
                "reason": None
            }

        except SyntaxError as error:
            return {
                "valid": False,
                "reason": str(error)
            }

    def validate_ast_safety(self, content):

        reasons = []

        try:
            tree = ast.parse(content)

        except SyntaxError as error:
            return {
                "valid": False,
                "reasons": [str(error)]
            }

        for node in ast.walk(tree):

            if isinstance(node, ast.Import):

                for alias in node.names:
                    module = alias.name.split(".")[0]

                    if module in self.forbidden_modules:
                        reasons.append(
                            "Forbidden import: " + module
                        )

            elif isinstance(node, ast.ImportFrom):

                if node.module:
                    module = node.module.split(".")[0]

                    if module in self.forbidden_modules:
                        reasons.append(
                            "Forbidden import: " + module
                        )

            elif isinstance(node, ast.Call):

                if isinstance(node.func, ast.Name):

                    if node.func.id in self.forbidden_functions:
                        reasons.append(
                            "Forbidden function: " + node.func.id
                        )

                elif isinstance(node.func, ast.Attribute):

                    if node.func.attr in self.forbidden_operations:
                        reasons.append(
                            "Forbidden system operation: "
                            + node.func.attr
                        )

        return {
            "valid": len(reasons) == 0,
            "reasons": reasons
        }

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

        if path.parts[0] not in self.allowed_directories:
            reasons.append("Directory is not allowed.")

        if path.as_posix() in self.protected_paths:
            reasons.append("Protected file cannot be changed.")

        if target.suffix != ".py":
            reasons.append("Only Python files are allowed.")

        if len(new_content.encode("utf-8")) > self.max_file_size:
            reasons.append("File is too large.")

        syntax_result = self.validate_python_syntax(
            new_content
        )

        if not syntax_result["valid"]:
            reasons.append(
                "Python syntax error: "
                + syntax_result["reason"]
            )

        ast_result = self.validate_ast_safety(
            new_content
        )

        if not ast_result["valid"]:
            reasons.extend(ast_result["reasons"])

        for pattern in self.secret_patterns:

            if re.search(pattern, new_content, re.IGNORECASE):
                reasons.append(
                    "Possible secret or private key detected."
                )
                break

        return {
            "valid": len(reasons) == 0,
            "reasons": reasons
        }
