from datetime import datetime


class WhisperTurboModel:
    async def load(self):
        return {
            "model": "whisper_turbo",
            "status": "loaded",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def transcribe(self, audio: str):
        return {
            "model": "turbo",
            "audio": audio,
            "text": "Turbo fast transcription output"
        }


whisper_turbo_model = WhisperTurboModel()