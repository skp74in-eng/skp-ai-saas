from datetime import datetime


class BackupPlugin:
    def __init__(self):
        self.name = "Backup Plugin"

    async def create_backup(self, source: str):
        return {
            "source": source,
            "status": "backup_created",
            "created_at": datetime.utcnow().isoformat()
        }


plugin = BackupPlugin()