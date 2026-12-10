from expense import Expense
from storage import save_expenses, load_expenses

expenses = load_expenses()


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please type a number")


def add_expense():
    item = input("What did you buy? ")
    amount = get_number("Amount: ")
    category = input("Category (food/transport/books/other): ").lower()
    expenses.append(Expense(item, amount, category))
    save_expenses(expenses)
    print("Saved!")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for number, e in enumerate(expenses, 1):
        print(number, end=". ")
        e.show()


def view_biggest():
    ordered = sorted(expenses, key=lambda e: e.amount, reverse=True)
    for e in ordered:
        e.show()


def show_totals():
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    total = sum([e.amount for e in expenses])
    print("Total spent:", total)

    totals = {}
    for e in expenses:
        totals[e.category] = totals.get(e.category, 0) + e.amount

    for category, amount in totals.items():
        print(category, ":", amount)


def delete_expense():
    view_expenses()
    if len(expenses) == 0:
        return
    number = int(get_number("Number to delete: "))
    if 1 <= number <= len(expenses):
        removed = expenses.pop(number - 1)
        save_expenses(expenses)
        print("Deleted", removed.item)
    else:
        print("Invalid number")


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. View all")
    print("3. Biggest first")
    print("4. Totals")
    print("5. Delete expense")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        view_biggest()
    elif choice == "4":
        show_totals()
    elif choice == "5":
        delete_expense()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")