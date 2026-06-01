class PluginStore:
    def __init__(self):
        self.plugins = []

    async def add_plugin(self, plugin_data: dict):
        self.plugins.append(plugin_data)
        return {
            "status": "plugin_added",
            "plugin": plugin_data
        }

    async def get_plugins(self):
        return self.plugins


plugin_store = PluginStore()