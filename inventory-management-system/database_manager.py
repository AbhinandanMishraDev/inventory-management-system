

class DatabaseManager:

    def __init__(
            self,
            database
    ):
        
        self.table_name = database.table_name
        self.database = database
        self.cursor = self.database.cursor

    
    def insert_product(
            self, 
            product_id, 
            product_name, 
            category,
            price, 
            quantity
    ):
        try:
            self.cursor.execute(
                f"""
                INSERT INTO {self.table_name}
                (product_id, name, category, price, quantity)
                VALUES (?, ?, ?, ?, ?)
                """,
                (product_id, product_name, category, price, quantity)
            )

            self.database.commit()
        except:
            print("product ID should be unique")

    
    def update_product(
            self, 
            product_id, 
            product_name, 
            category,
            price, 
            quantity
    ):
        
        self.cursor.execute(
            f"""
            UPDATE {self.table_name}
            SET
            name = ?,
            category = ?,
            price = ?,
            quantity = ?
            WHERE product_id = ?
            """,
            (product_name, category, price, quantity, product_id)
        )


        self.database.commit()


    def delete_product(
            self,
            product_id
    ):
        
        self.cursor.execute(
            f"""
            DELETE FROM {self.table_name}
            WHERE product_id = ?
            """,
            (product_id,)
        )

        self.database.commit()


    def search_product(
            self,
            product_id
    ):
        
        self.cursor.execute(
            f"""
            SELECT * FROM {self.table_name}
            WHERE product_id = ?
            """,
            (product_id,)
        )

        return self.cursor.fetchall()


    def view_product(
        self,    
    ):
        
        self.cursor.execute(
            f"""
            SELECT * FROM {self.table_name}
        """)

        return self.cursor.fetchall()
    

    def increase_quantity(
        self, 
        product_id,
        quantity
    ):

        self.cursor.execute(
            f"""
            UPDATE {self.table_name} 
            SET quantity = quantity + ?
            WHERE product_id = ?
            """,
            (quantity, product_id)
        )

        self.database.commit()


    def decrease_quantity(
        self, 
        product_id,
        quantity
    ):

        self.cursor.execute(
            f"""
            UPDATE {self.table_name} 
            SET quantity = quantity - ?
            WHERE product_id = ?
            """,
            (quantity, product_id)
        )

        self.database.commit()

    
    def show_out_of_stock_products(self):

        quantity = 0
        
        self.cursor.execute(
            f"""
            SELECT * FROM {self.table_name}
            WHERE quantity = ?
            """,
            (quantity,)
        )

        return self.cursor.fetchall()
    

    def show_low_stock_products(self):

        quantity = 10
        
        self.cursor.execute(
            f"""
            SELECT * FROM {self.table_name}
            WHERE quantity < ?
            """,
            (quantity,)
        )

        return self.cursor.fetchall()
    

    def get_quantity(self, product_id):

        self.cursor.execute(
            f"""
            SELECT quantity FROM {self.table_name}
            WHERE product_id = ?
            """,
            (product_id, )
        )

        data = self.cursor.fetchone()

        if data:

            return data[0]
        
        return None

