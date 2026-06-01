from datetime import datetime

class SessionRecorder:
    async def start_session(self, session_id: str):
        return {
            "session_id": session_id,
            "started_at": datetime.utcnow().isoformat()
        }

session_recorder = SessionRecorder()