class SessionManager:
    async def create_session(self, user_id: str):
        return {
            "user_id": user_id,
            "status": "session_created"
        }

session_manager = SessionManager()