from datetime import datetime


class CustomHotwordModel:
    def __init__(self):
        self.name = "custom_hotword"

    async def load(self):
        return {
            "model": self.name,
            "type": "wakeword_model",
            "engine": "porcupine/custom",
            "status": "loaded",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def set_hotword(self, keyword: str):
        return {
            "custom_keyword": keyword,
            "status": "updated"
        }

    async def detect(self, audio_chunk: str, keyword: str = "custom"):
        return {
            "keyword": keyword,
            "detected": keyword.lower() in audio_chunk.lower()
        }


custom_hotword_model = CustomHotwordModel()