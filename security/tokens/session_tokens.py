class SessionTokens:
    async def create_session_token(self, session_id: str):
        return {
            "session": session_id,
            "token": "created"
        }

session_tokens = SessionTokens()