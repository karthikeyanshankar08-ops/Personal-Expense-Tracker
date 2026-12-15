import json
import os
from datetime import datetime


class ExpenseTracker:

    def __init__(self):
        self.filename = "transactions.json"
        self.transactions = []
        self.load_data()

    # Load previously saved transactions
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.transactions = json.load(file)
            except (json.JSONDecodeError, OSError):
                self.transactions = []

    # Save transactions into JSON file
    def save_data(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.transactions, file, indent=4)

    # Add income
    def add_income(self):
        try:
            amount = float(input("Enter income amount: ₹"))

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

            source = input("Enter income source: ").strip()
            if not source:
                print("Income source cannot be empty.")
                return

            transaction = {
                "type": "Income",
                "amount": amount,
                "category": source,
                "date": datetime.now().strftime("%Y-%m-%d")
            }

            self.transactions.append(transaction)
            self.save_data()
            print("Income added successfully!")

        except ValueError:
            print("Please enter a valid amount.")

    # Add expense
    def add_expense(self):
        try:
            amount = float(input("Enter expense amount: ₹"))

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

            category = input(
                "Enter category (Food/Travel/Shopping/Bills/Other): "
            ).strip()
            if not category:
                print("Expense category cannot be empty.")
                return

            transaction = {
                "type": "Expense",
                "amount": amount,
                "category": category,
                "date": datetime.now().strftime("%Y-%m-%d")
            }

            self.transactions.append(transaction)
            self.save_data()
            print("Expense added successfully!")

        except ValueError:
            print("Please enter a valid amount.")

    # Display all transactions
    def view_transactions(self):
        if not self.transactions:
            print("\nNo transactions found.")
            return

        print("\n------- TRANSACTION HISTORY -------")
        for index, transaction in enumerate(self.transactions, start=1):
            print(
                f"{index}. {transaction['date']} | "
                f"{transaction['type']} | "
                f"{transaction['category']} | "
                f"₹{transaction['amount']:.2f}"
            )

    # Calculate financial summary
    def show_summary(self):
        total_income = sum(
            item["amount"] for item in self.transactions
            if item["type"] == "Income"
        )
        total_expense = sum(
            item["amount"] for item in self.transactions
            if item["type"] == "Expense"
        )
        balance = total_income - total_expense

        print("\n------- FINANCIAL SUMMARY -------")
        print(f"Total Income      : ₹{total_income:.2f}")
        print(f"Total Expenses    : ₹{total_expense:.2f}")
        print(f"Remaining Balance : ₹{balance:.2f}")

    # Show expense totals by category
    def category_summary(self):
        categories = {}

        for transaction in self.transactions:
            if transaction["type"] == "Expense":
                category = transaction["category"]
                categories[category] = (
                    categories.get(category, 0) + transaction["amount"]
                )

        print("\n------- EXPENSE CATEGORY SUMMARY -------")
        if not categories:
            print("No expenses recorded.")
            return

        for category, amount in categories.items():
            print(f"{category}: ₹{amount:.2f}")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n================================")
        print("      PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Financial Summary")
        print("5. Expense Category Summary")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            tracker.add_income()
        elif choice == "2":
            tracker.add_expense()
        elif choice == "3":
            tracker.view_transactions()
        elif choice == "4":
            tracker.show_summary()
        elif choice == "5":
            tracker.category_summary()
        elif choice == "6":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
