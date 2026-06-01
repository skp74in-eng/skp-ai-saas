from pathlib import Path

class FileManager:
    @staticmethod
    def exists(path: str):
        return Path(path).exists()

    @staticmethod
    def create_directory(path: str):
        Path(path).mkdir(parents=True, exist_ok=True)

file_manager = FileManager()