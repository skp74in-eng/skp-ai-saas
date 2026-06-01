from datetime import datetime


class ExecutionMonitor:
    async def monitor_execution(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "running",
            "timestamp": datetime.utcnow().isoformat()
        }


execution_monitor = ExecutionMonitor()