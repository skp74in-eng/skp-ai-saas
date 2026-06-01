class AccessTokens:
    async def create_access_token(self, user_id: str):
        return {
            "user": user_id,
            "token": "generated"
        }

access_tokens = AccessTokens()