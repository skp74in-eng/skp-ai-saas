class AdminPermissions:
    async def get_admin_permissions(self):
        return {
            "permissions": ["admin"]
        }

admin_permissions = AdminPermissions()