import os
import shutil


class AssignmentService:
    def __init__(self, db, audit):
        self.db = db
        self.audit = audit

    # -------------------------
    # ASSIGN FILE → PRODUCT/VARIANT
    # -------------------------
    def assign(self, file_id, product, variant, file_service=None):
        file = self._get_file(file_id)
        if not file:
            return

        old_path = file[3]
        filename = file[1]

        if variant:
            target_folder = f"./storage/organized/{product}/{variant}"
        else:
            target_folder = f"./storage/organized/{product}"
        os.makedirs(target_folder, exist_ok=True)

        new_path = os.path.join(target_folder, filename)

        shutil.move(old_path, new_path)

        self.db.cursor.execute(
            """
            UPDATE files
            SET product_id=?, variant_id=?, current_path=?, status=?
            WHERE id=?
        """,
            (product, variant, new_path, "assigned", file_id),
        )
        self.db.conn.commit()

        self.audit.log("assign", file_id, old_path, new_path)

    def unassign(self, file_id):
        file = self._get_file(file_id)
        if not file:
            return

        old_path = file[3]
        filename = file[1]
        product = file[6]
        variant = file[7]

        target_folder = "./storage/raw_uploads"
        os.makedirs(target_folder, exist_ok=True)
        new_path = os.path.join(target_folder, filename)

        if os.path.normpath(old_path) != os.path.normpath(new_path):
            shutil.move(old_path, new_path)

        self.db.cursor.execute(
            """
            UPDATE files
            SET product_id=NULL, variant_id=NULL, current_path=?, status=?
            WHERE id=?
        """,
            (new_path, "unassigned", file_id),
        )
        self.db.conn.commit()

        audit_old = f"{old_path}|{product or ''}|{variant or ''}"
        self.audit.log("unassign", file_id, audit_old, new_path)

    # -------------------------
    # BULK ASSIGN (future-ready)
    # -------------------------
    def bulk_assign(self, file_ids, product, variant):
        for fid in file_ids:
            self.assign(fid, product, variant)

    # -------------------------
    def _get_file(self, file_id):
        self.db.cursor.execute("SELECT * FROM files WHERE id=?", (file_id,))
        return self.db.cursor.fetchone()
