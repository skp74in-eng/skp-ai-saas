from datetime import datetime


class HotReload:
    async def reload_plugin(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "status": "reloaded",
            "reloaded_at": datetime.utcnow().isoformat()
        }


hot_reload = HotReload()