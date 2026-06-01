class SystemHealth:
    async def check(self):
        return {
            "status": "healthy"
        }

system_health = SystemHealth()