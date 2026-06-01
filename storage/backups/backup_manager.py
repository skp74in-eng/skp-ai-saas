"""
SKP-AI Enterprise Backup Manager
"""

from pathlib import Path
from datetime import datetime
import json
import shutil

from backup_utils import (
    BACKUP_ROOT,
    DATABASE_DIR,
    FILES_DIR,
    create_metadata,
    save_metadata,
    validate_backup,
    compress_file,
    cleanup_old_backups,
    log_event,
)


class BackupManager:

    def __init__(self):

        self.backup_root = BACKUP_ROOT

    # --------------------------------------------------
    # JSON BACKUP
    # --------------------------------------------------

    def create_json_backup(
        self,
        data: dict,
        backup_name: str = "backup"
    ) -> str:

        timestamp = datetime.utcnow().strftime(
            "%Y%m%d_%H%M%S"
        )

        backup_file = (
            FILES_DIR /
            f"{backup_name}_{timestamp}.json"
        )

        with open(
            backup_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

        metadata = create_metadata(
            backup_name=backup_name,
            backup_type="json",
            file_path=str(backup_file)
        )

        metadata_file = str(
            backup_file
        ) + ".meta.json"

        save_metadata(
            metadata,
            metadata_file
        )

        log_event(
            "backup_created",
            str(backup_file)
        )

        return str(backup_file)

    # --------------------------------------------------
    # DATABASE BACKUP
    # --------------------------------------------------

    def backup_database(
        self,
        db_file: str
    ) -> str:

        source = Path(db_file)

        if not source.exists():
            raise FileNotFoundError(
                f"Database not found: {db_file}"
            )

        timestamp = datetime.utcnow().strftime(
            "%Y%m%d_%H%M%S"
        )

        target = (
            DATABASE_DIR /
            f"{source.stem}_{timestamp}.db"
        )

        shutil.copy2(
            source,
            target
        )

        log_event(
            "database_backup_created",
            str(target)
        )

        return str(target)

    # --------------------------------------------------
    # COMPRESS BACKUP
    # --------------------------------------------------

    def compress_backup(
        self,
        backup_file: str
    ) -> str:

        compressed = compress_file(
            backup_file
        )

        log_event(
            "backup_compressed",
            compressed
        )

        return compressed

    # --------------------------------------------------
    # VALIDATE BACKUP
    # --------------------------------------------------

    def validate(
        self,
        backup_file: str
    ) -> bool:

        result = validate_backup(
            backup_file
        )

        log_event(
            "backup_validation",
            {
                "file": backup_file,
                "valid": result
            }
        )

        return result

    # --------------------------------------------------
    # LIST BACKUPS
    # --------------------------------------------------

    def list_backups(self):

        backups = []

        for file in self.backup_root.rglob("*"):

            if file.is_file():

                backups.append({
                    "name": file.name,
                    "path": str(file),
                    "size": file.stat().st_size
                })

        return backups

    # --------------------------------------------------
    # DELETE BACKUP
    # --------------------------------------------------

    def delete_backup(
        self,
        backup_path: str
    ) -> bool:

        file = Path(
            backup_path
        )

        if not file.exists():
            return False

        file.unlink()

        log_event(
            "backup_deleted",
            backup_path
        )

        return True

    # --------------------------------------------------
    # CLEANUP
    # --------------------------------------------------

    def cleanup(
        self,
        keep_last: int = 10
    ):

        cleanup_old_backups(
            str(self.backup_root),
            keep_last
        )

        log_event(
            "backup_cleanup_completed",
            keep_last
        )


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    manager = BackupManager()

    backup = manager.create_json_backup(
        {
            "name": "SKP-AI",
            "version": "1.0"
        },
        "system_backup"
    )

    print(
        "Backup Created:",
        backup
    )

    print(
        manager.list_backups()
    )