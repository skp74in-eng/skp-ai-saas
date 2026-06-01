class SocialMediaBot:
    async def publish(self, platform: str):
        return {
            "platform": platform,
            "status": "queued"
        }

social_media_bot = SocialMediaBot()