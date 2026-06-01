class FileExplorer:
    async def browse(self, path: str):
        return {
            "path": path,
            "status": "opened"
        }

file_explorer = FileExplorer()