from datetime import datetime


class TwitterManager:
    async def publish_post(self, content: str):
        return {
            "platform": "twitter",
            "status": "queued",
            "created_at": datetime.utcnow().isoformat()
        }


twitter_manager = TwitterManager()