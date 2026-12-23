# ShopSmart - Retail Store Inventory and Sales Management System
# PES University - UE26CS151A
# Concepts used: variables, input/output, conditions, loops, lists, dictionaries,
# functions, CSV, JSON, list comprehension, lambda, and exception handling.

import csv
import json

INVENTORY_FILE = "inventory.csv"
SALES_FILE = "sales.json"
LOW_STOCK_LIMIT = 10

# Sample billing rules (the problem statement does not specify rates).
# The team can change these two values if the faculty gives different rules.
DISCOUNT_RATE = 0.05       # 5% discount when subtotal is Rs. 1000 or more
TAX_RATE = 0.05            # 5% tax after discount


# -------------------- D. DATA MANAGEMENT --------------------

def load_inventory():
    products = {}
    try:
        file = open(INVENTORY_FILE, "r", newline="")
        reader = csv.DictReader(file)
        for row in reader:
            products[row["product_id"]] = {
                "product_id": row["product_id"],
                "name": row["name"],
                "category": row["category"],
                "price": float(row["price"]),
                "quantity": int(row["quantity"])
            }
        file.close()
    except FileNotFoundError:
        pass
    except (ValueError, KeyError):
        print("Warning: Inventory file has invalid data. Starting with empty inventory.")
    return products


