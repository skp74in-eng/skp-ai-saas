from datetime import datetime


class AssistantWakewordModel:
    def __init__(self):
        self.name = "assistant"

    async def load(self):
        return {
            "model": self.name,
            "type": "wakeword_model",
            "engine": "porcupine",
            "status": "loaded",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def detect(self, audio_chunk: str):
        return {
            "keyword": "assistant",
            "detected": "assistant" in audio_chunk.lower()
        }


assistant_wakeword_model = AssistantWakewordModel()