class VoicePipeline:
    async def process_voice(self, audio: str):
        return {
            "audio": audio,
            "text": "Voice processed"
        }


voice_pipeline = VoicePipeline()