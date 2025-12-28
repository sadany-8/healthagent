from typing import List
import os
from backend.app.core.config import Settings

class FileUtils:
    settings = Settings()

    @staticmethod
    def ensure_dir_exists(path: str) -> bool:
        try:
            if not os.path.exists(path):
                os.makedirs(path)
            return True
        except:
            return False

    @staticmethod
    def is_file_valid(filename: str) -> bool:
        allowed_extensions = FileUtils.settings.ALLOWED_FILE_EXTENSIONS
        _, ext = os.path.splitext(filename)
        return ext.lower().lstrip('.') in allowed_extensions

    @staticmethod
    def is_file_size_valid_bytes(file_content: bytes) -> bool:
        max_size_mb = FileUtils.settings.MAX_FILE_SIZE_MB
        file_size_mb = len(file_content) / (1024 * 1024)
        return file_size_mb <= max_size_mb

    @staticmethod
    def save_file(path: str, content: bytes):
        try:
            with open(path, "wb") as f:
                f.write(content)
        except Exception as e:
            raise Exception(f"Failed to save file: {e}")
