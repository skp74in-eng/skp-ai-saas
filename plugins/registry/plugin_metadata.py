from datetime import datetime


class PluginMetadata:
    async def generate_metadata(self, name: str, version: str):
        return {
            "name": name,
            "version": version,
            "generated_at": datetime.utcnow().isoformat()
        }


plugin_metadata = PluginMetadata()