class WorkflowStorage:
    async def save(self, workflow: dict):
        return {
            "status": "saved"
        }

workflow_storage = WorkflowStorage()