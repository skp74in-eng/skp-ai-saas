class TimezoneManager:
    async def set_timezone(self, timezone: str):
        return {
            "timezone": timezone,
            "status": "updated"
        }

timezone_manager = TimezoneManager()