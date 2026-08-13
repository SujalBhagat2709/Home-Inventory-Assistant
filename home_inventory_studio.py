"""
Home Inventory Studio
---------------------
Main interface for Home Inventory Assistant.
"""

from home_inventory_assistant import HomeInventoryAssistant


class HomeInventoryStudio:

    def __init__(self):

        self.assistant = HomeInventoryAssistant()

    # ----------------------------------
    # Add Item
    # ----------------------------------
    def add_item(self):

        print(
            "\n========== ADD HOUSEHOLD ITEM ==========\n"
        )

        item_name = input(
            "Item Name: "
        ).strip()

        category = input(
            "Category: "
        ).strip()

        quantity = float(
            input(
                "Quantity: "
            )
        )

        minimum_stock = float(
            input(
                "Minimum Stock Level: "
            )
        )

        item = self.assistant.add_item(

            item_name,
            category,
            quantity,
            minimum_stock

        )

        if item:

            print(
                "\nItem added successfully."
            )

            self.assistant.display_item(
                item
            )

        else:

            print(
                "\nItem already exists."
            )

    # ----------------------------------
    # Update Quantity
    # ----------------------------------
    def update_quantity(self):

        item_name = input(
            "\nItem Name: "
        ).strip()

        quantity = float(
            input(
                "New Quantity: "
            )
        )

        if self.assistant.update_quantity(

            item_name,
            quantity

        ):

            print(
                "\nQuantity updated successfully."
            )

        else:

            print(
                "\nItem not found."
            )

    # ----------------------------------
    # Record Consumption
    # ----------------------------------
    def consume_item(self):

        item_name = input(
            "\nItem Name: "
        ).strip()

        quantity = float(
            input(
                "Quantity Consumed: "
            )
        )

        if self.assistant.consume_item(

            item_name,
            quantity

        ):

            print(
                "\nConsumption recorded successfully."
            )

        else:

            print(
                "\nItem not found."
            )

    # ----------------------------------
    # View Inventory
    # ----------------------------------
    def view_inventory(self):

        self.assistant.display_inventory()

    # ----------------------------------
    # Reorder List
    # ----------------------------------
    def reorder_list(self):

        self.assistant.display_reorder_list()

    # ----------------------------------
    # Search Items
    # ----------------------------------
    def search_items(self):

        keyword = input(
            "\nSearch Item / Category: "
        ).strip()

        results = self.assistant.search_items(
            keyword
        )

        if not results:

            print(
                "\nNo matching items found."
            )

            return

        for item in results:

            self.assistant.display_item(
                item
            )

    # ----------------------------------
    # Summary
    # ----------------------------------
    def summary(self):

        self.assistant.display_summary()

    # ----------------------------------
    # Menu
    # ----------------------------------
    def menu(self):

        while True:

            print("\n" + "=" * 60)
            print("          HOME INVENTORY ASSISTANT")
            print("=" * 60)

            print("1. Add Item")
            print("2. Update Quantity")
            print("3. Record Consumption")
            print("4. View Inventory")
            print("5. View Reorder List")
            print("6. Search Items")
            print("7. Summary")
            print("8. Exit")

            choice = input(
                "\nEnter Choice: "
            ).strip()

            if choice == "1":

                self.add_item()

            elif choice == "2":

                self.update_quantity()

            elif choice == "3":

                self.consume_item()

            elif choice == "4":

                self.view_inventory()

            elif choice == "5":

                self.reorder_list()

            elif choice == "6":

                self.search_items()

            elif choice == "7":

                self.summary()

            elif choice == "8":

                print(
                    "\nThank you for using Home Inventory Assistant."
                )

                break

            else:

                print(
                    "\nInvalid choice."
                )


# ----------------------------------
# Main
# ----------------------------------

if __name__ == "__main__":

    studio = HomeInventoryStudio()

    studio.menu()
