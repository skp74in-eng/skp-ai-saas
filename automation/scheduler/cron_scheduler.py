class CronScheduler:
    async def register(self, cron_expression: str):
        return {
            "cron": cron_expression,
            "status": "registered"
        }

cron_scheduler = CronScheduler()