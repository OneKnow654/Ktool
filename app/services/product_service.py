class ProductService:
    def __init__(self, db):
        self.db = db

    def create_product(self, name, sku):
        self.db.cursor.execute(
            """
            INSERT INTO products (name, sku)
            VALUES (?, ?)
        """,
            (name, sku),
        )
        self.db.conn.commit()

    def create_variant(self, product_id, name, attributes=""):
        self.db.cursor.execute(
            """
            INSERT INTO variants (product_id, name, attributes)
            VALUES (?, ?, ?)
        """,
            (product_id, name, attributes),
        )
        self.db.conn.commit()

    def get_products(self):
        self.db.cursor.execute("SELECT * FROM products ORDER BY name")
        return self.db.cursor.fetchall()

    def get_product_by_name(self, name):
        self.db.cursor.execute("SELECT * FROM products WHERE name=?", (name,))
        return self.db.cursor.fetchone()

    def get_variants(self, product_id):
        self.db.cursor.execute(
            "SELECT * FROM variants WHERE product_id=?", (product_id,)
        )
        return self.db.cursor.fetchall()

    def delete_product(self, product_id, assign_service=None):
        self.db.cursor.execute(
            "SELECT id, name FROM products WHERE id=?", (product_id,)
        )
        row = self.db.cursor.fetchone()
        if not row:
            return 0

        _, product_name = row
        files = self.db.fetch_files_by_product(product_name)
        moved = 0

        if assign_service:
            for file in files:
                assign_service.unassign(file[0])
                moved += 1

        self.db.delete_product(product_id)
        return moved
