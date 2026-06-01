"""
SKP-AI Enterprise Backup Utilities
=================================
Common utilities for backup system.
"""

from __future__ import annotations

import os
import json
import gzip
import shutil
import hashlib
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List

# --------------------------------------------------
# PATHS
# --------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent
BACKUP_ROOT = ROOT_DIR

DATABASE_DIR = BACKUP_ROOT / "databases"
FILES_DIR = BACKUP_ROOT / "files"
PLUGINS_DIR = BACKUP_ROOT / "plugins"
WORKFLOWS_DIR = BACKUP_ROOT / "workflows"
AI_MODELS_DIR = BACKUP_ROOT / "ai_models"
VECTOR_DB_DIR = BACKUP_ROOT / "vector_db"
AUTOMATION_DIR = BACKUP_ROOT / "automation"
VOICE_DIR = BACKUP_ROOT / "voice"

LOG_FILE = BACKUP_ROOT / "backup_system.log"

# --------------------------------------------------
# LOGGER
# --------------------------------------------------

logger = logging.getLogger("backup_utils")

if not logger.handlers:
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)


# --------------------------------------------------
# DIRECTORY MANAGEMENT
# --------------------------------------------------

def ensure_directories() -> None:
    """
    Create backup directories if missing.
    """

    directories = [
        DATABASE_DIR,
        FILES_DIR,
        PLUGINS_DIR,
        WORKFLOWS_DIR,
        AI_MODELS_DIR,
        VECTOR_DB_DIR,
        AUTOMATION_DIR,
        VOICE_DIR,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# TIMESTAMP
# --------------------------------------------------

def timestamp() -> str:
    return datetime.utcnow().strftime("%Y%m%d_%H%M%S")


# --------------------------------------------------
# LOGGING
# --------------------------------------------------

def log_event(event: str, details: Any) -> None:
    """
    Store backup event.
    """

    payload = {
        "timestamp": datetime.utcnow().isoformat(),
        "event": event,
        "details": details,
    }

    logger.info(json.dumps(payload))


# --------------------------------------------------
# FILE HASH
# --------------------------------------------------

def generate_sha256(file_path: str) -> str:
    """
    Generate SHA256 checksum.
    """

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


# --------------------------------------------------
# VERIFY HASH
# --------------------------------------------------

def verify_sha256(
    file_path: str,
    expected_hash: str
) -> bool:

    return generate_sha256(file_path) == expected_hash


# --------------------------------------------------
# FILE SIZE
# --------------------------------------------------

def file_size_mb(path: str) -> float:

    size = os.path.getsize(path)

    return round(size / (1024 * 1024), 2)


# --------------------------------------------------
# COMPRESS FILE
# --------------------------------------------------

def compress_file(source: str) -> str:

    compressed = f"{source}.gz"

    with open(source, "rb") as f_in:
        with gzip.open(compressed, "wb") as f_out:
            shutil.copyfileobj(f_in, f_out)

    return compressed


# --------------------------------------------------
# DECOMPRESS FILE
# --------------------------------------------------

def decompress_file(source: str) -> str:

    target = source.replace(".gz", "")

    with gzip.open(source, "rb") as f_in:
        with open(target, "wb") as f_out:
            shutil.copyfileobj(f_in, f_out)

    return target


# --------------------------------------------------
# BACKUP METADATA
# --------------------------------------------------

def create_metadata(
    backup_name: str,
    backup_type: str,
    file_path: str,
) -> Dict[str, Any]:

    return {
        "backup_name": backup_name,
        "backup_type": backup_type,
        "created_at": datetime.utcnow().isoformat(),
        "file_path": file_path,
        "size_mb": file_size_mb(file_path),
        "sha256": generate_sha256(file_path),
    }


# --------------------------------------------------
# SAVE METADATA
# --------------------------------------------------

def save_metadata(
    metadata: Dict[str, Any],
    output_file: str
) -> None:

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            metadata,
            file,
            indent=4
        )


# --------------------------------------------------
# LOAD METADATA
# --------------------------------------------------

def load_metadata(
    metadata_file: str
) -> Dict[str, Any]:

    with open(metadata_file, "r", encoding="utf-8") as file:
        return json.load(file)


# --------------------------------------------------
# LIST BACKUPS
# --------------------------------------------------

def list_backups(directory: str) -> List[str]:

    if not os.path.exists(directory):
        return []

    return sorted(
        os.listdir(directory),
        reverse=True
    )


# --------------------------------------------------
# CLEAN OLD BACKUPS
# --------------------------------------------------

def cleanup_old_backups(
    directory: str,
    keep_last: int = 10
) -> None:

    backups = sorted(
        Path(directory).glob("*"),
        key=lambda x: x.stat().st_mtime,
        reverse=True
    )

    for old_backup in backups[keep_last:]:

        try:
            if old_backup.is_file():
                old_backup.unlink()

            elif old_backup.is_dir():
                shutil.rmtree(old_backup)

            log_event(
                "old_backup_removed",
                str(old_backup)
            )

        except Exception as e:
            log_event(
                "cleanup_failed",
                str(e)
            )


# --------------------------------------------------
# BACKUP VALIDATION
# --------------------------------------------------

def validate_backup(file_path: str) -> bool:

    if not os.path.exists(file_path):
        return False

    if os.path.getsize(file_path) == 0:
        return False

    return True


# --------------------------------------------------
# STORAGE STATISTICS
# --------------------------------------------------

def storage_stats() -> Dict[str, Any]:

    total_files = 0
    total_size = 0

    for root, _, files in os.walk(BACKUP_ROOT):

        for file in files:

            path = os.path.join(root, file)

            total_files += 1
            total_size += os.path.getsize(path)

    return {
        "backup_root": str(BACKUP_ROOT),
        "files": total_files,
        "size_mb": round(
            total_size / (1024 * 1024),
            2
        ),
    }


# --------------------------------------------------
# STARTUP
# --------------------------------------------------

ensure_directories()

log_event(
    "backup_utils_initialized",
    "Backup utility system started."
)