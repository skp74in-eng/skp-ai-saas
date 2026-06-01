class SessionManager:
    def __init__(self):
        self.sessions = {}

    async def create(self, session_id: str):
        self.sessions[session_id] = "active"
        return {"session": session_id}

session_manager = SessionManager()