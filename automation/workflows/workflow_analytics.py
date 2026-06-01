class WorkflowAnalytics:
    async def overview(self):
        return {
            "total_runs": 0,
            "success_rate": 100
        }

workflow_analytics = WorkflowAnalytics()