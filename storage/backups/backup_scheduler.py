"""
SKP-AI Enterprise Backup Scheduler
"""

from __future__ import annotations

import threading
import time
from datetime import datetime, timedelta
from typing import Dict, Any

from backup_manager import BackupManager
from backup_utils import log_event


class BackupScheduler:

    def __init__(
        self,
        interval_seconds: int = 3600
    ):

        self.interval_seconds = interval_seconds

        self.manager = BackupManager()

        self.running = False

        self.thread = None

        self.last_run = None

        self.next_run = None

        self.total_runs = 0

    # --------------------------------------------------
    # START
    # --------------------------------------------------

    def start(self):

        if self.running:
            return

        self.running = True

        self.next_run = (
            datetime.utcnow()
            + timedelta(
                seconds=self.interval_seconds
            )
        )

        self.thread = threading.Thread(
            target=self._scheduler_loop,
            daemon=True
        )

        self.thread.start()

        log_event(
            "scheduler_started",
            {
                "interval_seconds":
                self.interval_seconds
            }
        )

    # --------------------------------------------------
    # LOOP
    # --------------------------------------------------

    def _scheduler_loop(self):

        while self.running:

            try:

                backup_name = (
                    f"scheduled_backup_"
                    f"{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
                )

                self.manager.create_json_backup(
                    {
                        "type": "scheduled",
                        "generated_by": "scheduler",
                        "created_at":
                        datetime.utcnow().isoformat()
                    },
                    backup_name
                )

                self.last_run = datetime.utcnow()

                self.next_run = (
                    self.last_run +
                    timedelta(
                        seconds=self.interval_seconds
                    )
                )

                self.total_runs += 1

                log_event(
                    "scheduled_backup_completed",
                    {
                        "backup": backup_name,
                        "run_count":
                        self.total_runs
                    }
                )

            except Exception as error:

                log_event(
                    "scheduled_backup_failed",
                    str(error)
                )

            time.sleep(
                self.interval_seconds
            )

    # --------------------------------------------------
    # STOP
    # --------------------------------------------------

    def stop(self):

        self.running = False

        log_event(
            "scheduler_stopped",
            {
                "total_runs":
                self.total_runs
            }
        )

    # --------------------------------------------------
    # STATUS
    # --------------------------------------------------

    def status(self) -> Dict[str, Any]:

        return {
            "running": self.running,
            "interval_seconds":
                self.interval_seconds,
            "last_run":
                str(self.last_run)
                if self.last_run else None,
            "next_run":
                str(self.next_run)
                if self.next_run else None,
            "total_runs":
                self.total_runs
        }

    # --------------------------------------------------
    # UPDATE INTERVAL
    # --------------------------------------------------

    def update_interval(
        self,
        seconds: int
    ):

        self.interval_seconds = seconds

        log_event(
            "scheduler_interval_updated",
            seconds
        )


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    scheduler = BackupScheduler(
        interval_seconds=30
    )

    scheduler.start()

    print(
        "Backup Scheduler Started..."
    )

    try:

        while True:

            time.sleep(5)

            print(
                scheduler.status()
            )

    except KeyboardInterrupt:

        scheduler.stop()

        print(
            "Scheduler Stopped"
        )