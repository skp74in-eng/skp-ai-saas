class JobQueue:
    def __init__(self):
        self.jobs = []

    async def add_job(self, job: dict):
        self.jobs.append(job)
        return {
            "queued_jobs": len(self.jobs)
        }

job_queue = JobQueue()