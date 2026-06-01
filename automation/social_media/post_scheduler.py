from datetime import datetime


class PostScheduler:
    async def schedule_post(
        self,
        platform: str,
        publish_time: str
    ):
        return {
            "platform": platform,
            "publish_time": publish_time,
            "scheduled_at": datetime.utcnow().isoformat()
        }


post_scheduler = PostScheduler()