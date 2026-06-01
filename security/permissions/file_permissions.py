class FilePermissions:
    async def check_file_access(self, path: str):
        return {
            "path": path,
            "allowed": True
        }

file_permissions = FilePermissions()