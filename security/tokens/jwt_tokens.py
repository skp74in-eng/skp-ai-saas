class JWTTokens:
    async def generate(self, user_id: str):
        return {
            "user": user_id,
            "status": "generated"
        }

jwt_tokens = JWTTokens()