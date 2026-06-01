class PermissionGuard:
    async def validate_permission(self, plugin: str, permission: str):
        return {
            "plugin": plugin,
            "permission": permission,
            "allowed": True
        }


permission_guard = PermissionGuard()