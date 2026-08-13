"""
Home Inventory Assistant
------------------------
File : home_inventory_assistant.py

Purpose
-------
Helps households manage everyday inventory by tracking
items, quantities, consumption, and reorder needs.

Features
--------
✔ Add Household Item
✔ Update Quantity
✔ Record Consumption
✔ Calculate Remaining Stock
✔ Detect Low Stock
✔ Suggest Reorder
✔ Search Items
✔ Inventory Summary
"""


class HomeInventoryAssistant:

    def __init__(self):

        self.items = []

    # ----------------------------------
    # Check Item Exists
    # ----------------------------------
    def item_exists(self,
                    item_name):

        for item in self.items:

            if item["Item"].lower() == item_name.lower():

                return True

        return False

    # ----------------------------------
    # Add Item
    # ----------------------------------
    def add_item(self,
                 item_name,
                 category,
                 quantity,
                 minimum_stock):

        if self.item_exists(item_name):

            return None

        item = {

            "Item": item_name,

            "Category": category,

            "Quantity": quantity,

            "Minimum Stock":
                minimum_stock,

            "Status":
                self.stock_status(
                    quantity,
                    minimum_stock
                )

        }

        self.items.append(item)

        return item

    # ----------------------------------
    # Stock Status
    # ----------------------------------
    def stock_status(self,
                     quantity,
                     minimum_stock):

        if quantity <= 0:

            return "Out of Stock"

        elif quantity <= minimum_stock:

            return "Low Stock"

        return "Available"

    # ----------------------------------
    # Update Quantity
    # ----------------------------------
    def update_quantity(self,
                        item_name,
                        quantity):

        for item in self.items:

            if item["Item"].lower() == item_name.lower():

                item["Quantity"] = max(
                    quantity,
                    0
                )

                item["Status"] = self.stock_status(

                    item["Quantity"],

                    item["Minimum Stock"]

                )

                return True

        return False

    # ----------------------------------
    # Record Consumption
    # ----------------------------------
    def consume_item(self,
                     item_name,
                     quantity):

        for item in self.items:

            if item["Item"].lower() == item_name.lower():

                item["Quantity"] = max(

                    item["Quantity"] - quantity,

                    0

                )

                item["Status"] = self.stock_status(

                    item["Quantity"],

                    item["Minimum Stock"]

                )

                return True

        return False

    # ----------------------------------
    # Items Needing Reorder
    # ----------------------------------
    def reorder_items(self):

        return [

            item

            for item in self.items

            if item["Quantity"]
            <= item["Minimum Stock"]

        ]

    # ----------------------------------
    # Search Items
    # ----------------------------------
    def search_items(self,
                     keyword):

        keyword = keyword.lower()

        return [

            item

            for item in self.items

            if keyword in item["Item"].lower()

            or keyword in item["Category"].lower()

        ]

    # ----------------------------------
    # Summary
    # ----------------------------------
    def summary(self):

        out_of_stock = 0
        low_stock = 0
        available = 0

        for item in self.items:

            if item["Status"] == "Out of Stock":

                out_of_stock += 1

            elif item["Status"] == "Low Stock":

                low_stock += 1

            else:

                available += 1

        return {

            "Total Items":
                len(self.items),

            "Available":
                available,

            "Low Stock":
                low_stock,

            "Out of Stock":
                out_of_stock

        }

    # ----------------------------------
    # Display Item
    # ----------------------------------
    def display_item(self,
                     item):

        print(
            "\n========== INVENTORY ITEM ==========\n"
        )

        for key, value in item.items():

            print(
                f"{key:<20}: {value}"
            )

    # ----------------------------------
    # Display Inventory
    # ----------------------------------
    def display_inventory(self):

        if not self.items:

            print(
                "\nNo household items available."
            )

            return

        print(
            "\n========== HOME INVENTORY ==========\n"
        )

        for item in self.items:

            print(
                f"{item['Item']:<20} | "
                f"Qty: {item['Quantity']:<8} | "
                f"{item['Status']}"
            )

    # ----------------------------------
    # Display Reorder List
    # ----------------------------------
    def display_reorder_list(self):

        items = self.reorder_items()

        if not items:

            print(
                "\nNo items currently need reordering."
            )

            return

        print(
            "\n========== REORDER LIST ==========\n"
        )

        for item in items:

            print(
                f"{item['Item']:<20} | "
                f"Current: {item['Quantity']} | "
                f"Minimum: {item['Minimum Stock']}"
            )

    # ----------------------------------
    # Display Summary
    # ----------------------------------
    def display_summary(self):

        report = self.summary()

        print(
            "\n========== INVENTORY SUMMARY ==========\n"
        )

        for key, value in report.items():

            print(
                f"{key:<20}: {value}"
            )


# ----------------------------------
# Example
# ----------------------------------

if __name__ == "__main__":

    assistant = HomeInventoryAssistant()

    while True:

        print("\n1. Add Item")
        print("2. Update Quantity")
        print("3. Record Consumption")
        print("4. View Inventory")
        print("5. View Reorder List")
        print("6. Search Items")
        print("7. Summary")
        print("8. Exit")

        choice = input(
            "\nEnter Choice: "
        )

        if choice == "1":

            item = assistant.add_item(

                input("Item Name: "),

                input("Category: "),

                float(
                    input("Quantity: ")
                ),

                float(
                    input("Minimum Stock Level: ")
                )

            )

            if item:

                assistant.display_item(
                    item
                )

            else:

                print(
                    "\nItem already exists."
                )

        elif choice == "2":

            if assistant.update_quantity(

                input("Item Name: "),

                float(
                    input("New Quantity: ")
                )

            ):

                print(
                    "\nQuantity updated successfully."
                )

            else:

                print(
                    "\nItem not found."
                )

        elif choice == "3":

            if assistant.consume_item(

                input("Item Name: "),

                float(
                    input("Quantity Consumed: ")
                )

            ):

                print(
                    "\nConsumption recorded."
                )

            else:

                print(
                    "\nItem not found."
                )

        elif choice == "4":

            assistant.display_inventory()

        elif choice == "5":

            assistant.display_reorder_list()

        elif choice == "6":

            results = assistant.search_items(

                input("Search: ")

            )

            if results:

                for item in results:

                    assistant.display_item(
                        item
                    )

            else:

                print(
                    "\nNo matching items found."
                )

        elif choice == "7":

            assistant.display_summary()

        elif choice == "8":

            print(
                "\nThank you for using Home Inventory Assistant."
            )

            break

        else:

            print(
                "\nInvalid choice."
            )
