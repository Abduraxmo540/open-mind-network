"""
OPEN MIND AI - Multilingual Core
Version 0.1.0
"""

class MultilingualCore:

    def __init__(self):
        self.supported_languages = [
            "uz", "en", "ru", "tr", "ar",
            "zh", "ja", "ko", "fr", "de",
            "es", "pt", "hi"
        ]

    def detect_language(self, message):
        message = message.strip()

        if not message:
            return "unknown"

        if any("\u0400" <= char <= "\u04FF" for char in message):
            return "ru"

        if any("\u0600" <= char <= "\u06FF" for char in message):
            return "ar"

        if any("\u4E00" <= char <= "\u9FFF" for char in message):
            return "zh"

        if any("\u3040" <= char <= "\u30FF" for char in message):
            return "ja"

        if any("\uAC00" <= char <= "\uD7AF" for char in message):
            return "ko"

        words = message.lower().split()

        uzbek_words = ["salom", "rahmat", "qanday", "men", "siz"]
        english_words = ["hello", "thanks", "what", "how", "you"]

        if any(word in uzbek_words for word in words):
            return "uz"

        if any(word in english_words for word in words):
            return "en"

        return "unknown"

    def get_supported_languages(self):
        return self.supported_languages