def save_inventory(products):
    file = open(INVENTORY_FILE, "w", newline="")
    fieldnames = ["product_id", "name", "category", "price", "quantity"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for product in products.values():
        writer.writerow(product)

    file.close()


def load_sales():
    try:
        file = open(SALES_FILE, "r")
        sales = json.load(file)
        file.close()
        return sales
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Warning: Sales JSON file is invalid. Starting with empty sales records.")
        return []


def save_sales(sales):
    file = open(SALES_FILE, "w")
    json.dump(sales, file, indent=4)
    file.close()


# -------------------- A. PRODUCT INVENTORY MANAGEMENT --------------------

def add_product(products):
    print("\n--- Add Product ---")
    product_id = input("Enter product ID: ").strip()

    if product_id == "":
        print("Product ID cannot be empty.")
        return

    if product_id in products:
        print("Product ID already exists.")
        return

    name = input("Enter product name: ").strip()
    category = input("Enter category: ").strip()

    if name == "" or category == "":
        print("Name and category cannot be empty.")
        return

    try:
        price = float(input("Enter price: Rs. "))
        quantity = int(input("Enter quantity: "))

        if price < 0 or quantity < 0:
            print("Price and quantity cannot be negative.")
            return

        products[product_id] = {
            "product_id": product_id,
            "name": name,
            "category": category,
            "price": price,
            "quantity": quantity
        }

        save_inventory(products)
        print("Product added successfully.")

    except ValueError:
        print("Please enter a valid number for price and quantity.")


def display_products(products):
    print("\n--- Available Products ---")

    if len(products) == 0:
        print("No products available.")
        return

    print("-" * 75)
    print("{:<12} {:<20} {:<15} {:<12} {:<10}".format(
        "ID", "Name", "Category", "Price", "Quantity"))
    print("-" * 75)

    for product in products.values():
        print("{:<12} {:<20} {:<15} {:<12.2f} {:<10}".format(
            product["product_id"],
            product["name"],
            product["category"],
            product["price"],
            product["quantity"]
        ))

    print("-" * 75)


def search_product(products):
    search_value = input("Enter product ID or name to search: ").strip().lower()
    found = False

    for product in products.values():
        if (search_value == product["product_id"].lower()
                or search_value in product["name"].lower()):
            print(product)
            found = True

    if not found:
        print("Product not found.")


def update_product(products):
    product_id = input("Enter product ID to update: ").strip()

    if product_id not in products:
        print("Product not found.")
        return

    try:
        new_price = float(input("Enter new price: Rs. "))
        new_quantity = int(input("Enter new quantity: "))

        if new_price < 0 or new_quantity < 0:
            print("Price and quantity cannot be negative.")
            return

        products[product_id]["price"] = new_price
        products[product_id]["quantity"] = new_quantity
        save_inventory(products)
        print("Product updated successfully.")

    except ValueError:
        print("Please enter valid numeric values.")


def show_low_stock(products):
    print("\n--- Low Stock Products (quantity less than 10) ---")
    low_stock = [
        product for product in products.values()
        if product["quantity"] < LOW_STOCK_LIMIT
    ]

    if len(low_stock) == 0:
        print("There are no low-stock products.")
    else:
        for product in low_stock:
            print(product["product_id"], "-", product["name"],
                  "- Quantity:", product["quantity"])


def show_category_products(products):
    category = input("Enter category: ").strip().lower()
    found = False

    for product in products.values():
        if product["category"].lower() == category:
            print(product)
            found = True

    if not found:
        print("No products found in this category.")


def inventory_menu(products):
    while True:
        print("\n========== A. INVENTORY MANAGEMENT ==========")
        print("1. Add product")
        print("2. Display all products")
        print("3. Search product by ID or name")
        print("4. Update product quantity and price")
        print("5. Display low-stock products")
        print("6. Display category-wise products")
        print("0. Back to main menu")

        choice = input("Enter choice: ")

        if choice == "1":
            add_product(products)
        elif choice == "2":
            display_products(products)
        elif choice == "3":
            search_product(products)
        elif choice == "4":
            update_product(products)
        elif choice == "5":
            show_low_stock(products)
        elif choice == "6":
            show_category_products(products)
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# -------------------- B. SALES PROCESSING --------------------

def process_sale(products, sales):
    print("\n--- New Customer Purchase ---")
    customer_name = input("Enter customer name: ").strip()
    customer_phone = input("Enter customer phone number: ").strip()
    sale_date = input("Enter sale date (DD-MM-YYYY): ").strip()

    if customer_name == "" or customer_phone == "" or sale_date == "":
        print("Customer details and sale date cannot be empty.")
        return

    purchased_items = []

    while True:
        product_id = input("\nEnter product ID (or DONE to finish): ").strip()

        if product_id.upper() == "DONE":
            break

        if product_id not in products:
            print("Product ID not found.")
            continue

        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            if quantity > products[product_id]["quantity"]:
                print("Insufficient stock. Available quantity:",
                      products[product_id]["quantity"])
                continue

            product = products[product_id]
            item_total = product["price"] * quantity

            purchased_items.append({
                "product_id": product_id,
                "name": product["name"],
                "category": product["category"],
                "quantity": quantity,
                "unit_price": product["price"],
                "item_total": item_total
            })

            print("Product added to bill.")

        except ValueError:
            print("Please enter a valid whole number for quantity.")

    if len(purchased_items) == 0:
        print("No products were purchased. Bill cancelled.")
        return

    subtotal = sum(item["item_total"] for item in purchased_items)

    if subtotal >= 1000:
        discount = subtotal * DISCOUNT_RATE
    else:
        discount = 0

    taxable_amount = subtotal - discount
    tax = taxable_amount * TAX_RATE
    final_bill = taxable_amount + tax

    # Create a bill number using the number of previously saved bills.
    bill_number = "BILL" + str(len(sales) + 1).zfill(4)

    bill = {
        "bill_number": bill_number,
        "customer_name": customer_name,
        "customer_phone": customer_phone,
        "date": sale_date,
        "items": purchased_items,
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "final_bill": final_bill
    }

    # Update stock only after the purchase has been completed successfully.
    for item in purchased_items:
        product_id = item["product_id"]
        products[product_id]["quantity"] -= item["quantity"]

    sales.append(bill)
    save_inventory(products)
    save_sales(sales)

    print("\n============== CUSTOMER BILL ==============")
    print("Bill Number :", bill_number)
    print("Customer    :", customer_name)
    print("Phone       :", customer_phone)
    print("Date        :", sale_date)
    print("-" * 45)

    for item in purchased_items:
        print(item["name"], "x", item["quantity"],
              "= Rs.", round(item["item_total"], 2))

    print("-" * 45)
    print("Subtotal    : Rs.", round(subtotal, 2))
    print("Discount    : Rs.", round(discount, 2))
    print("Tax         : Rs.", round(tax, 2))
    print("FINAL BILL  : Rs.", round(final_bill, 2))
    print("===========================================")
    print("Sale saved and inventory updated successfully.")


def sales_menu(products, sales):
    while True:
        print("\n========== B. SALES PROCESSING ==========")
        print("1. Create customer bill")
        print("2. Display previous bills")
        print("0. Back to main menu")

        choice = input("Enter choice: ")

        if choice == "1":
            process_sale(products, sales)
        elif choice == "2":
            if len(sales) == 0:
                print("No sales records available.")
            else:
                for bill in sales:
                    print(bill["bill_number"], "-",
                          bill["customer_name"], "- Rs.",
                          round(bill["final_bill"], 2))
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# -------------------- C. SALES ANALYTICS --------------------

def sales_analytics(products, sales):
    if len(sales) == 0:
        print("No sales data available for analytics.")
        return

    product_quantity = {}
    product_revenue = {}
    category_sales = {}
    total_sales = 0

    for bill in sales:
        total_sales += bill["final_bill"]

        for item in bill["items"]:
            name = item["name"]
            category = item["category"]

            product_quantity[name] = (
                product_quantity.get(name, 0) + item["quantity"]
            )
            product_revenue[name] = (
                product_revenue.get(name, 0) + item["item_total"]
            )
            category_sales[category] = (
                category_sales.get(category, 0) + item["item_total"]
            )

    # Sort products by quantity sold, in descending order.
    top_products = sorted(
        product_quantity.items(),
        key=lambda item: item[1],
        reverse=True
    )

    highest_revenue_product = max(
        product_revenue.items(),
        key=lambda item: item[1]
    )

    average_bill = total_sales / len(sales)

    print("\n========== C. SALES ANALYTICS ==========")

    print("\n1. Top 3 Best-Selling Products")
    for name, quantity in top_products[:3]:
        print(name, "- Units sold:", quantity)

    print("\n2. Total Sales Revenue: Rs.", round(total_sales, 2))

    print("\n3. Product Generating Highest Revenue")
    print(highest_revenue_product[0],
          "- Revenue: Rs.", round(highest_revenue_product[1], 2))

    print("\n4. Average Bill Amount: Rs.", round(average_bill, 2))

    print("\n5. Category-wise Sales")
    for category, amount in category_sales.items():
        print(category, "- Rs.", round(amount, 2))

    print("\n6. Products with Low Stock")
    low_stock = [
        product for product in products.values()
        if product["quantity"] < LOW_STOCK_LIMIT
    ]

    if len(low_stock) == 0:
        print("No low-stock products.")
    else:
        for product in low_stock:
            print(product["name"], "- Quantity:", product["quantity"])


# -------------------- D. REPORTS AND DATA MANAGEMENT --------------------

def generate_daily_report(sales):
    report_date = input("Enter report date (DD-MM-YYYY): ").strip()

    daily_sales = [
        bill for bill in sales
        if bill["date"] == report_date
    ]

    total_amount = sum(bill["final_bill"] for bill in daily_sales)

    print("\n========== DAILY SALES REPORT ==========")
    print("Date:", report_date)
    print("Number of bills:", len(daily_sales))
    print("Total sales: Rs.", round(total_amount, 2))

    if len(daily_sales) == 0:
        print("No sales recorded on this date.")
    else:
        for bill in daily_sales:
            print(bill["bill_number"], "-",
                  bill["customer_name"], "- Rs.",
                  round(bill["final_bill"], 2))


def generate_text_report(products, sales):
    total_revenue = sum(bill["final_bill"] for bill in sales)

    total_products = len(products)

    low_stock = [
        product for product in products.values()
        if product["quantity"] < LOW_STOCK_LIMIT
    ]

    product_quantity = {}

    for bill in sales:
        for item in bill["items"]:
            name = item["name"]
            product_quantity[name] = (
                product_quantity.get(name, 0) + item["quantity"]
            )

    best_selling = sorted(
        product_quantity.items(),
        key=lambda item: item[1],
        reverse=True
    )

    file = open("ShopSmart_Report.txt", "w")

    file.write("========== SHOPSMART REPORT ==========\n")
    file.write("Total number of products: " + str(total_products) + "\n")
    file.write("Total sales revenue: Rs. " + str(round(total_revenue, 2)) + "\n")

    file.write("\nLOW-STOCK PRODUCTS:\n")
    for product in low_stock:
        file.write(
            product["name"] + " - Quantity: "
            + str(product["quantity"]) + "\n"
        )

    file.write("\nBEST-SELLING PRODUCTS:\n")
    for name, quantity in best_selling[:3]:
        file.write(name + " - Units sold: " + str(quantity) + "\n")

    file.close()
    print("Text report generated: ShopSmart_Report.txt")


def reports_menu(products, sales):
    while True:
        print("\n========== D. REPORTS AND DATA MANAGEMENT ==========")
        print("1. Save inventory in CSV")
        print("2. Save sales in JSON")
        print("3. Generate daily sales report")
        print("4. Generate complete text report")
        print("0. Back to main menu")

        choice = input("Enter choice: ")

        if choice == "1":
            save_inventory(products)
            print("Inventory saved in CSV.")
        elif choice == "2":
            save_sales(sales)
            print("Sales saved in JSON.")
        elif choice == "3":
            generate_daily_report(sales)
        elif choice == "4":
            generate_text_report(products, sales)
        elif choice == "0":
            break
        else:
            print("Invalid choice. Try again.")


# -------------------- MAIN APPLICATION --------------------

def main():
    # Load old records whenever the application starts.
    products = load_inventory()
    sales = load_sales()

    print("==============================================")
    print("       WELCOME TO SHOPSMART")
    print(" Retail Store Inventory & Sales Management")
    print("==============================================")

    while True:
        print("\n================ MAIN MENU ================")
        print("A. Product Inventory Management")
        print("B. Sales Processing")
        print("C. Sales Analytics")
        print("D. Reports and Data Management")
        print("0. Exit")

        choice = input("Select a module: ").strip().upper()

        if choice == "A":
            inventory_menu(products)
        elif choice == "B":
            sales_menu(products, sales)
        elif choice == "C":
            sales_analytics(products, sales)
        elif choice == "D":
            reports_menu(products, sales)
        elif choice == "0":
            save_inventory(products)
            save_sales(sales)
            print("Thank you for using ShopSmart. Goodbye!")
            break
        else:
            print("Invalid choice. Please select A, B, C, D or 0.")


if __name__ == "__main__":
    main()
