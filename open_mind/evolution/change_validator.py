"""
OPEN MIND SELF-EVOLUTION ENGINE
Change Validator
Version 0.9.0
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
            "ai/security.py",
            "open_mind/evolution/evolution_engine.py",
            "open_mind/evolution/change_validator.py",
            "open_mind/evolution/rollback.py",
            "open_mind/evolution/safe_executor.py",
            "open_mind/evolution/self_repair.py"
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

    def _check_content_size(self, content):

        if not isinstance(content, str):
            return False

        try:
            return (
                len(content.encode("utf-8"))
                <= self.max_file_size
            )
        except (UnicodeError, ValueError):
            return False

    def validate_python_syntax(self, content):

        if not self._check_content_size(content):
            return {
                "valid": False,
                "reason": "Invalid or oversized content."
            }

        try:
            ast.parse(content)

            return {
                "valid": True,
                "reason": None
            }

        except (
            SyntaxError,
            ValueError,
            TypeError,
            RecursionError,
            MemoryError
        ) as error:

            return {
                "valid": False,
                "reason": str(error)
            }

    def validate_ast_safety(self, content):

        if not self._check_content_size(content):
            return {
                "valid": False,
                "reasons": [
                    "Invalid or oversized content."
                ]
            }

        reasons = []

        try:
            tree = ast.parse(content)

        except (
            SyntaxError,
            ValueError,
            TypeError,
            RecursionError,
            MemoryError
        ) as error:

            return {
                "valid": False,
                "reasons": [str(error)]
            }

        builtin_aliases = {
            "builtins",
            "__builtins__"
        }

        forbidden_aliases = set()

        dynamic_lookup_aliases = {
            "getattr"
        }

        static_string_values = {}

        # Discover imported aliases.
        for node in ast.walk(tree):

            if isinstance(node, ast.Import):

                for alias in node.names:

                    module = alias.name.split(".")[0]
                    local_name = alias.asname or module

                    if module in self.forbidden_modules:
                        reasons.append(
                            "Forbidden import: " + module
                        )

                    if module == "builtins":
                        builtin_aliases.add(local_name)

            elif isinstance(node, ast.ImportFrom):

                module = node.module or ""
                root_module = module.split(".")[0]

                if root_module in self.forbidden_modules:
                    reasons.append(
                        "Forbidden import: " + root_module
                    )

                if module == "builtins":

                    for alias in node.names:

                        if alias.name in self.forbidden_functions:
                            forbidden_aliases.add(
                                alias.asname or alias.name
                            )

        # Discover aliases and static strings.
        # Sets grow monotonically, so this loop terminates.
        changed = True

        while changed:

            changed = False

            for node in ast.walk(tree):

                targets = []
                value = None

                if isinstance(node, ast.Assign):
                    targets = node.targets
                    value = node.value

                elif isinstance(node, ast.AnnAssign):
                    targets = [node.target]
                    value = node.value

                if value is None:
                    continue

                for target in targets:

                    if not isinstance(target, ast.Name):
                        continue

                    target_name = target.id

                    if isinstance(value, ast.Name):

                        value_name = value.id

                        if (
                            value_name in builtin_aliases
                            and target_name not in builtin_aliases
                        ):
                            builtin_aliases.add(target_name)
                            changed = True

                        if (
                            value_name in dynamic_lookup_aliases
                            and target_name not in dynamic_lookup_aliases
                        ):
                            dynamic_lookup_aliases.add(target_name)
                            changed = True

                        if (
                            value_name in forbidden_aliases
                            and target_name not in forbidden_aliases
                        ):
                            forbidden_aliases.add(target_name)
                            changed = True

                        source_values = static_string_values.get(
                            value_name,
                            set()
                        )

                        target_values = static_string_values.setdefault(
                            target_name,
                            set()
                        )

                        old_size = len(target_values)
                        target_values.update(source_values)

                        if len(target_values) != old_size:
                            changed = True

                    elif (
                        isinstance(value, ast.Constant)
                        and isinstance(value.value, str)
                    ):

                        target_values = static_string_values.setdefault(
                            target_name,
                            set()
                        )

                        old_size = len(target_values)
                        target_values.add(value.value)

                        if len(target_values) != old_size:
                            changed = True

        # Reject suspicious reassignment of getattr aliases.
        for node in ast.walk(tree):

            if isinstance(node, ast.Assign):

                value_is_alias = (
                    isinstance(node.value, ast.Name)
                    and node.value.id in dynamic_lookup_aliases
                )

                for target in node.targets:

                    if (
                        isinstance(target, ast.Name)
                        and target.id in dynamic_lookup_aliases
                        and not value_is_alias
                    ):
                        reasons.append(
                            "Suspicious reassignment of getattr alias: "
                            + target.id
                        )

            elif isinstance(node, ast.AnnAssign):

                if (
                    isinstance(node.target, ast.Name)
                    and node.target.id in dynamic_lookup_aliases
                    and not (
                        isinstance(node.value, ast.Name)
                        and node.value.id in dynamic_lookup_aliases
                    )
                ):
                    reasons.append(
                        "Suspicious reassignment of getattr alias: "
                        + node.target.id
                    )

        # Inspect function calls and dynamic access.
        for node in ast.walk(tree):

            if isinstance(node, ast.Call):

                function = node.func

                if isinstance(function, ast.Name):

                    if function.id in self.forbidden_functions:
                        reasons.append(
                            "Forbidden function: " + function.id
                        )

                    if function.id in forbidden_aliases:
                        reasons.append(
                            "Forbidden aliased function: "
                            + function.id
                        )

                if isinstance(function, ast.Attribute):

                    if (
                        isinstance(function.value, ast.Name)
                        and function.value.id in builtin_aliases
                        and function.attr in self.forbidden_functions
                    ):
                        reasons.append(
                            "Forbidden builtins function: "
                            + function.attr
                        )

                # Detect direct and aliased getattr calls.
                if (
                    isinstance(function, ast.Name)
                    and function.id in dynamic_lookup_aliases
                    and len(node.args) >= 2
                ):

                    target = node.args[0]
                    attribute = node.args[1]

                    attribute_names = set()

                    if (
                        isinstance(attribute, ast.Constant)
                        and isinstance(attribute.value, str)
                    ):
                        attribute_names.add(attribute.value)

                    elif isinstance(attribute, ast.Name):
                        attribute_names.update(
                            static_string_values.get(
                                attribute.id,
                                set()
                            )
                        )

                    if (
                        isinstance(target, ast.Name)
                        and target.id in builtin_aliases
                    ):

                        for name in attribute_names:

                            if name in self.forbidden_functions:
                                reasons.append(
                                    "Forbidden dynamic builtins access: "
                                    + name
                                )

            # Detect builtins dictionary access.
            if isinstance(node, ast.Subscript):

                target = node.value
                key = node.slice

                key_names = set()

                if (
                    isinstance(key, ast.Constant)
                    and isinstance(key.value, str)
                ):
                    key_names.add(key.value)

                elif isinstance(key, ast.Name):
                    key_names.update(
                        static_string_values.get(
                            key.id,
                            set()
                        )
                    )

                # Direct builtins[name] access.
                is_builtin_dictionary = (
                    isinstance(target, ast.Name)
                    and target.id in builtin_aliases
                )

                # NEW 0.9.0:
                # Detect builtins.__dict__[name].
                if (
                    isinstance(target, ast.Attribute)
                    and target.attr == "__dict__"
                    and isinstance(target.value, ast.Name)
                    and target.value.id in builtin_aliases
                ):
                    is_builtin_dictionary = True

                if is_builtin_dictionary:

                    for name in key_names:

                        if name in self.forbidden_functions:
                            reasons.append(
                                "Forbidden builtins dictionary access: "
                                + name
                            )

        return {
            "valid": len(reasons) == 0,
            "reasons": sorted(set(reasons))
        }

    def validate_change(self, relative_path, new_content):

        reasons = []

        if not isinstance(new_content, str):
            return {
                "valid": False,
                "reasons": ["Content must be text."]
            }

        if not isinstance(relative_path, str):
            return {
                "valid": False,
                "reasons": ["File path must be text."]
            }

        if not relative_path:
            return {
                "valid": False,
                "reasons": ["Empty file path."]
            }

        if "\x00" in relative_path:
            return {
                "valid": False,
                "reasons": ["Invalid file path."]
            }

        normalized_path = relative_path.replace("\\", "/")
        path = Path(normalized_path)

        if not path.parts:
            reasons.append("Empty file path.")

        if path.is_absolute() or ".." in path.parts:
            reasons.append("Unsafe file path.")

        if reasons:
            return {
                "valid": False,
                "reasons": reasons
            }

        if path.as_posix() in self.protected_paths:
            return {
                "valid": False,
                "reasons": ["Protected file cannot be changed."]
            }

        if path.parts[0] not in self.allowed_directories:
            reasons.append("Directory is not allowed.")

        if path.suffix != ".py":
            reasons.append("Only Python files are allowed.")

        if not self._check_content_size(new_content):
            reasons.append("File is too large or invalid.")

        if reasons:
            return {
                "valid": False,
                "reasons": reasons
            }

        try:
            target = (
                self.project_root / path
            ).resolve()

        except (OSError, ValueError, RuntimeError):
            return {
                "valid": False,
                "reasons": ["Invalid file path."]
            }

        if not target.is_relative_to(self.project_root):
            reasons.append("Path outside project.")

        if reasons:
            return {
                "valid": False,
                "reasons": reasons
            }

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

            if re.search(
                pattern,
                new_content,
                re.IGNORECASE
            ):
                reasons.append(
                    "Possible secret or private key detected."
                )
                break

        return {
            "valid": len(reasons) == 0,
            "reasons": reasons
        }
