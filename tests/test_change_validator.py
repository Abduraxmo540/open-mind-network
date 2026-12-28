"""
OPEN MIND SELF-EVOLUTION ENGINE
Change Validator Tests
Version 0.9.0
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

    # BASIC VALIDATION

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

    def test_reject_absolute_path(self):
        result = self.validator.validate_change(
            "/outside/example.py",
            "print('Hello')"
        )
        self.assertFalse(result["valid"])

    def test_reject_windows_traversal_path(self):
        result = self.validator.validate_change(
            "ai\\..\\outside.py",
            "print('Hello')"
        )
        self.assertFalse(result["valid"])

    def test_reject_empty_path(self):
        result = self.validator.validate_change(
            "",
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

    def test_reject_disallowed_directory(self):
        result = self.validator.validate_change(
            "docs/example.py",
            "print('Hello')"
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

    def test_reject_non_text_path(self):
        result = self.validator.validate_change(
            None,
            "print('Hello')"
        )
        self.assertFalse(result["valid"])

    # PYTHON SYNTAX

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

    # AST SAFETY

    def test_ast_allows_normal_code(self):
        result = self.validator.validate_ast_safety(
            "message = 'Hello'\nprint(message)"
        )
        self.assertTrue(result["valid"])

    def test_ast_allows_normal_system_method(self):
        result = self.validator.validate_ast_safety(
            "class Example:\n"
            "    def system(self):\n"
            "        return 'normal method'\n"
            "\n"
            "example = Example()\n"
            "example.system()"
        )
        self.assertTrue(result["valid"])

    def test_ast_rejects_eval(self):
        result = self.validator.validate_ast_safety(
            "eval('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_exec(self):
        result = self.validator.validate_ast_safety(
            "exec('print(1)')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_os_import(self):
        result = self.validator.validate_ast_safety(
            "import os"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_subprocess_import(self):
        result = self.validator.validate_ast_safety(
            "import subprocess"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_module_alias(self):
        result = self.validator.validate_ast_safety(
            "import os as operating_system"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_from_os_import(self):
        result = self.validator.validate_ast_safety(
            "from os import system"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_builtins_eval(self):
        result = self.validator.validate_ast_safety(
            "import builtins\n"
            "builtins.eval('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_builtins_alias(self):
        result = self.validator.validate_ast_safety(
            "import builtins as safe_builtins\n"
            "safe_builtins.exec('print(1)')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_aliased_eval(self):
        result = self.validator.validate_ast_safety(
            "from builtins import eval as run\n"
            "run('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_dynamic_builtins_access(self):
        result = self.validator.validate_ast_safety(
            "import builtins\n"
            "getattr(builtins, 'eval')('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_builtins_subscript(self):
        result = self.validator.validate_ast_safety(
            "__builtins__['eval']('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_non_text_content(self):
        result = self.validator.validate_ast_safety(None)
        self.assertFalse(result["valid"])

    def test_ast_rejects_oversized_content(self):
        small_validator = ChangeValidator(
            self.project_root,
            max_file_size=100
        )

        result = small_validator.validate_ast_safety(
            "message = 'Hello'\n" * 20
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_invalid_syntax(self):
        result = self.validator.validate_ast_safety(
            "def hello("
        )
        self.assertFalse(result["valid"])

    # VERSION 0.5.0 SECURITY TESTS

    def test_reject_protected_evolution_engine(self):
        result = self.validator.validate_change(
            "open_mind/evolution/evolution_engine.py",
            "print('Hello')"
        )
        self.assertFalse(result["valid"])

    def test_reject_protected_change_validator(self):
        result = self.validator.validate_change(
            "open_mind/evolution/change_validator.py",
            "print('Hello')"
        )
        self.assertFalse(result["valid"])

    def test_reject_builtins_attribute_eval(self):
        result = self.validator.validate_ast_safety(
            "__builtins__.eval('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_reject_dynamic_builtins_attribute(self):
        result = self.validator.validate_ast_safety(
            "getattr(__builtins__, 'eval')('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_reject_symlink_outside_project(self):
        ai_directory = self.project_root / "ai"
        ai_directory.mkdir(exist_ok=True)

        with tempfile.TemporaryDirectory() as outside_temp:
            outside_directory = Path(outside_temp)
            link = ai_directory / "external_link"

            try:
                link.symlink_to(
                    outside_directory,
                    target_is_directory=True
                )
            except (OSError, NotImplementedError):
                self.skipTest("Symlinks are not supported.")

            try:
                result = self.validator.validate_change(
                    "ai/external_link/example.py",
                    "print('Hello')"
                )
                self.assertFalse(result["valid"])
            finally:
                link.unlink(missing_ok=True)

    # VERSION 0.6.0 SECURITY TEST

    def test_ast_rejects_builtins_assignment_alias(self):
        result = self.validator.validate_ast_safety(
            "import builtins as safe_builtins\n"
            "runner = safe_builtins\n"
            "runner.eval('1 + 1')"
        )
        self.assertFalse(result["valid"])
    
    def test_ast_rejects_chained_getattr_alias(self):
        result = self.validator.validate_ast_safety(
            "first = getattr\n"
            "second = first\n"
            "third = second\n"
            "third(__builtins__, 'eval')('1 + 1')"
        )
        self.assertFalse(result["valid"])
    
    def test_ast_rejects_reassigned_getattr_alias(self):
        result = self.validator.validate_ast_safety(
            "lookup = getattr\n"
            "lookup = print\n"
            "lookup(__builtins__, 'eval')"
        )
        self.assertFalse(result["valid"])
        
    def test_ast_rejects_aliased_getattr(self):
        result = self.validator.validate_ast_safety(
            "lookup = getattr\n"
            "lookup(__builtins__, 'eval')('1 + 1')"
        )
        self.assertFalse(result["valid"])
        
    # VERSION 0.8.1 SECURITY TESTS

    def test_ast_rejects_dynamic_getattr_name(self):
        result = self.validator.validate_ast_safety(
            "name = 'eval'\n"
            "getattr(__builtins__, name)('1 + 1')"
        )
        self.assertFalse(result["valid"])

    def test_ast_rejects_dynamic_builtins_subscript(self):
        result = self.validator.validate_ast_safety(
            "name = 'eval'\n"
            "__builtins__[name]('1 + 1')"
        )
        self.assertFalse(result["valid"])
        
    # VERSION 0.9.0 SECURITY TEST

    def test_ast_rejects_builtins_dict_attribute_subscript(self):
        result = self.validator.validate_ast_safety(
            "__builtins__.__dict__['eval']('1 + 1')"
        )
        self.assertFalse(result["valid"])
        
if __name__ == "__main__":
    unittest.main()
