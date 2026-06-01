class WorkflowPermissions:
    async def validate_workflow(self, workflow_id: str):
        return {
            "workflow": workflow_id,
            "allowed": True
        }

workflow_permissions = WorkflowPermissions()