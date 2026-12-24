expenses = [
    {"name": "chai", "amount": 20, "category": "food"},
    {"name": "auto", "amount": 50, "category": "travel"},
    {"name": "samosa", "amount": 30, "category": "food"},
]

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

print(total_spent(expenses))
print(total_by_category(expenses))
