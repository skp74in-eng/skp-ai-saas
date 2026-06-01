class UploadUtils:
    async def health_check(self):
        return {
            "upload_system": "healthy"
        }

upload_utils = UploadUtils()