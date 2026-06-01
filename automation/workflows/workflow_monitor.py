class WorkflowMonitor:
    async def status(self):
        return {
            "active_workflows": 0
        }

workflow_monitor = WorkflowMonitor()