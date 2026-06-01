from datetime import datetime

class WorkflowScheduler:
    async def schedule(self, workflow_id: str):
        return {
            "workflow_id": workflow_id,
            "scheduled_at": datetime.utcnow().isoformat()
        }

workflow_scheduler = WorkflowScheduler()