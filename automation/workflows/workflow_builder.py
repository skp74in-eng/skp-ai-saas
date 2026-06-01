class WorkflowBuilder:
    async def create_workflow(self, name: str):
        return {
            "workflow": name,
            "status": "created"
        }

workflow_builder = WorkflowBuilder()