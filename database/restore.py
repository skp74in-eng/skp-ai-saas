import os
import shutil

DATABASE_FILE = "skp_ai.db"


def restore_backup(backup_path: str):
    if not os.path.exists(backup_path):
        return {
            "status": "error",
            "message": "Backup file not found",
        }

    shutil.copy2(backup_path, DATABASE_FILE)

    return {
        "status": "success",
        "message": "Database restored successfully",
    }


if __name__ == "__main__":
    path = input("Enter backup file path: ")

    result = restore_backup(path)

    print(result)