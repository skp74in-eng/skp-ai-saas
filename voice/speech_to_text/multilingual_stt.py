class MultilingualSTT:
    async def transcribe(self, audio: str, language: str):
        return {
            "audio": audio,
            "language": language,
            "text": "Multilingual transcription completed"
        }


multilingual_stt = MultilingualSTT()