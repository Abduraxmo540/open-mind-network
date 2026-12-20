 
"""
OPEN MIND AI - Multilingual Core
Version 0.3.0
"""

from lingua import Language, LanguageDetectorBuilder


class MultilingualCore:

    def __init__(self):

        self.detector = (
            LanguageDetectorBuilder
            .from_all_languages()
            .with_low_accuracy_mode()
            .build()
        )

        self.supported_languages = sorted({
            language.iso_code_639_1.name.lower()
            for language in Language.all()
            if language.iso_code_639_1 is not None
        })

    def detect_language(self, message):

        if not isinstance(message, str):
            return "unknown"

        message = message.strip()

        if len(message) < 3:
            return "unknown"

        detected = self.detector.detect_language_of(message)

        if detected is None:
            return "unknown"

        language_code = detected.iso_code_639_1

        if language_code is None:
            return "unknown"

        return language_code.name.lower()

    def get_supported_languages(self):
        return self.supported_languages.copy()
