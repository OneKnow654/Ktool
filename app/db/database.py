import sqlite3

from app.db.schema import (
    AUDIT_TABLE,
    FILE_TAGS_TABLE,
    FILES_TABLE,
    PRODUCTS_TABLE,
    TAGS_TABLE,
    VARIANTS_TABLE,
)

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
        self.cursor.execute(TAGS_TABLE)
        self.cursor.execute(FILE_TAGS_TABLE)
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

    def fetch_files_by_product(self, product_name):
        self.cursor.execute(
            "SELECT * FROM files WHERE product_id=?", (product_name,)
        )
        return self.cursor.fetchall()

    def get_or_create_tag(self, name):
        self.cursor.execute("SELECT id FROM tags WHERE name=?", (name,))
        row = self.cursor.fetchone()
        if row:
            return row[0]
        self.cursor.execute("INSERT INTO tags (name) VALUES (?)", (name,))
        self.conn.commit()
        return self.cursor.lastrowid

    def add_file_tag(self, file_id, tag_name):
        tag_id = self.get_or_create_tag(tag_name)
        self.cursor.execute(
            "INSERT OR IGNORE INTO file_tags (file_id, tag_id) VALUES (?, ?)",
            (file_id, tag_id),
        )
        self.conn.commit()

    def remove_file_tag(self, file_id, tag_name):
        self.cursor.execute("SELECT id FROM tags WHERE name=?", (tag_name,))
        row = self.cursor.fetchone()
        if not row:
            return
        self.cursor.execute(
            "DELETE FROM file_tags WHERE file_id=? AND tag_id=?",
            (file_id, row[0]),
        )
        self.conn.commit()

    def delete_product(self, product_id):
        self.cursor.execute("DELETE FROM variants WHERE product_id=?", (product_id,))
        self.cursor.execute("DELETE FROM products WHERE id=?", (product_id,))
        self.conn.commit()

    def get_file_tags(self, file_id):
        self.cursor.execute(
            """
            SELECT t.name FROM tags t
            JOIN file_tags ft ON ft.tag_id = t.id
            WHERE ft.file_id = ?
            ORDER BY t.name
        """,
            (file_id,),
        )
        return [row[0] for row in self.cursor.fetchall()]

    def get_all_tags(self):
        self.cursor.execute("SELECT name FROM tags ORDER BY name")
        return [row[0] for row in self.cursor.fetchall()]

    def get_files_metadata(self):
        """Return {file_id: {tags, product, filename}} for search/filter."""
        meta = {}
        for row in self.fetch_all_files():
            file_id = row[0]
            meta[file_id] = {
                "filename": (row[1] or "").lower(),
                "product": (str(row[6]) if row[6] else "").lower(),
                "tags": [t.lower() for t in self.get_file_tags(file_id)],
            }
        return meta
