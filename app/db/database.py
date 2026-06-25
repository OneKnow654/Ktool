import sqlite3

from app.db.schema import AUDIT_TABLE, FILES_TABLE, PRODUCTS_TABLE, VARIANTS_TABLE

DB_PATH = "pam.db"


class Database:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()

    def init_db(self):
        self.cursor.execute(FILES_TABLE)
        self.cursor.execute(PRODUCTS_TABLE)
        self.cursor.execute(VARIANTS_TABLE)
        self.cursor.execute(AUDIT_TABLE)
        self.conn.commit()

    def insert_file(self, data):
        self.cursor.execute(
            """
            INSERT INTO files (
                filename, original_path, current_path, hash, status
            ) VALUES (?, ?, ?, ?, ?)
        """,
            data,
        )
        self.conn.commit()

    def file_exists_by_hash(self, file_hash):
        self.cursor.execute("SELECT id FROM files WHERE hash=?", (file_hash,))
        return self.cursor.fetchone()

    def fetch_all_files(self):
        self.cursor.execute("SELECT * FROM files")
        return self.cursor.fetchall()

    def fetch_file_by_id(self, file_id):
        self.cursor.execute("SELECT * FROM files WHERE id=?", (file_id,))
        return self.cursor.fetchone()
