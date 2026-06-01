class IncrementalBackup:
    async def run(self):
        return {
            "type": "incremental",
            "status": "completed"
        }

incremental_backup = IncrementalBackup()