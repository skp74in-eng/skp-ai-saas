import os
import shutil
from datetime import datetime

BACKUP_DIR = "backups"
DATABASE_FILE = "skp_ai.db"


def create_backup():
    os.makedirs(BACKUP_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_filename = f"backup_{timestamp}.db"

    backup_path = os.path.join(BACKUP_DIR, backup_filename)

    shutil.copy2(DATABASE_FILE, backup_path)

    return {
        "status": "success",
        "backup_file": backup_path,
    }


if __name__ == "__main__":
    result = create_backup()
    print(result)