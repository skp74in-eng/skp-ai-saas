class BotUtils:
    async def health_check(self):
        return {
            "bots": "healthy"
        }

bot_utils = BotUtils()