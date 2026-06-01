from datetime import datetime

class BrowserManager:
    def __init__(self):
        self.active_sessions = {}

    async def create_session(self, session_id: str):
        self.active_sessions[session_id] = {
            "created_at": datetime.utcnow().isoformat(),
            "status": "active"
        }
        return self.active_sessions[session_id]

    async def close_session(self, session_id: str):
        self.active_sessions.pop(session_id, None)
        return {"status": "closed", "session_id": session_id}

browser_manager = BrowserManager()