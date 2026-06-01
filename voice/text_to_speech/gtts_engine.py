class GTTSEngine:
    async def generate(self, text: str):
        return {
            "engine": "gTTS",
            "text": text,
            "audio": "gtts_audio.mp3"
        }


gtts_engine = GTTSEngine()