class APITokens:
    async def create(self, api_name: str):
        return {
            "api": api_name,
            "token": "generated"
        }

api_tokens = APITokens()