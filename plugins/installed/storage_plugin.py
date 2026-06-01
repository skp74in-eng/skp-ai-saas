from datetime import datetime


class SchedulerPlugin:
    def __init__(self):
        self.name = "Scheduler Plugin"

    async def schedule_job(self, job_name: str, run_time: str):
        return {
            "job": job_name,
            "run_time": run_time,
            "status": "scheduled",
            "created_at": datetime.utcnow().isoformat()
        }


plugin = SchedulerPlugin()