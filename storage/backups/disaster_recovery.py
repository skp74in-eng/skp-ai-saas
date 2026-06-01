"""
SKP-AI Enterprise Disaster Recovery System
"""

import os
from datetime import datetime
from typing import Dict, Any, List

from backup_restore import BackupRestore
from backup_validator import BackupValidator
from backup_utils import (
    get_backup_path,
    log_event
)


class DisasterRecovery:

    def __init__(self):

        self.restorer = BackupRestore()
        self.validator = BackupValidator()
        self.backup_dir = get_backup_path()

    def list_recovery_points(self) -> List[Dict]:

        recovery_points = []

        if not os.path.exists(self.backup_dir):
            return recovery_points

        for file in os.listdir(self.backup_dir):

            full_path = os.path.join(
                self.backup_dir,
                file
            )

            if not os.path.isfile(full_path):
                continue

            recovery_points.append({
                "file": file,
                "path": full_path,
                "size": os.path.getsize(full_path),
                "modified": datetime.fromtimestamp(
                    os.path.getmtime(full_path)
                ).isoformat()
            })

        recovery_points.sort(
            key=lambda x: x["modified"],
            reverse=True
        )

        return recovery_points

    def get_latest_backup(self):

        backups = self.list_recovery_points()

        if not backups:
            return None

        return backups[0]

    def recover_latest(self):

        latest = self.get_latest_backup()

        if not latest:
            return {
                "success": False,
                "message": "No backup available"
            }

        restored_data = self.restorer.restore(
            latest["file"]
        )

        return {
            "success": True,
            "backup": latest["file"],
            "data": restored_data
        }

    def recover_specific(
        self,
        backup_name: str
    ):

        restored_data = self.restorer.restore(
            backup_name
        )

        return {
            "success": True,
            "backup": backup_name,
            "data": restored_data
        }

    def emergency_restore(self):

        try:

            latest = self.get_latest_backup()

            if not latest:
                raise Exception(
                    "No recovery point found"
                )

            data = self.restorer.restore(
                latest["file"]
            )

            valid = self.validator.validate(
                data
            )

            if not valid:
                raise Exception(
                    "Backup validation failed"
                )

            log_event(
                "emergency_restore_success",
                latest["file"]
            )

            return {
                "status": "success",
                "backup": latest["file"]
            }

        except Exception as e:

            log_event(
                "emergency_restore_failed",
                str(e)
            )

            return {
                "status": "failed",
                "error": str(e)
            }

    def recovery_report(self):

        backups = self.list_recovery_points()

        return {
            "generated_at":
                datetime.utcnow().isoformat(),
            "total_recovery_points":
                len(backups),
            "latest_backup":
                backups[0]["file"]
                if backups else None,
            "recovery_points":
                backups
        }

    def verify_recovery_point(
        self,
        backup_name: str
    ):

        try:

            data = self.restorer.restore(
                backup_name
            )

            return self.validator.validate(
                data
            )

        except Exception:

            return False

    def test_disaster_recovery(self):

        latest = self.get_latest_backup()

        if not latest:
            return False

        return self.verify_recovery_point(
            latest["file"]
        )


if __name__ == "__main__":

    recovery = DisasterRecovery()

    print(
        recovery.recovery_report()
    )