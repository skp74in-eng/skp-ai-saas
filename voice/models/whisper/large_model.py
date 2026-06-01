from datetime import datetime


class WhisperLargeModel:
    async def load(self):
        return {
            "model": "whisper_large",
            "status": "loaded",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def transcribe(self, audio: str):
        return {
            "model": "large",
            "audio": audio,
            "text": "Large model high accuracy transcription output"
        }


whisper_large_model = WhisperLargeModel()