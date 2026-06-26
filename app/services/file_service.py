import os
import shutil


class FileService:
    def __init__(self, db, audit):
        self.db = db
        self.audit = audit

    # -------------------------
    # MOVE FILE (core operation)
    # -------------------------
    def move_file(self, file_id, new_folder):
        file = self._get_file(file_id)
        if not file:
            return

        old_path = file[3]  # current_path
        filename = file[1]

        os.makedirs(new_folder, exist_ok=True)
        new_path = os.path.join(new_folder, filename)

        shutil.move(old_path, new_path)

        self.db.cursor.execute(
            """
            UPDATE files
            SET current_path = ?, status = ?
            WHERE id = ?
        """,
            (new_path, "assigned", file_id),
        )
        self.db.conn.commit()

        self.audit.log("move", file_id, old_path, new_path)

    # -------------------------
    # RENAME FILE
    # -------------------------
    def rename_file(self, file_id, new_name):
        file = self._get_file(file_id)
        if not file:
            return

        old_path = file[3]
        folder = os.path.dirname(old_path)
        new_path = os.path.join(folder, new_name)

        os.rename(old_path, new_path)

        self.db.cursor.execute(
            """
            UPDATE files
            SET filename = ?, current_path = ?
            WHERE id = ?
        """,
            (new_name, new_path, file_id),
        )
        self.db.conn.commit()

        self.audit.log("rename", file_id, old_path, new_path)

    def bulk_rename(self, file_ids, prefix="", suffix="", numbered=False, start=1):
        for i, file_id in enumerate(file_ids):
            file = self._get_file(file_id)
            if not file:
                continue
            old_name = file[1]
            stem, ext = os.path.splitext(old_name)
            if numbered:
                new_name = f"{prefix}{stem}_{start + i}{suffix}{ext}"
            else:
                new_name = f"{prefix}{stem}{suffix}{ext}"
            if new_name != old_name:
                self.rename_file(file_id, new_name)

    # -------------------------
    # REJECT FILE
    # -------------------------
    def reject_file(self, file_id):
        file = self._get_file(file_id)
        if not file:
            return

        old_path = file[3]
        filename = file[1]

        reject_folder = "./storage/rejected"
        os.makedirs(reject_folder, exist_ok=True)

        new_path = os.path.join(reject_folder, filename)
        shutil.move(old_path, new_path)

        self.db.cursor.execute(
            """
            UPDATE files
            SET status = ?, current_path = ?
            WHERE id = ?
        """,
            ("rejected", new_path, file_id),
        )
        self.db.conn.commit()

        self.audit.log("reject", file_id, old_path, new_path)

    # -------------------------
    # helper
    # -------------------------
    def _get_file(self, file_id):
        self.db.cursor.execute("SELECT * FROM files WHERE id=?", (file_id,))
        return self.db.cursor.fetchone()
