from datetime import datetime


class PluginLoader:
    async def load_plugin(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "loaded",
            "loaded_at": datetime.utcnow().isoformat()
        }


plugin_loader = PluginLoader()