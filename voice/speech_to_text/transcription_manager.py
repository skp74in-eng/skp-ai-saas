from datetime import datetime


class TranscriptionManager:
    async def manage(self, transcript: str):
        return {
            "transcript": transcript,
            "status": "managed",
            "timestamp": datetime.utcnow().isoformat()
        }


transcription_manager = TranscriptionManager()