class TokenUtils:
    async def health_check(self):
        return {
            "tokens": "healthy"
        }

token_utils = TokenUtils()