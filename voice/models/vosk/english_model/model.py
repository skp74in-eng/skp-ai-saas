from datetime import datetime


class VoskEnglishModel:
    def __init__(self):
        self.name = "vosk_english_model"

    async def load(self):
        return {
            "model": self.name,
            "status": "loaded",
            "language": "en",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def transcribe(self, audio: str):
        return {
            "language": "en",
            "audio": audio,
            "text": "English speech recognized using Vosk"
        }


vosk_english_model = VoskEnglishModel()