from database import Database
from database_manager import DatabaseManager
from inventory_manager import InventoryManager


def main():

    database = Database(
        database="inventory.db",
        table_name="products"
    )

    database_manager = DatabaseManager(database)

    inventory_manager = InventoryManager(
        database_manager
    )

    while True:

        print("\n" + "=" * 50)
        print("      INVENTORY MANAGEMENT SYSTEM")
        print("=" * 50)

        print("1. Add Product")
        print("2. Remove Product")
        print("3. Update Product")
        print("4. Search Product")
        print("5. View All Products")
        print("6. Increase Stock")
        print("7. Decrease Stock")
        print("8. Low Stock Report")
        print("9. Out Of Stock Report")
        print("0. Exit")

        choice = input("\nEnter Choice: ")

        match choice:

            case "1":
                inventory_manager.add_product()

            case "2":
                inventory_manager.remove_product()

            case "3":
                inventory_manager.update_product()

            case "4":
                inventory_manager.search_product()

            case "5":
                inventory_manager.view_products()

            case "6":
                inventory_manager.increase_stock()

            case "7":
                inventory_manager.decrease_stock()

            case "8":
                inventory_manager.show_low_stock_products()

            case "9":
                inventory_manager.show_out_of_stock_products()

            case "0":

                database.close()

                print("\nThank You For Using Inventory Management System")
                break

            case _:
                print("\nInvalid Choice")


if __name__ == "__main__":
    main()