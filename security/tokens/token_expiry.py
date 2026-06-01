class TokenExpiry:
    async def check_expiry(self, token_id: str):
        return {
            "token": token_id,
            "expired": False
        }

token_expiry = TokenExpiry()