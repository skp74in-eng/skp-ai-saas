class PermissionSync:
    async def synchronize(self):
        return {
            "sync": "completed"
        }

permission_sync = PermissionSync()