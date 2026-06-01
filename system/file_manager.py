from datetime import datetime


class FileManager:
    async def create_file(self, path: str):
        return {
            "file": path,
            "status": "created",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def delete_file(self, path: str):
        return {
            "file": path,
            "status": "deleted"
        }


file_manager = FileManager()