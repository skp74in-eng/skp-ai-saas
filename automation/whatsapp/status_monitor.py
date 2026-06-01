class StatusMonitor:
    async def monitor(self):
        return {
            "status": "monitoring"
        }

status_monitor = StatusMonitor()