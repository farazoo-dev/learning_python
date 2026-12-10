import json
from expense import Expense

FILE = "expenses.json"


def save_expenses(expenses):
    data = [e.to_dict() for e in expenses]       # list comprehension
    with open(FILE, "w") as file:
        json.dump(data, file)


def load_expenses():
    try:
        with open(FILE, "r") as file:
            data = json.load(file)
        return [Expense(d["item"], d["amount"], d["category"]) for d in data]
    except FileNotFoundError:
        return []