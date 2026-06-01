import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class SocialMediaManager:

    def __init__(self):

        self.posts = []

    def create_post(
        self,
        platform: str,
        content: str,
        media_url: str = None
    ):

        post = {
            "platform": platform,
            "content": content,
            "media_url": media_url,
            "status": "scheduled",
            "created_at": datetime.utcnow().isoformat()
        }

        self.posts.append(post)

        logger.info(f"Social media post created for {platform}")

        return post

    def publish_post(self, index: int):

        if index >= len(self.posts):
            return {
                "success": False,
                "error": "Post not found"
            }

        self.posts[index]["status"] = "published"

        return {
            "success": True,
            "post": self.posts[index]
        }

    def get_posts(self):

        return self.posts