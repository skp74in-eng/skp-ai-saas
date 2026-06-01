class ExportMonitor:
    async def status(self):
        return {
            "exports": "running"
        }

export_monitor = ExportMonitor()