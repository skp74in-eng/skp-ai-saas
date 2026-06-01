"""
SKP-AI Enterprise Backup Monitor
"""

import os
from datetime import datetime
from typing import Dict, Any

from backup_utils import (
    get_backup_path,
    get_file_size,
    format_file_size,
    log_event
)


class BackupMonitor:

    def __init__(self):
        self.backup_dir = get_backup_path()

    def get_backup_files(self):

        files = []

        for file in os.listdir(self.backup_dir):

            full_path = os.path.join(
                self.backup_dir,
                file
            )

            if os.path.isfile(full_path):

                files.append(
                    {
                        "name": file,
                        "path": full_path,
                        "size": os.path.getsize(full_path),
                        "modified": os.path.getmtime(full_path)
                    }
                )

        return sorted(
            files,
            key=lambda x: x["modified"],
            reverse=True
        )

    def get_status(self) -> Dict[str, Any]:

        backups = self.get_backup_files()

        latest = backups[0] if backups else None

        total_size = sum(
            item["size"]
            for item in backups
        )

        return {
            "total_backups": len(backups),
            "latest_backup":
                latest["name"]
                if latest else None,
            "latest_backup_time":
                datetime.fromtimestamp(
                    latest["modified"]
                ).isoformat()
                if latest else None,
            "total_storage":
                format_file_size(total_size),
            "status":
                "healthy"
                if backups else "warning"
        }

    def storage_report(self):

        backups = self.get_backup_files()

        return [
            {
                "file": item["name"],
                "size":
                    format_file_size(
                        item["size"]
                    ),
                "modified":
                    datetime.fromtimestamp(
                        item["modified"]
                    ).isoformat()
            }
            for item in backups
        ]

    def health_check(self):

        status = self.get_status()

        if status["total_backups"] == 0:

            return {
                "healthy": False,
                "message":
                    "No backups found"
            }

        return {
            "healthy": True,
            "message":
                "Backup system operational"
        }

    def monitor_summary(self):

        summary = {
            "status": self.get_status(),
            "health": self.health_check(),
            "files": self.storage_report()
        }

        log_event(
            "backup_monitor_checked",
            summary["status"]
        )

        return summary

    def latest_backup_info(self):

        backups = self.get_backup_files()

        if not backups:
            return None

        latest = backups[0]

        return {
            "name": latest["name"],
            "size":
                format_file_size(
                    latest["size"]
                ),
            "modified":
                datetime.fromtimestamp(
                    latest["modified"]
                ).isoformat()
        }

    def total_storage_usage(self):

        backups = self.get_backup_files()

        total = sum(
            item["size"]
            for item in backups
        )

        return {
            "bytes": total,
            "formatted":
                format_file_size(total)
        }


if __name__ == "__main__":

    monitor = BackupMonitor()

    print(
        monitor.monitor_summary()
    )