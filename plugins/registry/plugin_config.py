class PluginConfig:
    def __init__(self):
        self.configurations = {}

    async def save_config(self, plugin: str, config: dict):
        self.configurations[plugin] = config

        return {
            "plugin": plugin,
            "status": "config_saved"
        }


plugin_config = PluginConfig()