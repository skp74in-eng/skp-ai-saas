class SchedulerMonitor:
    async def metrics(self):
        return {
            "active_jobs": 0,
            "failed_jobs": 0
        }

scheduler_monitor = SchedulerMonitor()