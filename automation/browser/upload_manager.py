class UploadManager:
    async def upload(self, filepath: str):
        return {"file": filepath, "status": "uploaded"}

upload_manager = UploadManager()