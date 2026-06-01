from datetime import datetime


class FacebookManager:
    async def publish_post(self, content: str):
        return {
            "platform": "facebook",
            "status": "queued",
            "created_at": datetime.utcnow().isoformat()
        }


facebook_manager = FacebookManager()