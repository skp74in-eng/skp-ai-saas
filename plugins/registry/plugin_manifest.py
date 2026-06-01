class PluginManifest:
    async def create_manifest(self, plugin_name: str):
        return {
            "plugin": plugin_name,
            "manifest_version": "1.0",
            "entry_point": "main.py"
        }


plugin_manifest = PluginManifest()