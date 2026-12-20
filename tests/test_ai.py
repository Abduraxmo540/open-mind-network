import unittest

from ai.chat import ChatSession
from ai.security import validate_message, check_permission


class TestOpenMindAI(unittest.TestCase):

    def test_valid_message(self):
        valid, result = validate_message("Salom")
        self.assertTrue(valid)
        self.assertEqual(result, "Salom")

    def test_empty_message(self):
        valid, result = validate_message("   ")
        self.assertFalse(valid)

    def test_long_message(self):
        valid, result = validate_message("A" * 4001)
        self.assertFalse(valid)

    def test_chat_history(self):
        chat = ChatSession()
        chat.send_message("Salom")
        self.assertEqual(len(chat.get_history()), 2)

    def test_restricted_action(self):
        self.assertFalse(check_permission("access_private_keys"))

    def test_allowed_action(self):
        self.assertTrue(check_permission("read_message"))
            def test_translation_engine_exists(self):
        from ai.translator import TranslationEngine

        translator = TranslationEngine()

        self.assertEqual(translator.get_mode(), "offline")
        self.assertIsNone(translator.onnx_translator)


if __name__ == "__main__":
    unittest.main()
