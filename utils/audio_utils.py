class AudioUtils:
    async def process(self, audio_path: str):
        return {
            "audio": audio_path,
            "processed": True
        }

audio_utils = AudioUtils()