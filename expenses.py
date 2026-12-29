import json
from tabulate import tabulate
import argparse



def total_spent(expenses):
    # return the sum of all amounts
    return sum(expense["amount"] for expense in expenses)

def total_by_category(expenses):
    # return a dict: category -> total
    category_totals = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount
    return category_totals
def load_expenses():
    # Load expenses from a file or database (not implemented)
    try:
        with open("expenses.json", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []
    return data  

def save_expenses(expenses):
    # Save expenses to a file or database (not implemented)
    with open("expenses.json", "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=4) 

def add_expense(expenses, name, amount, category):
    expenses.append({"name": name, "amount": amount, "category": category})

parser = argparse.ArgumentParser(description="Expense calculator")
commands = parser.add_subparsers(dest="command", required=True)

add = commands.add_parser("add", help="add an expense")
add.add_argument("name")
add.add_argument("amount", type=float)
add.add_argument("category")

commands.add_parser("list", help="show all expenses")
commands.add_parser("summary", help="show totals")

clear = commands.add_parser("clear", help="delete all expenses")
clear.add_argument("-y", "--yes", action="store_true", help="skip confirmation prompt")

args = parser.parse_args()
expenses = load_expenses()

if args.command == "add":
    add_expense(expenses, args.name, args.amount, args.category)
    save_expenses(expenses)
    print("Added", args.name)
elif args.command == "list":
    print(tabulate(expenses, headers="keys"))
elif args.command == "summary":
    print("total spent:", total_spent(expenses))
    print("by category:", total_by_category(expenses))
elif args.command == "clear":
    if not expenses:
        print("No expenses to delete.")
    elif args.yes or input("Delete ALL expenses? (y/n): ").strip().lower() == "y":
        expenses.clear()
        save_expenses(expenses)
        print("All expenses deleted.")
    else:
        print("Cancelled.")    