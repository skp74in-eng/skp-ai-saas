import shutil
from datetime import datetime


class BackupService:

    @staticmethod
    def create_backup(source: str, destination: str):

        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")

        backup_path = f"{destination}/backup_{timestamp}"

        shutil.copytree(source, backup_path)

        return backup_path