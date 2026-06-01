class WorkflowRunner:
    async def run(self, workflow_id: str):
        return {
            "workflow_id": workflow_id,
            "status": "running"
        }

workflow_runner = WorkflowRunner()