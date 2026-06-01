from datetime import datetime


class VoiceSession:
    async def create_session(self, session_id: str):
        return {
            "session_id": session_id,
            "status": "active",
            "created_at": datetime.utcnow().isoformat()
        }


voice_session = VoiceSession()