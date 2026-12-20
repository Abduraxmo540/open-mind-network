"""
OPEN MIND AI - Translation Engine
Version 0.3.0
"""

import json
import os
from urllib.request import Request, urlopen


class TranslationEngine:

    def __init__(self):
        self.mode = "offline"
        self.last_error = None
        self.onnx_translator = None

        self.api_url = os.getenv(
            "OPEN_MIND_TRANSLATE_URL",
            "https://translate.argosopentech.com"
        )

        self.api_key = os.getenv("LIBRETRANSLATE_API_KEY")

    def set_mode(self, mode):
        if mode not in ["online", "offline"]:
            raise ValueError("Invalid translation mode")

        self.mode = mode
        self.last_error = None

    def _translate_online(self, message, source, target):
        data = {
            "q": message,
            "source": source,
            "target": target,
            "format": "text"
        }

        if self.api_key:
            data["api_key"] = self.api_key

        request = Request(
            self.api_url.rstrip("/") + "/translate",
            data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urlopen(request, timeout=15) as response:
            result = json.loads(response.read().decode("utf-8"))

        translated = result.get("translatedText")

        if not translated:
            raise ValueError("Translation response is empty")

        return translated

    def _translate_onnx(self, message, source, target):
        if self.onnx_translator is None:
            from src.onnx_translator import OnnxTranslator

            self.onnx_translator = (
                OnnxTranslator.from_pretrained(
                    "nickoo004/nmt-uz-76m-onnx",
                    precision="int8"
                )
            )

        return self.onnx_translator.translate(
            message,
            target=target
        )

    def _translate_offline(self, message, source, target):
        if {source, target} == {"uz", "en"}:
            return self._translate_onnx(
                message, source, target
            )

        from argostranslate import translate

        return translate.translate(
            message, source, target
        )

    def _translate(self, message, source, target):
        self.last_error = None

        if not isinstance(message, str) or not message.strip():
            return message

        if source == target:
            return message

        if source == "unknown":
            self.last_error = "Source language is unknown."
            return message

        try:
            if self.mode == "online":
                return self._translate_online(
                    message, source, target
                )

            return self._translate_offline(
                message, source, target
            )

        except Exception as error:
            self.last_error = str(error)
            return message

    def translate_to_english(self, message, language):
        return self._translate(message, language, "en")

    def translate_from_english(self, message, language):
        return self._translate(message, "en", language)

    def get_mode(self):
        return self.mode

    def get_last_error(self):
        return self.last_error
