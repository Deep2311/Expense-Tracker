import csv
import os

FILE_PATH = "data/expenses.csv"

def init_file():
    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["amount", "category", "note"])

def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category: ")
    note = input("Enter note: ")

    with open(FILE_PATH, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([amount, category, note])

    print("✅ Expense saved")

def view_expenses():
    if not os.path.exists(FILE_PATH):
        print("No expenses found.")
        return

    print("\n--- All Expenses ---")
    with open(FILE_PATH, "r") as f:
        reader = csv.reader(f)
        header = next(reader)  # skip header
        for row in reader:
            amount, category, note = row
            print(f"₹{amount} | {category} | {note}")

def category_summary():
    summary = {}

    with open(FILE_PATH, "r") as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        for amount, category, note in reader:
            amount = float(amount)
            summary[category] = summary.get(category, 0) + amount

    print("\n--- Category-wise Summary ---")
    for cat, total in summary.items():
        print(f"{cat} -> ₹{total}")
