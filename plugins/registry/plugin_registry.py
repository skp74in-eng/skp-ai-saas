class PluginRegistry:
    def __init__(self):
        self.plugins = {}

    async def register_plugin(self, name: str, metadata: dict):
        self.plugins[name] = metadata

        return {
            "status": "registered",
            "plugin": name
        }

    async def get_plugins(self):
        return self.plugins


plugin_registry = PluginRegistry()