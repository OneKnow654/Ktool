from datetime import datetime


class AuditService:
    def __init__(self, db):
        self.db = db

    def log(self, action_type, file_id, old_value=None, new_value=None):
        self.db.cursor.execute(
            """
            INSERT INTO audit_logs (
                action_type, file_id, old_value, new_value, timestamp
            ) VALUES (?, ?, ?, ?, ?)
        """,
            (action_type, file_id, str(old_value), str(new_value), datetime.now()),
        )
        self.db.conn.commit()
