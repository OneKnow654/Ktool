import os
import shutil


class UndoService:
    def __init__(self, db):
        self.db = db

    def undo_last_action(self, file_id):
        self.db.cursor.execute(
            """
            SELECT action_type, old_value, new_value
            FROM audit_logs
            WHERE file_id=?
            ORDER BY timestamp DESC
            LIMIT 1
        """,
            (file_id,),
        )

        log = self.db.cursor.fetchone()
        if not log:
            return

        action_type, old_value, new_value = log

        # SIMPLE STRATEGY (Phase 6 MVP)
        if action_type in ("move", "rename", "assign"):
            if os.path.exists(new_value):
                shutil.move(new_value, old_value)

            self.db.cursor.execute(
                """
                UPDATE files
                SET current_path=?
                WHERE id=?
            """,
                (old_value, file_id),
            )

            self.db.conn.commit()

        def undo_selected(self):
            file_ids = self.get_selected_file_ids()
            if not file_ids:
                return

            fid = file_ids[0]
            self.undo_service.undo_last_action(fid)
            self._load_data()
