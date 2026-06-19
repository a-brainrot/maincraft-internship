import csv
from datetime import datetime

FILE_NAME = "expenses.csv"

# Create file with headers if it doesn't exist
def initialize_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Amount", "Category", "Description"])
    except FileExistsError:
        pass


# Add expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Shopping/etc): ")
    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, description])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


# Search by category
def search_category():
    category = input("Enter category to search: ")

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        print("\nMatching Expenses:")
        for row in reader:
            if row["Category"].lower() == category.lower():
                print(row)
                found = True

    if not found:
        print("No expenses found.")


# Total spent per category
def category_total():
    totals = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            totals[category] = totals.get(category, 0) + amount

    print("\nTotal Spending by Category:")
    for category, total in totals.items():
        print(f"{category}: ₹{total}")


# Monthly spending
def monthly_total():
    month = input("Enter month (YYYY-MM): ")

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Date"].startswith(month):
                total += float(row["Amount"])

    print(f"Total spending for {month}: ₹{total}")


# Main menu
def main():
    initialize_file()

    while True:
        print("\n===== Expense Tracker 2.0 =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search by Category")
        print("4. Total Spending by Category")
        print("5. Monthly Spending")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_category()
        elif choice == "4":
            category_total()
        elif choice == "5":
            monthly_total()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()