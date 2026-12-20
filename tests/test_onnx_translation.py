import unittest


class TestONNXTranslation(unittest.TestCase):

    def test_uzbek_to_english(self):
        from src.onnx_translator import OnnxTranslator

        translator = OnnxTranslator.from_pretrained(
            "nickoo004/nmt-uz-76m-onnx",
            precision="int8"
        )

        result = translator.translate(
            "Salom, qalaysiz?",
            target="en"
        )

        print("Uzbek to English:", result)

        self.assertIsInstance(result, str)
        self.assertTrue(result.strip())

    def test_english_to_uzbek(self):
        from src.onnx_translator import OnnxTranslator

        translator = OnnxTranslator.from_pretrained(
            "nickoo004/nmt-uz-76m-onnx",
            precision="int8"
        )

        result = translator.translate(
            "Hello, how are you?",
            target="uz"
        )

        print("English to Uzbek:", result)

        self.assertIsInstance(result, str)
        self.assertTrue(result.strip())   
    def test_translation_quality_samples(self):
        from src.onnx_translator import OnnxTranslator

        translator = OnnxTranslator.from_pretrained(
            "nickoo004/nmt-uz-76m-onnx",
            precision="int8"
        )

        samples = [
            "Men sun'iy intellekt yaratmoqchiman.",
            "OPEN MIND Network mustaqil loyiha.",
            "Kelajakda barcha tillarni qo'llab-quvvatlaymiz."
        ]

        for sentence in samples:
            result = translator.translate(
                sentence,
                target="en"
            )
            print("UZ:", sentence)
            print("EN:", result)
            self.assertTrue(result.strip())


if __name__ == "__main__":
    unittest.main()
