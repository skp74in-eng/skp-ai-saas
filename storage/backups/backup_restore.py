"""
SKP-AI Enterprise Backup Restore
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Any

from backup_utils import (
    BACKUP_ROOT,
    load_metadata,
    verify_sha256,
    decompress_file,
    validate_backup,
    log_event,
)


class BackupRestore:

    def __init__(self):

        self.backup_root = BACKUP_ROOT

    # --------------------------------------------------
    # RESTORE JSON BACKUP
    # --------------------------------------------------

    def restore_json(
        self,
        backup_file: str
    ) -> Dict[str, Any]:

        path = Path(backup_file)

        if not path.exists():
            raise FileNotFoundError(
                f"Backup not found: {backup_file}"
            )

        if not validate_backup(
            str(path)
        ):
            raise ValueError(
                "Backup validation failed"
            )

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        log_event(
            "backup_restored",
            str(path)
        )

        return data

    # --------------------------------------------------
    # RESTORE COMPRESSED BACKUP
    # --------------------------------------------------

    def restore_compressed(
        self,
        compressed_file: str
    ) -> str:

        path = Path(compressed_file)

        if not path.exists():
            raise FileNotFoundError(
                f"Compressed backup not found: {compressed_file}"
            )

        restored_file = decompress_file(
            str(path)
        )

        log_event(
            "compressed_backup_restored",
            restored_file
        )

        return restored_file

    # --------------------------------------------------
    # VERIFY BACKUP
    # --------------------------------------------------

    def verify_backup(
        self,
        backup_file: str,
        metadata_file: str
    ) -> bool:

        metadata = load_metadata(
            metadata_file
        )

        result = verify_sha256(
            backup_file,
            metadata["sha256"]
        )

        log_event(
            "backup_verification",
            {
                "file": backup_file,
                "valid": result
            }
        )

        return result

    # --------------------------------------------------
    # RESTORE WITH VALIDATION
    # --------------------------------------------------

    def restore_with_validation(
        self,
        backup_file: str,
        metadata_file: str
    ):

        verified = self.verify_backup(
            backup_file,
            metadata_file
        )

        if not verified:

            raise ValueError(
                "Backup checksum mismatch"
            )

        return self.restore_json(
            backup_file
        )

    # --------------------------------------------------
    # LIST AVAILABLE BACKUPS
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
    # GET BACKUP INFO
    # --------------------------------------------------

    def backup_info(
        self,
        backup_file: str
    ):

        path = Path(backup_file)

        if not path.exists():

            raise FileNotFoundError(
                backup_file
            )

        return {
            "name": path.name,
            "path": str(path),
            "size": path.stat().st_size,
            "created":
                path.stat().st_ctime
        }


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    restore = BackupRestore()

    print(
        restore.list_backups()
    )