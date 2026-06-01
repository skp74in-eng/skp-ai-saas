class FileUtils:
    async def read_file(self, path: str):
        return {"file": path, "status": "read"}


file_utils = FileUtils()