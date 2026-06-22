import sqlite3 as sq

class Database:

    def __init__(
            self,
            database,
            table_name
    ):

        self.database = database
        self.table_name = table_name
        
        self.connection = sq.connect(self.database)
        self.cursor = self.connection.cursor()

        self.cursor.execute(
            f"""
            CREATE TABLE IF NOT EXISTS {self.table_name}(
            product_id TEXT PRIMARY KEY,
            name TEXT,
            category TEXT,
            price REAL,
            quantity INTEGER
            );
            """
        )
        
        self.connection.commit()


    def commit(self):

        self.connection.commit()


    def close(self):

        self.connection.close()