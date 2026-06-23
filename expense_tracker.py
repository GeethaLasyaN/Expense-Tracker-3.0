import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"

HEADERS = ["id", "date", "description", "amount", "category"]


def ensure_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)


def read_expenses():
    ensure_csv()

    with open(CSV_FILE, "r", encoding="utf-8") as file:
        return list(csv.reader(file))


def write_expenses(rows):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(rows)


def add_expense():
    print("\nADD EXPENSE")

    description = input("Description: ").strip()

    try:
        amount = float(input("Amount: ₹"))
    except ValueError:
        print("Invalid amount!")
        return

    if amount <= 0:
        print("Amount must be greater than 0")
        return

    category = input("Category: ").strip()

    if not category:
        print("Category cannot be empty")
        return

    expense_id = str(int(datetime.now().timestamp() * 1000))
    date = datetime.now().strftime("%Y-%m-%d")

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            expense_id,
            date,
            description,
            amount,
            category.title()
        ])

    print("Expense Added Successfully!")


def view_expenses():
    rows = read_expenses()

    if len(rows) <= 1:
        print("No expenses found.")
        return

    print("\n===== ALL EXPENSES =====")

    total = 0

    for row in rows[1:]:
        print(
            f"\nID: {row[0]}"
            f"\nDate: {row[1]}"
            f"\nDescription: {row[2]}"
            f"\nAmount: ₹{row[3]}"
            f"\nCategory: {row[4]}"
        )

        print("-" * 40)

        total += float(row[3])

    print(f"\nTotal Records: {len(rows)-1}")
    print(f"Total Spending: ₹{total:.2f}")


def search_category():
    category = input("Enter Category: ").strip().lower()

    rows = read_expenses()[1:]

    results = []
    subtotal = 0

    for row in rows:
        if row[4].lower() == category:
            results.append(row)
            subtotal += float(row[3])

    if not results:
        print("No records found.")
        return

    print("\nCATEGORY RESULTS")

    for row in results:
        print(
            f"{row[0]} | {row[1]} | "
            f"{row[2]} | ₹{row[3]} | {row[4]}"
        )

    print(f"\nCategory Total: ₹{subtotal:.2f}")


def monthly_total():
    month = input("Enter Month (YYYY-MM): ")

    rows = read_expenses()[1:]

    total = 0

    for row in rows:
        if row[1].startswith(month):
            total += float(row[3])

    print(f"\nTotal for {month}: ₹{total:.2f}")


def delete_expense():
    expense_id = input("Enter Expense ID: ")

    rows = read_expenses()

    updated_rows = [rows[0]]
    found = False

    for row in rows[1:]:
        if row[0] != expense_id:
            updated_rows.append(row)
        else:
            found = True

    if found:
        write_expenses(updated_rows)
        print("Expense Deleted Successfully!")
    else:
        print("Expense ID Not Found!")


def edit_expense():
    expense_id = input("Enter Expense ID to Edit: ")

    rows = read_expenses()

    found = False

    for row in rows[1:]:
        if row[0] == expense_id:

            print(f"Current Description: {row[2]}")
            print(f"Current Amount: {row[3]}")
            print(f"Current Category: {row[4]}")

            row[2] = input("New Description: ").strip()

            try:
                row[3] = float(input("New Amount: ₹"))
            except ValueError:
                print("Invalid amount!")
                return

            row[4] = input("New Category: ").title()

            found = True
            break

    if found:
        write_expenses(rows)
        print("Expense Updated Successfully!")
    else:
        print("Expense ID Not Found!")


def category_analytics():
    rows = read_expenses()[1:]

    if not rows:
        print("No data available.")
        return

    analytics = {}

    for row in rows:
        category = row[4]
        amount = float(row[3])

        analytics[category] = analytics.get(category, 0) + amount

    print("\nCATEGORY ANALYTICS")

    for category, amount in analytics.items():
        print(f"{category:<15} ₹{amount:.2f}")

    highest = max(analytics, key=analytics.get)

    print("\nTOP CATEGORY")
    print(f"{highest} → ₹{analytics[highest]:.2f}")


def menu():

    ensure_csv()

    while True:

        print("\n" + "=" * 40)
        print("      EXPENSE TRACKER 3.0")
        print("=" * 40)

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Category")
        print("4. Monthly Total")
        print("5. Delete Expense")
        print("6. Edit Expense")
        print("7. Analytics")
        print("8. Exit")

        choice = input("\nChoose Option: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_category()

        elif choice == "4":
            monthly_total()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            edit_expense()

        elif choice == "7":
            category_analytics()

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    menu()