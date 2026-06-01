class BackupUtils:
    async def health_check(self):
        return {
            "backup_system": "healthy"
        }

backup_utils = BackupUtils()