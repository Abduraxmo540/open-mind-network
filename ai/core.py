"""
OPEN MIND AI - Multilingual Core
Version 0.2.0
"""

import unicodedata


class MultilingualCore:

    def __init__(self):
        self.supported_languages = [
            "uz", "en", "ru", "tr", "ar",
            "zh", "ja", "ko", "fr", "de",
            "es", "pt", "hi"
        ]

        self.language_keywords = {
            "uz": ["salom", "rahmat", "qanday", "men", "siz"],
            "en": ["hello", "thanks", "please", "what", "how"],
            "tr": ["merhaba", "tesekkur", "nasilsin", "evet"],
            "fr": ["bonjour", "merci", "comment", "oui"],
            "de": ["hallo", "danke", "bitte", "und"],
            "es": ["hola", "gracias", "como", "buenos"],
            "pt": ["ola", "obrigado", "voce", "como"]
        }

    def detect_language(self, message):

        if not isinstance(message, str):
            return "unknown"

        message = message.strip().lower()

        if not message:
            return "unknown"

        if any("\u0400" <= c <= "\u04FF" for c in message):
            return "ru"

        if any("\u0600" <= c <= "\u06FF" for c in message):
            return "ar"

        if any("\u4E00" <= c <= "\u9FFF" for c in message):
            return "zh"

        if any("\u3040" <= c <= "\u30FF" for c in message):
            return "ja"

        if any("\uAC00" <= c <= "\uD7AF" for c in message):
            return "ko"

        if any("\u0900" <= c <= "\u097F" for c in message):
            return "hi"

        words = {
            word.strip(".,!?;:()[]{}\"'")
            for word in message.split()
        }

        scores = {}

        for language, keywords in self.language_keywords.items():
            scores[language] = sum(
                1 for word in words if word in keywords
            )

        best_language = max(scores, key=scores.get)

        if scores[best_language] > 0:
            return best_language

        return "unknown"

    def get_supported_languages(self):
        return self.supported_languages.copy()
