from datetime import datetime


class PluginExecutor:
    async def execute_plugin(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "executed",
            "executed_at": datetime.utcnow().isoformat()
        }


plugin_executor = PluginExecutor()