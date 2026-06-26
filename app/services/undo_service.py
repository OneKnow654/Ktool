import os
import shutil


class UndoService:
    def __init__(self, db, audit):
        self.db = db
        self.audit = audit

    def undo_last_action(self, file_id):
        self.db.cursor.execute(
            """
            SELECT id, action_type, old_value, new_value
            FROM audit_logs
            WHERE file_id=?
            ORDER BY timestamp DESC
            LIMIT 1
        """,
            (file_id,),
        )
        log = self.db.cursor.fetchone()
        if not log:
            return False

        log_id, action_type, old_value, new_value = log

        if action_type in ("move", "rename", "assign", "unassign"):
            restore_path = old_value
            if action_type == "unassign":
                restore_path = old_value.split("|")[0]

            if new_value and os.path.exists(new_value):
                os.makedirs(os.path.dirname(restore_path), exist_ok=True)
                shutil.move(new_value, restore_path)

            if action_type == "assign":
                self.db.cursor.execute(
                    """
                    UPDATE files
                    SET current_path=?, product_id=NULL, variant_id=NULL, status='unassigned'
                    WHERE id=?
                """,
                    (old_value, file_id),
                )
            elif action_type == "unassign":
                parts = old_value.split("|")
                product = parts[1] if len(parts) > 1 and parts[1] else None
                variant = parts[2] if len(parts) > 2 and parts[2] else None
                self.db.cursor.execute(
                    """
                    UPDATE files
                    SET current_path=?, product_id=?, variant_id=?, status='assigned'
                    WHERE id=?
                """,
                    (restore_path, product, variant, file_id),
                )
            else:
                old_name = os.path.basename(restore_path)
                self.db.cursor.execute(
                    """
                    UPDATE files SET filename=?, current_path=? WHERE id=?
                """,
                    (old_name, restore_path, file_id),
                )

        elif action_type == "tag_add":
            self.db.remove_file_tag(file_id, old_value)

        elif action_type == "tag_remove":
            self.db.add_file_tag(file_id, old_value)

        else:
            return False

        self.db.cursor.execute("DELETE FROM audit_logs WHERE id=?", (log_id,))
        self.db.conn.commit()
        return True
