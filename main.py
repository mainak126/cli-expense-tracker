import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (e.g., Food, Travel, Bills): ").strip().capitalize()
    note = input("Enter a short note: ").strip()
    date = datetime.now().strftime("%Y-%m-%d")

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "note": note
    })
    save_expenses(expenses)
    print("Expense saved successfully!")

def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'Date':<12} | {'Category':<12} | {'Amount':<10} | {'Note'}")
    print("-" * 55)
    for item in expenses:
        print(f"{item['date']:<12} | {item['category']:<12} | {item['amount']:<10.2f} | {item['note']}")

def show_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    total = sum(item["amount"] for item in expenses)
    by_category = {}

    for item in expenses:
        cat = item["category"]
        by_category[cat] = by_category.get(cat, 0) + item["amount"]

    print("\n--- Spending Summary ---")
    print(f"Total Spent: {total:.2f}\n")
    for cat, amt in by_category.items():
        print(f"{cat}: {amt:.2f}")

def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
