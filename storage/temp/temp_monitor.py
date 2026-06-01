class TempMonitor:
    async def monitor(self):
        return {
            "temp_system": "running",
            "usage": "normal"
        }

temp_monitor = TempMonitor()