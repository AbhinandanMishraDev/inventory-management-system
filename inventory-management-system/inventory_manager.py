from configurations import *

class InventoryManager:

    def __init__(
        self, 
        database_manager
    ):
        
        self.database_manager = database_manager


    def add_product(self):

        product_id = input("Enter Product ID: ")
        name = input("Enter product name: ")
        category = input("Enter category: ")
        price = get_float_number("Enter price: ")
        quantity = get_int_number("Enter quantity: ")

        self.database_manager.insert_product(
            product_id,
            name,
            category,
            price,
            quantity
        )

        print("product added successfully")


    def remove_product(self):

        id = input("Enter product ID: ")

        self.database_manager.delete_product(id)

        print("product removed successfully")


    def update_product(self):

        product_id = input("Enter Product ID: ")
        name = input("Enter product name: ")
        category = input("Enter category: ")
        price = get_float_number("Enter price: ")
        quantity = get_int_number("Enter quantity: ")

        self.database_manager.update_product(
            product_id,
            name,
            category,
            price,
            quantity
        )

        print("product updated successfully")


    def search_product(self):

        id = input("Enter product ID: ")

        data = self.database_manager.search_product(id)

        show_data(data)

    
    def view_products(self):

        data = self.database_manager.view_product()

        show_data(data)


    def increase_stock(self):
        
        id = input("Enter product ID: ")
        quantity = get_int_number("Enter quantity: ")

        self.database_manager.increase_quantity(
            id,
            quantity
        )

        print(f"Stock increase by {quantity} successfully")


    def decrease_stock(self):

        id = input("Enter product ID: ")
        quantity = get_int_number("Enter quantity: ")

        product_quantity = self.database_manager.get_quantity(id)

        if product_quantity - quantity < 0:
            
            print("product Cannot be negative")

        else:

            self.database_manager.decrease_quantity(
                id,
                quantity
            )

            print(f"Stock decrease by {quantity} successfully")


    def show_out_of_stock_products(self):
        
        data = self.database_manager.show_out_of_stock_products()

        show_data(data)

    
    def show_low_stock_products(self):

        data = self.database_manager.show_low_stock_products()

        show_data(data)
