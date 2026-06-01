"""
SKP-AI Enterprise Backup Encryption System
"""

import os
import base64
import hashlib
from typing import Dict, Any

from cryptography.fernet import Fernet

from backup_utils import (
    get_timestamp,
    write_json,
    read_json,
    ensure_directory,
    log_event
)


class EncryptedBackup:
    """
    Enterprise Backup Encryption Manager
    """

    def __init__(self, key_file: str = None):

        self.keys_dir = ensure_directory(
            os.path.join(os.path.dirname(__file__), "keys")
        )

        self.key_file = key_file or os.path.join(
            self.keys_dir,
            "backup.key"
        )

        self.key = self._load_or_create_key()
        self.cipher = Fernet(self.key)

    def _load_or_create_key(self) -> bytes:

        if os.path.exists(self.key_file):
            with open(self.key_file, "rb") as f:
                return f.read()

        key = Fernet.generate_key()

        with open(self.key_file, "wb") as f:
            f.write(key)

        log_event(
            "encryption_key_created",
            self.key_file
        )

        return key

    def rotate_key(self) -> bytes:

        new_key = Fernet.generate_key()

        with open(self.key_file, "wb") as f:
            f.write(new_key)

        self.key = new_key
        self.cipher = Fernet(new_key)

        log_event(
            "encryption_key_rotated",
            self.key_file
        )

        return new_key

    def encrypt(self, data: str) -> bytes:

        encrypted = self.cipher.encrypt(
            data.encode("utf-8")
        )

        log_event(
            "backup_encrypted",
            f"{len(data)} bytes"
        )

        return encrypted

    def decrypt(self, token: bytes) -> str:

        decrypted = self.cipher.decrypt(token)

        log_event(
            "backup_decrypted",
            "success"
        )

        return decrypted.decode("utf-8")

    def encrypt_file(self, input_file: str, output_file: str = None) -> str:

        if not os.path.exists(input_file):
            raise FileNotFoundError(input_file)

        output_file = output_file or f"{input_file}.enc"

        with open(input_file, "rb") as f:
            raw_data = f.read()

        encrypted_data = self.cipher.encrypt(raw_data)

        with open(output_file, "wb") as f:
            f.write(encrypted_data)

        log_event(
            "file_encrypted",
            output_file
        )

        return output_file

    def decrypt_file(self, encrypted_file: str, output_file: str = None) -> str:

        if not os.path.exists(encrypted_file):
            raise FileNotFoundError(encrypted_file)

        if output_file is None:
            output_file = encrypted_file.replace(".enc", "")

        with open(encrypted_file, "rb") as f:
            encrypted_data = f.read()

        decrypted_data = self.cipher.decrypt(
            encrypted_data
        )

        with open(output_file, "wb") as f:
            f.write(decrypted_data)

        log_event(
            "file_decrypted",
            output_file
        )

        return output_file

    def generate_hash(self, data: bytes) -> str:

        return hashlib.sha256(data).hexdigest()

    def create_secure_backup_package(
        self,
        backup_file: str
    ) -> Dict[str, Any]:

        encrypted_file = self.encrypt_file(backup_file)

        with open(encrypted_file, "rb") as f:
            content = f.read()

        metadata = {
            "file": os.path.basename(encrypted_file),
            "created_at": get_timestamp(),
            "checksum": self.generate_hash(content),
            "size": len(content)
        }

        metadata_path = encrypted_file + ".meta.json"

        write_json(
            metadata_path,
            metadata
        )

        log_event(
            "secure_package_created",
            encrypted_file
        )

        return {
            "encrypted_file": encrypted_file,
            "metadata": metadata,
            "metadata_path": metadata_path
        }

    def verify_package(
        self,
        encrypted_file: str,
        metadata_file: str
    ) -> bool:

        if not os.path.exists(encrypted_file):
            return False

        if not os.path.exists(metadata_file):
            return False

        metadata = read_json(metadata_file)

        with open(encrypted_file, "rb") as f:
            data = f.read()

        current_hash = self.generate_hash(data)

        return current_hash == metadata.get(
            "checksum"
        )

    def export_key(self) -> str:

        return base64.b64encode(
            self.key
        ).decode()

    def import_key(self, encoded_key: str):

        key = base64.b64decode(
            encoded_key.encode()
        )

        with open(self.key_file, "wb") as f:
            f.write(key)

        self.key = key
        self.cipher = Fernet(key)

        log_event(
            "key_imported",
            self.key_file
        )

    def get_encryption_info(self):

        return {
            "algorithm": "Fernet (AES128)",
            "key_file": self.key_file,
            "created": os.path.exists(
                self.key_file
            )
        }


if __name__ == "__main__":

    encryptor = EncryptedBackup()

    sample = "SKP-AI Enterprise Backup"

    encrypted = encryptor.encrypt(sample)

    decrypted = encryptor.decrypt(encrypted)

    print("Encrypted:", encrypted[:30])
    print("Decrypted:", decrypted)