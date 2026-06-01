class DatabaseBackup:
    async def create_backup(self, database_name: str):
        return {
            "database": database_name,
            "backup_status": "completed"
        }

database_backup = DatabaseBackup()