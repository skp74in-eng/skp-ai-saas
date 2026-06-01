class InboxMonitor:
    async def monitor(self):
        return {
            "status": "monitoring"
        }


inbox_monitor = InboxMonitor()