from datetime import datetime


class WhisperBaseModel:
    async def load(self):
        return {
            "model": "whisper_base",
            "status": "loaded",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def transcribe(self, audio: str):
        return {
            "model": "base",
            "audio": audio,
            "text": "Base model transcription output"
        }


whisper_base_model = WhisperBaseModel()