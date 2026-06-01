import os
from uuid import uuid4


class StorageService:

    BASE_DIR = "storage"

    @staticmethod
    def save_file(file):

        os.makedirs(StorageService.BASE_DIR, exist_ok=True)

        filename = f"{uuid4()}_{file.filename}"

        filepath = os.path.join(
            StorageService.BASE_DIR,
            filename
        )

        with open(filepath, "wb") as f:
            f.write(file.file.read())

        return filepath