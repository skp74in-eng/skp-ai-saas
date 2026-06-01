class PluginRouter:
    async def route(self, plugin: str, action: str):
        return {
            "plugin": plugin,
            "action": action,
            "status": "routed"
        }


plugin_router = PluginRouter()