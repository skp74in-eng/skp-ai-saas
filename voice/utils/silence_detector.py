class SilenceDetector:
    async def detect(self, audio: str):
        return {"audio": audio, "silence": True}


silence_detector = SilenceDetector()