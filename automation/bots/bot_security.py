class BotSecurity:
    async def validate_access(self):
        return {
            "authorized": True
        }

bot_security = BotSecurity()