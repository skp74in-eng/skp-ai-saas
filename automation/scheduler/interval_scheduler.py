class IntervalScheduler:
    async def schedule(self, seconds: int):
        return {
            "interval": seconds,
            "status": "scheduled"
        }

interval_scheduler = IntervalScheduler()