class ExportScheduler:
    async def schedule(self, job_name: str):
        return {
            "job": job_name,
            "scheduled": True
        }

export_scheduler = ExportScheduler()