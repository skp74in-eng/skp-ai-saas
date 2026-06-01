class FileBackup:
    async def backup_files(self, source: str):
        return {
            "source": source,
            "status": "completed"
        }

file_backup = FileBackup()