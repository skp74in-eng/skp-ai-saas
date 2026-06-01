class APIKeyAuth:
    async def validate_key(self, api_key: str):
        return {
            "valid": True
        }

api_key_auth = APIKeyAuth()