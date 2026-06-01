from datetime import datetime


class VoicePlugin:
    def __init__(self):
        self.name = "Voice Plugin"

    async def transcribe(self, audio_path: str):
        return {
            "audio": audio_path,
            "text": "Sample transcription",
            "timestamp": datetime.utcnow().isoformat()
        }


plugin = VoicePlugin()