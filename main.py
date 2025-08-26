# Aryan's Cafe Menu & Billing System — Enhanced Version
# Features:
# - Categorized menu with recommendations
# - Multiple items & quantities
# - Discount support (flat or percentage)
# - GST/Tax calculation
# - Save bill to text files in ./bills
# - Persistent daily sales log in sales.csv

from datetime import datetime
import os
import csv

TAX_RATE = 0.18  # 18% GST by default
BILLS_DIR = "bills"
SALES_CSV = "sales.csv"


def ensure_dirs():
    os.makedirs(BILLS_DIR, exist_ok=True)


def init_sales_csv():
    """Create sales.csv with header if it does not exist."""
    if not os.path.exists(SALES_CSV):
        with open(SALES_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "customer_name", "customer_address",
                             "items_count", "subtotal", "discount", "tax", "total"])


def create_item(item_name, price, category, recommended_items=None, counter=[0]):
    """Creates an item dictionary with unique ID.
    NOTE: using a list for counter acts like a static variable across calls.
    """
    if recommended_items is None:
        recommended_items = []
    counter[0] += 1
    return {
        "id": counter[0],
        "itemName": item_name,
        "price": float(price),
        "category": category,
        "recommendedItems": recommended_items
    }


def display_menu(menu):
    """Displays the menu items grouped by category."""
    print("\n\t\tAryan's Cafe Menu")
    print("\t\t" + "-" * 22)
    categories = sorted({item["category"] for item in menu})
    for category in categories:
        print(f"\n\t{category.upper()}")
        print("\t" + "-" * 30)
        for item in menu:
            if item["category"] == category:
                print(f"\t{item['itemName']:<25} ₹{item['price']:>6.2f}")
                if item["recommendedItems"]:
                    print(f"\t  ↳ Recommended with: {', '.join(item['recommendedItems'])}")


def compute_bill(lines, discount_value=0.0, discount_type="none"):
    """Compute subtotal, discount, tax and total.
    discount_type: 'none' | 'percent' | 'flat'
    discount_value: percent (e.g., 10 for 10%) or flat currency amount
    """
    subtotal = sum(line["price"] for line in lines)
    discount = 0.0
    if discount_type == "percent":
        discount = (discount_value / 100.0) * subtotal
    elif discount_type == "flat":
        discount = min(discount_value, subtotal)  # cap at subtotal

    taxable_amount = max(subtotal - discount, 0.0)
    tax = taxable_amount * TAX_RATE
    total = taxable_amount + tax
    return subtotal, discount, tax, total


def save_bill_txt(customer_name, customer_address, lines, subtotal, discount, tax, total):
    """Save a human-readable bill to ./bills directory."""
    ensure_dirs()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(BILLS_DIR, f"bill_{timestamp}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Aryan Cafe\n")
        f.write(f"{'-'*40}\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Customer: {customer_name}\n")
        f.write(f"Address : {customer_address}\n\n")
        f.write(f"{'ID':<4}{'Category':<15}{'ItemName':<20}{'Price':>10}\n")
        f.write(f"{'-'*60}\n")
        for line in lines:
            f.write(f"{line['id']:<4}{line['category']:<15}{line['itemName']:<20}{line['price']:>10.2f}\n")
        f.write(f"{'-'*60}\n")
        f.write(f"{'Subtotal':<40}{subtotal:>20.2f}\n")
        f.write(f"{'Discount':<40}{-discount:>20.2f}\n")
        f.write(f"{'GST (18%)':<40}{tax:>20.2f}\n")
        f.write(f"{'Total':<40}{total:>20.2f}\n")
        f.write("\nThank you for visiting!\n")
    return filename


def append_sales_log(customer_name, customer_address, items_count, subtotal, discount, tax, total):
    """Append a row to sales.csv for aggregating daily sales later."""
    init_sales_csv()
    with open(SALES_CSV, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().isoformat(timespec="seconds"),
                         customer_name, customer_address, items_count,
                         f"{subtotal:.2f}", f"{discount:.2f}", f"{tax:.2f}", f"{total:.2f}"])


def prompt_discount():
    """Prompt user for discount input & validate."""
    while True:
        choice = input("Any discount? (n = none, p = percent, f = flat) : ").strip().lower()
        if choice in ("n", "p", "f", ""):
            if choice in ("n", ""):
                return "none", 0.0
            elif choice == "p":
                while True:
                    try:
                        val = float(input("Enter discount % (e.g., 10 for 10%): "))
                        if val < 0 or val > 100:
                            print("Please enter a value between 0 and 100.")
                            continue
                        return "percent", val
                    except ValueError:
                        print("Please enter a valid number.")
            elif choice == "f":
                while True:
                    try:
                        val = float(input("Enter flat discount amount: "))
                        if val < 0:
                            print("Please enter a non-negative amount.")
                            continue
                        return "flat", val
                    except ValueError:
                        print("Please enter a valid number.")
        else:
            print("Invalid choice. Please type n, p, or f.")


