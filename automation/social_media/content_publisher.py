class ContentPublisher:
    async def publish(
        self,
        platform: str,
        content: str
    ):
        return {
            "platform": platform,
            "status": "published"
        }


content_publisher = ContentPublisher()