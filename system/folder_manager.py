class FolderManager:
    async def create_folder(self, path: str):
        return {
            "folder": path,
            "status": "created"
        }

    async def delete_folder(self, path: str):
        return {
            "folder": path,
            "status": "deleted"
        }


folder_manager = FolderManager()