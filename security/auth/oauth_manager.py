class OAuthManager:
    async def authenticate(self, provider: str):
        return {
            "provider": provider,
            "status": "oauth_started"
        }

oauth_manager = OAuthManager()