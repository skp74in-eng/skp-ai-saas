class UploadRouter:
    async def route(self, file_type: str):
        return {
            "type": file_type,
            "destination": "default_storage"
        }

upload_router = UploadRouter()