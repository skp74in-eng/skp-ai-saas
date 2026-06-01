class UploadCleanup:
    async def cleanup(self):
        return {
            "cleanup": "completed"
        }

upload_cleanup = UploadCleanup()