class PerformanceMonitor:
    async def metrics(self):
        return {
            "cpu": 0,
            "memory": 0
        }

performance_monitor = PerformanceMonitor()