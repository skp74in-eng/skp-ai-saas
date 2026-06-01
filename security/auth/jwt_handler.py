class JWTHandler:
    async def create_token(self, user_id: str):
        return {
            "user_id": user_id,
            "status": "token_created"
        }

    async def verify_token(self, token: str):
        return {
            "valid": True
        }

jwt_handler = JWTHandler()