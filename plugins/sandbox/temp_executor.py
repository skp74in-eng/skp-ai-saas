from datetime import datetime


class TempExecutor:
    async def execute_temp(self, task_name: str):
        return {
            "task": task_name,
            "status": "executed",
            "timestamp": datetime.utcnow().isoformat()
        }


temp_executor = TempExecutor()