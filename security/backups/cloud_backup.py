class CloudBackup:
    async def upload_backup(self, provider: str):
        return {
            "provider": provider,
            "status": "uploaded"
        }

cloud_backup = CloudBackup()