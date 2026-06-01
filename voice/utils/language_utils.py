class LanguageUtils:
    async def detect_language(self, text: str):
        return {"text": text, "language": "auto-detected"}


language_utils = LanguageUtils()