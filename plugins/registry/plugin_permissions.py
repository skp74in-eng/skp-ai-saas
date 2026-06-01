class PluginPermissions:
    def __init__(self):
        self.permissions = {}

    async def grant_permission(self, plugin: str, permission: str):
        self.permissions.setdefault(plugin, []).append(permission)

        return {
            "plugin": plugin,
            "permission": permission,
            "status": "granted"
        }


plugin_permissions = PluginPermissions()