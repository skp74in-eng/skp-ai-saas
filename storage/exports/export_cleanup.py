class ExportCleanup:
    async def cleanup(self):
        return {
            "cleanup": "done"
        }

export_cleanup = ExportCleanup()