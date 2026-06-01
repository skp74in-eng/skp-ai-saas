class PermissionCache:
    async def cache_permissions(self, user_id: str):
        return {
            "user": user_id,
            "cached": True
        }

permission_cache = PermissionCache()