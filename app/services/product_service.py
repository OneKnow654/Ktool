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
        self.db.cursor.execute("SELECT * FROM products")
        return self.db.cursor.fetchall()

    def get_variants(self, product_id):
        self.db.cursor.execute(
            "SELECT * FROM variants WHERE product_id=?", (product_id,)
        )
        return self.db.cursor.fetchall()
