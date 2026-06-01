class BackupRestore:
    async def restore(self, backup_id: str):
        return {
            "backup": backup_id,
            "status": "restored"
        }

backup_restore = BackupRestore()