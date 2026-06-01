"""
SKP-AI Enterprise Backup Logging System
"""

import os
import json
from datetime import datetime
from typing import List, Dict, Any

from backup_utils import (
    get_backup_path,
    ensure_directory
)


class BackupLogger:

    def __init__(self):

        self.logs_dir = ensure_directory(
            os.path.join(
                get_backup_path(),
                "logs"
            )
        )

        self.log_file = os.path.join(
            self.logs_dir,
            "backup_logs.json"
        )

    def write_log(
        self,
        event: str,
        detail: Any,
        level: str = "INFO"
    ):

        record = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level.upper(),
            "event": event,
            "detail": detail
        }

        with open(
            self.log_file,
            "a",
            encoding="utf-8"
        ) as f:

            f.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                )
                + "\n"
            )

        return record

    def info(self, event, detail):

        return self.write_log(
            event,
            detail,
            "INFO"
        )

    def warning(self, event, detail):

        return self.write_log(
            event,
            detail,
            "WARNING"
        )

    def error(self, event, detail):

        return self.write_log(
            event,
            detail,
            "ERROR"
        )

    def read_logs(self) -> List[Dict]:

        if not os.path.exists(
            self.log_file
        ):
            return []

        logs = []

        with open(
            self.log_file,
            "r",
            encoding="utf-8"
        ) as f:

            for line in f:

                line = line.strip()

                if not line:
                    continue

                try:
                    logs.append(
                        json.loads(line)
                    )
                except Exception:
                    pass

        return logs

    def get_logs_by_level(
        self,
        level: str
    ):

        level = level.upper()

        return [
            log
            for log in self.read_logs()
            if log.get("level") == level
        ]

    def search_logs(
        self,
        keyword: str
    ):

        keyword = keyword.lower()

        return [
            log
            for log in self.read_logs()
            if keyword
            in json.dumps(log).lower()
        ]

    def recent_logs(
        self,
        limit: int = 50
    ):

        return self.read_logs()[-limit:]

    def clear_logs(self):

        with open(
            self.log_file,
            "w",
            encoding="utf-8"
        ) as f:
            f.write("")

        return True

    def statistics(self):

        logs = self.read_logs()

        return {
            "total_logs": len(logs),
            "info_logs": len(
                self.get_logs_by_level(
                    "INFO"
                )
            ),
            "warning_logs": len(
                self.get_logs_by_level(
                    "WARNING"
                )
            ),
            "error_logs": len(
                self.get_logs_by_level(
                    "ERROR"
                )
            )
        }


logger = BackupLogger()


def write_log(
    event,
    detail,
    level="INFO"
):
    return logger.write_log(
        event,
        detail,
        level
    )


if __name__ == "__main__":

    logger.info(
        "backup_created",
        "database_backup.zip"
    )

    logger.warning(
        "backup_size_large",
        "5GB"
    )

    logger.error(
        "backup_failed",
        "disk_full"
    )

    print(
        logger.statistics()
    )