class WorkflowRecorder:
    async def record_workflow(self, workflow_name: str):
        return {
            "workflow": workflow_name,
            "status": "recorded"
        }

workflow_recorder = WorkflowRecorder()