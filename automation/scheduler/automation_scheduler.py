class AutomationScheduler:
    async def schedule_workflow(self, workflow_name: str):
        return {
            "workflow": workflow_name,
            "status": "scheduled"
        }

automation_scheduler = AutomationScheduler()