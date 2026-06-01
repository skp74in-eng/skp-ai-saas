class TokenCache:
    async def cache(self, token_id: str):
        return {
            "token": token_id,
            "cached": True
        }

token_cache = TokenCache()