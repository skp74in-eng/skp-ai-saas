"""
SKP-AI Enterprise Backup Validator
"""

from __future__ import annotations

from pathlib import Path
from datetime import datetime
from typing import Dict, Any

from backup_utils import (
    validate_backup,
    verify_sha256,
    load_metadata,
    file_size_mb,
    log_event,
)


class BackupValidator:

    # --------------------------------------------------
    # BASIC VALIDATION
    # --------------------------------------------------

    def validate_file(
        self,
        backup_file: str
    ) -> bool:

        result = validate_backup(
            backup_file
        )

        log_event(
            "backup_file_validation",
            {
                "file": backup_file,
                "valid": result
            }
        )

        return result

    # --------------------------------------------------
    # CHECKSUM VALIDATION
    # --------------------------------------------------

    def validate_checksum(
        self,
        backup_file: str,
        expected_hash: str
    ) -> bool:

        result = verify_sha256(
            backup_file,
            expected_hash
        )

        log_event(
            "checksum_validation",
            {
                "file": backup_file,
                "valid": result
            }
        )

        return result

    # --------------------------------------------------
    # METADATA VALIDATION
    # --------------------------------------------------

    def validate_metadata(
        self,
        metadata_file: str
    ) -> bool:

        try:

            metadata = load_metadata(
                metadata_file
            )

            required_fields = [
                "backup_name",
                "backup_type",
                "created_at",
                "file_path",
                "size_mb",
                "sha256"
            ]

            for field in required_fields:

                if field not in metadata:

                    log_event(
                        "metadata_validation_failed",
                        f"Missing field: {field}"
                    )

                    return False

            return True

        except Exception as error:

            log_event(
                "metadata_validation_error",
                str(error)
            )

            return False

    # --------------------------------------------------
    # FULL VALIDATION
    # --------------------------------------------------

    def full_validation(
        self,
        backup_file: str,
        metadata_file: str
    ) -> Dict[str, Any]:

        result = {
            "file_valid": False,
            "metadata_valid": False,
            "checksum_valid": False,
            "overall_valid": False
        }

        try:

            result["file_valid"] = (
                self.validate_file(
                    backup_file
                )
            )

            result["metadata_valid"] = (
                self.validate_metadata(
                    metadata_file
                )
            )

            if result["metadata_valid"]:

                metadata = load_metadata(
                    metadata_file
                )

                result["checksum_valid"] = (
                    self.validate_checksum(
                        backup_file,
                        metadata["sha256"]
                    )
                )

            result["overall_valid"] = all([
                result["file_valid"],
                result["metadata_valid"],
                result["checksum_valid"]
            ])

            log_event(
                "full_validation_completed",
                result
            )

            return result

        except Exception as error:

            log_event(
                "full_validation_failed",
                str(error)
            )

            return result

    # --------------------------------------------------
    # BACKUP HEALTH
    # --------------------------------------------------

    def backup_health(
        self,
        backup_file: str
    ) -> Dict[str, Any]:

        file = Path(backup_file)

        if not file.exists():

            raise FileNotFoundError(
                backup_file
            )

        created = datetime.fromtimestamp(
            file.stat().st_ctime
        )

        age_days = (
            datetime.utcnow() - created
        ).days

        return {
            "file": file.name,
            "size_mb": file_size_mb(
                str(file)
            ),
            "created": created.isoformat(),
            "age_days": age_days,
            "exists": True
        }

    # --------------------------------------------------
    # COMPRESSED FILE CHECK
    # --------------------------------------------------

    def validate_compressed_backup(
        self,
        backup_file: str
    ) -> bool:

        path = Path(
            backup_file
        )

        if not path.exists():
            return False

        valid_extensions = [
            ".gz",
            ".zip",
            ".tar"
        ]

        result = (
            path.suffix.lower()
            in valid_extensions
        )

        log_event(
            "compressed_backup_validation",
            {
                "file": backup_file,
                "valid": result
            }
        )

        return result


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    validator = BackupValidator()

    print(
        "Backup Validator Ready"
    )