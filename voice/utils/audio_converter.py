class AudioConverter:
    async def convert(self, audio: str, format: str):
        return {"audio": audio, "format": format, "status": "converted"}


audio_converter = AudioConverter()