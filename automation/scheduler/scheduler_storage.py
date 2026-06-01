class SchedulerStorage:
    async def save(self, data: dict):
        return {
            "status": "saved"
        }

scheduler_storage = SchedulerStorage()