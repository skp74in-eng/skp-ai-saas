from datetime import datetime


class LinkedInManager:
    async def publish_post(self, content: str):
        return {
            "platform": "linkedin",
            "status": "queued",
            "created_at": datetime.utcnow().isoformat()
        }


linkedin_manager = LinkedInManager()