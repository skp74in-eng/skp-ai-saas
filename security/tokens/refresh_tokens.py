class RefreshTokens:
    async def create(self, user_id: str):
        return {
            "user": user_id,
            "refresh_token": "created"
        }

refresh_tokens = RefreshTokens()