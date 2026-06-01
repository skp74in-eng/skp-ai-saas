class SessionManager:
    def __init__(self):
        self.sessions = {}

    async def create(self, session_id: str):
        self.sessions[session_id] = {
            "status": "active"
        }

        return {
            "session_id": session_id,
            "status": "created"
        }

    async def close(self, session_id: str):
        self.sessions.pop(session_id, None)

        return {
            "session_id": session_id,
            "status": "closed"
        }


session_manager = SessionManager()