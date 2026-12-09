
import csv
from datetime import date

FILE_NAME = "expenses.csv"

def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: $"))
    description = input("Enter description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date.today(), category, amount, description])

    print("Expense added successfully!")

def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            for row in csv.reader(file):
                print(" | ".join(row))
    except FileNotFoundError:
        print("No expenses recorded yet.")

def spending_summary():
    totals = {}

    try:
        with open(FILE_NAME, "r") as file:
            for row in csv.reader(file):
                category = row[1]
                amount = float(row[2])
                totals[category] = totals.get(category, 0) + amount

        print("\nSpending Summary")
        for category, amount in totals.items():
            print(f"{category}: ${amount:.2f}")

        print(f"Total: ${sum(totals.values()):.2f}")

    except FileNotFoundError:
        print("No expenses recorded yet.")

def main():
    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Spending Summary")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            spending_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
