from datetime import datetime


class VoskOdiaModel:
    def __init__(self):
        self.name = "vosk_odia_model"

    async def load(self):
        return {
            "model": self.name,
            "status": "loaded",
            "language": "or",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def transcribe(self, audio: str):
        return {
            "language": "or",
            "audio": audio,
            "text": "Odia speech recognized using Vosk"
        }


vosk_odia_model = VoskOdiaModel()