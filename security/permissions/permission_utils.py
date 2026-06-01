class PermissionUtils:
    async def health_check(self):
        return {
            "permissions": "healthy"
        }

permission_utils = PermissionUtils()