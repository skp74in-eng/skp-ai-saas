class MediaSender:
    async def send_media(self, path: str):
        return {
            "file": path,
            "status": "queued"
        }

media_sender = MediaSender()