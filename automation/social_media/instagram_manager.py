from datetime import datetime


class InstagramManager:
    async def publish_post(self, content: str):
        return {
            "platform": "instagram",
            "status": "queued",
            "created_at": datetime.utcnow().isoformat()
        }


instagram_manager = InstagramManager()