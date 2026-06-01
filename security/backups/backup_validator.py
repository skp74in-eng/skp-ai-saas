class BackupValidator:
    async def validate(self, backup_id: str):
        return {
            "backup": backup_id,
            "valid": True
        }

backup_validator = BackupValidator()