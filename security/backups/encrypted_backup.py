class EncryptedBackup:
    async def encrypt(self, backup_id: str):
        return {
            "backup": backup_id,
            "encrypted": True
        }

encrypted_backup = EncryptedBackup()