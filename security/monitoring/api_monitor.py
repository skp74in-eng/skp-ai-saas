class APIMonitor:
    async def monitor(self):
        return {
            "api": "healthy"
        }

api_monitor = APIMonitor()