class PluginVersions:
    def __init__(self):
        self.versions = {}

    async def add_version(self, plugin: str, version: str):
        self.versions[plugin] = version
        return {
            "plugin": plugin,
            "version": version
        }


plugin_versions = PluginVersions()