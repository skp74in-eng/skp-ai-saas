from datetime import datetime


class YouTubeManager:
    async def upload_video(self, title: str):
        return {
            "platform": "youtube",
            "title": title,
            "status": "queued",
            "created_at": datetime.utcnow().isoformat()
        }


youtube_manager = YouTubeManager()