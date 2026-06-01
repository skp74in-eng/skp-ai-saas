class AudioUtils:
    async def normalize(self, audio: str):
        return {"audio": audio, "status": "normalized"}


audio_utils = AudioUtils()