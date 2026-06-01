class PluginDiscovery:
    async def discover_plugins(self):
        return {
            "plugins_found": [],
            "status": "scan_completed"
        }


plugin_discovery = PluginDiscovery()