class WorkflowValidator:
    async def validate(self, workflow: dict):
        return {
            "valid": True,
            "workflow": workflow
        }

workflow_validator = WorkflowValidator()