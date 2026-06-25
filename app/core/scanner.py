import os

from app.utils.hashing import generate_hash


class FolderScanner:
    def __init__(self, db):
        self.db = db

    def scan_folder(self, folder_path: str):
        for root, _, files in os.walk(folder_path):
            for file in files:
                full_path = os.path.join(root, file)

                if not self._is_image(file):
                    continue

                file_hash = generate_hash(full_path)

                if file_hash and self.db.file_exists_by_hash(file_hash):
                    continue

                self.db.insert_file(
                    (file, full_path, full_path, file_hash, "unassigned")
                )

    def _is_image(self, filename):
        return filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".bmp"))
