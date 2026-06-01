"""
SKP-AI Enterprise Cloud Backup Manager
"""

import os
import uuid
from typing import Dict, Any, List

from backup_utils import (
    get_timestamp,
    log_event,
    write_json,
    read_json,
    ensure_directory
)


class CloudBackup:

    def __init__(self):

        self.cloud_root = ensure_directory(
            os.path.join(
                os.path.dirname(__file__),
                "cloud_storage"
            )
        )

        self.metadata_file = os.path.join(
            self.cloud_root,
            "cloud_backups.json"
        )

        if not os.path.exists(self.metadata_file):
            write_json(self.metadata_file, [])

    def _load_metadata(self) -> List[Dict]:

        return read_json(
            self.metadata_file,
            default=[]
        )

    def _save_metadata(self, data):

        write_json(
            self.metadata_file,
            data
        )

    def upload(self, file_path: str) -> Dict[str, Any]:

        if not os.path.exists(file_path):
            raise FileNotFoundError(file_path)

        backup_id = str(uuid.uuid4())

        cloud_url = (
            f"https://cloud.skp-ai.local/"
            f"{backup_id}"
        )

        file_size = os.path.getsize(file_path)

        metadata = {
            "backup_id": backup_id,
            "file_name": os.path.basename(file_path),
            "file_path": file_path,
            "cloud_url": cloud_url,
            "size": file_size,
            "uploaded_at": get_timestamp(),
            "status": "uploaded"
        }

        records = self._load_metadata()
        records.append(metadata)
        self._save_metadata(records)

        log_event(
            "cloud_backup_uploaded",
            cloud_url
        )

        return metadata

    def download(self, cloud_url: str) -> Dict[str, Any]:

        records = self._load_metadata()

        for record in records:

            if record["cloud_url"] == cloud_url:

                log_event(
                    "cloud_backup_downloaded",
                    cloud_url
                )

                return {
                    "status": "success",
                    "file_path": record["file_path"],
                    "metadata": record
                }

        raise FileNotFoundError(
            "Cloud backup not found"
        )

    def list_backups(self):

        return self._load_metadata()

    def get_backup(self, backup_id: str):

        records = self._load_metadata()

        for record in records:

            if record["backup_id"] == backup_id:
                return record

        return None

    def delete_backup(self, backup_id: str):

        records = self._load_metadata()

        new_records = [
            item
            for item in records
            if item["backup_id"] != backup_id
        ]

        self._save_metadata(new_records)

        log_event(
            "cloud_backup_deleted",
            backup_id
        )

        return True

    def verify_backup(self, backup_id: str):

        backup = self.get_backup(backup_id)

        if not backup:
            return False

        return os.path.exists(
            backup["file_path"]
        )

    def backup_statistics(self):

        records = self._load_metadata()

        total_size = sum(
            item.get("size", 0)
            for item in records
        )

        return {
            "total_backups": len(records),
            "total_storage_bytes": total_size,
            "cloud_provider": "SKP-AI Cloud",
            "last_sync": get_timestamp()
        }


if __name__ == "__main__":

    cloud = CloudBackup()

    print(
        cloud.backup_statistics()
    )