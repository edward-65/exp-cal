import json
from tabulate import tabulate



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

expenses = load_expenses()
add_expense(expenses, "coffee", 15, "food")
save_expenses(expenses)

print("total spent:", total_spent(expenses))
print("by category:", total_by_category(expenses))

print(tabulate(expenses, headers="keys"))

# expenses = load_expenses()
# add_expense(expenses, "auto", 50, "travel")
# save_expenses(expenses)

# print("total spent:", total_spent(expenses))
# print("by category:", total_by_category(expenses))

# expenses = load_expenses()
# add_expense(expenses, "tea", 20, "food")
# save_expenses(expenses)

# print("total spent:", total_spent(expenses))
# print("by category:", total_by_category(expenses))
