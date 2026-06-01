from datetime import datetime


class PluginUpdater:
    async def update_plugin(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "updated",
            "updated_at": datetime.utcnow().isoformat()
        }


plugin_updater = PluginUpdater()