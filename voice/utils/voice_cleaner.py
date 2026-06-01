class VoiceCleaner:
    async def clean(self, audio: str):
        return {"audio": audio, "status": "cleaned"}


voice_cleaner = VoiceCleaner()