from datetime import datetime


class PluginUninstaller:
    async def uninstall_plugin(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "uninstalled",
            "removed_at": datetime.utcnow().isoformat()
        }


plugin_uninstaller = PluginUninstaller()