def main():
    ensure_dirs()
    init_sales_csv()

    # Menu
    menu_items = [
        # Burgers
        create_item("Cheeseburger", 89, "Burgers", ["Fries", "Soda"]),
        create_item("Bacon Cheeseburger", 99, "Burgers", ["Fries", "Soda"]),
        create_item("Veggie Burger", 79, "Burgers", ["Fries", "Side Salad"]),
        # Pizzas
        create_item("Pepperoni Pizza", 199, "Pizzas", ["Garlic Bread"]),
        create_item("Cheese Pizza", 149, "Pizzas", ["Garlic Bread"]),
        create_item("Hawaiian Pizza", 229, "Pizzas", ["Garlic Bread"]),
        create_item("Veggie Pizza", 129, "Pizzas", ["Garlic Bread"]),
        create_item("Meat Lovers Pizza", 249, "Pizzas", ["Garlic Bread"]),
        # Sides
        create_item("Fries", 49, "Sides"),
        create_item("Onion Rings", 69, "Sides"),
        create_item("Side Salad", 59, "Sides"),
        # Soft Drinks
        create_item("Coke", 20, "Soft Drinks"),
        create_item("Sprite", 25, "Soft Drinks"),
        create_item("Orange Juice", 30, "Soft Drinks"),
        # Coffee
        create_item("Regular Coffee", 20, "Coffee"),
        create_item("Cappuccino", 49, "Coffee"),
        create_item("Latte", 99, "Coffee"),
    ]

    print("\nHello Everyone.......")
    customer_name = input("Enter your name: ").strip() or "Guest"
    customer_address = input("Enter your address: ").strip() or "-"

    display_menu(menu_items)
    print("\nStart ordering (type item name). Type 'q' to finish.\n")

    ordered_lines = []
    total_items = 0
    while True:
        choice = input("Item name (or 'q' to quit): ").strip()
        if choice.lower() == "q":
            break
        # find item (case-insensitive)
        chosen = next((it for it in menu_items if it["itemName"].lower() == choice.lower()), None)
        if not chosen:
            print("Item not found, please try again.")
            continue
        # quantity
        try:
            qty = int(input(f"Quantity for {chosen['itemName']}: "))
            if qty <= 0:
                print("Quantity must be positive.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue
        line = create_item(chosen["itemName"], chosen["price"] * qty, chosen["category"])
        ordered_lines.append(line)
        total_items += qty
        print(f"Added: {chosen['itemName']} x{qty}")

    if total_items == 0:
        print("You haven't ordered any items.")
        return

    # Discount
    discount_type, discount_value = prompt_discount()

    # Totals
    subtotal, discount, tax, total = compute_bill(ordered_lines, discount_value, discount_type)

    # Print bill
    print("\n" + "-" * 60)
    print("Aryan Cafe — BILL")
    print("-" * 60)
    print(f"Customer: {customer_name} | Address: {customer_address}")
    print(f"{'ID':<4}{'Category':<15}{'ItemName':<20}{'Price':>10}")
    print("-" * 60)
    for line in ordered_lines:
        print(f"{line['id']:<4}{line['category']:<15}{line['itemName']:<20}{line['price']:>10.2f}")
    print("-" * 60)
    print(f"{'Subtotal':<40}{subtotal:>20.2f}")
    if discount > 0:
        label = "Discount ({}{})".format(f'{discount_value:.0f}%' if discount_type=='percent' else '₹', '' if discount_type=='percent' else f'{discount_value:.2f}')
        print(f"{label:<40}{-discount:>20.2f}")
    else:
        print(f"{'Discount':<40}{-0.00:>20.2f}")
    print(f"{'GST (18%)':<40}{tax:>20.2f}")
    print(f"{'Total':<40}{total:>20.2f}")
    print("-" * 60)
    print("Thanks for visiting!\n")

    # Save to files
    bill_path = save_bill_txt(customer_name, customer_address, ordered_lines, subtotal, discount, tax, total)
    append_sales_log(customer_name, customer_address, total_items, subtotal, discount, tax, total)
    print(f"Bill saved to: {bill_path}")
    print(f"Sales log updated: {SALES_CSV}")


if __name__ == "__main__":
    main()
