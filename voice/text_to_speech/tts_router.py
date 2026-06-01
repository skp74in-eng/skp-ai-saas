class TTSRouter:
    async def route(self, language: str):
        return {
            "language": language,
            "engine": "Edge TTS"
        }


tts_router = TTSRouter()