class SocialAuth:
    async def authenticate(self, provider: str):
        return {
            "provider": provider,
            "status": "social_auth_started"
        }

social_auth = SocialAuth()