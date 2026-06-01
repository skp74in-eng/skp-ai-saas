class DesktopMonitor:
    async def status(self):
        return {
            "cpu": "normal",
            "memory": "normal"
        }

desktop_monitor = DesktopMonitor()