from datetime import datetime


class PluginInstaller:
    async def install_plugin(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "installed",
            "installed_at": datetime.utcnow().isoformat()
        }


plugin_installer = PluginInstaller()