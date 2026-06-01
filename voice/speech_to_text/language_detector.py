class LanguageDetector:
    async def detect(self, text: str):
        return {
            "text": text,
            "language": "en"
        }


language_detector = LanguageDetector()