from datetime import datetime


class WhisperMediumModel:
    async def load(self):
        return {
            "model": "whisper_medium",
            "status": "loaded",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def transcribe(self, audio: str):
        return {
            "model": "medium",
            "audio": audio,
            "text": "Medium model transcription output"
        }


whisper_medium_model = WhisperMediumModel()