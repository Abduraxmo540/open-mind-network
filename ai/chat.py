"""
OPEN MIND AI - Multilingual Chat
Version 0.2.0
"""

from ai.core import MultilingualCore


class ChatSession:

    def __init__(self):
        self.history = []
        self.mode = "offline"
        self.language_core = MultilingualCore()

    def send_message(self, message):
        message = message.strip()

        if not message:
            return "Please enter a message."

        language = self.language_core.detect_language(message)

        self.history.append({
            "role": "user",
            "content": message,
            "language": language
        })

        response = (
            "OPEN MIND AI received your message. "
            f"Detected language: {language}. "
            "AI model is not connected yet."
        )

        self.history.append({
            "role": "assistant",
            "content": response,
            "language": language
        })

        return response

    def get_history(self):
        return self.history
