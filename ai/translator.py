"""
OPEN MIND AI - Translation Engine
Version 0.1.0
"""

class TranslationEngine:

    def __init__(self):
        self.mode = "offline"

    def set_mode(self, mode):
        if mode not in ["online", "offline"]:
            raise ValueError("Invalid translation mode")

        self.mode = mode

    def translate_to_english(self, message, language):
        if language == "en":
            return message

        # Translation model will be connected later.
        return message

    def translate_from_english(self, message, language):
        if language == "en":
            return message

        # Translation model will be connected later.
        return message

    def get_mode(self):
        return self.mode
