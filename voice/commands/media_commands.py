class MediaCommands:
    async def play_media(self, media_name: str):
        return {
            "media": media_name,
            "status": "playing"
        }


media_commands = MediaCommands()