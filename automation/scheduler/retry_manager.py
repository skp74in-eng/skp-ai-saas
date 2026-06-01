class RetryManager:
    async def retry(self, job_id: str):
        return {
            "job_id": job_id,
            "status": "retry_requested"
        }

retry_manager = RetryManager()