
"""
OPEN MIND AI - Multilingual Chat
Version 0.3.0
"""

from ai.core import MultilingualCore
from ai.translator import TranslationEngine


class ChatSession:

    def __init__(self):
        self.history = []
        self.mode = "offline"
        self.language_core = MultilingualCore()
        self.translator = TranslationEngine()

    def set_mode(self, mode):
        self.translator.set_mode(mode)
        self.mode = mode

    def send_message(self, message):
        message = message.strip()

        if not message:
            return "Iltimos, xabar yozing."

        language = self.language_core.detect_language(message)

        english_message = self.translator.translate_to_english(
            message, language
        )

        self.history.append({
            "role": "user",
            "content": message,
            "language": language
        })

        response = (
            "OPEN MIND AI xabaringizni qabul qildi. "
            "AI modeli hali ulanmagan."
        )

        final_response = self.translator.translate_from_english(
            response, language
        )

        self.history.append({
            "role": "assistant",
            "content": final_response,
            "language": language
        })

        return final_response

    def get_history(self):
        return self.history
        
