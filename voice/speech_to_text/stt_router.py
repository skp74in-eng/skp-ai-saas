class STTRouter:
    async def route(self, language: str):
        return {
            "language": language,
            "engine": "Whisper"
        }


stt_router = STTRouter()