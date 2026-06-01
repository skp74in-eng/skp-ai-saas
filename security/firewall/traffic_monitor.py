class TrafficMonitor:
    async def metrics(self):
        return {
            "traffic": "normal"
        }

traffic_monitor = TrafficMonitor()