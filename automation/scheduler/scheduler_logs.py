class SchedulerLogs:
    async def write_log(self, message: str):
        return {
            "logged": True,
            "message": message
        }

scheduler_logs = SchedulerLogs()