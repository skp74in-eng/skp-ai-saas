class MultilingualTyping:
    async def set_language(self, language: str):
        return {
            "language": language,
            "status": "activated"
        }

multilingual_typing = MultilingualTyping()