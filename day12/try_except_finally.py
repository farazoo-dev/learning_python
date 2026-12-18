
def ask():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    return num1, num2


def add(a, b):
    try:
        result = a + b
    except TypeError:
        print("Please enter valid numbers")
    else:
        print("RESULT:", result)
    finally:
        print("Addition completed")


def subtract(a, b):
    try:
        result = a - b
    except TypeError:
        print("Please enter valid numbers")
    else:
        print("RESULT:", result)
    finally:
        print("Subtraction completed")


def multiply(a, b):
    try:
        result = a * b
    except TypeError:
        print("Please enter valid numbers")
    else:
        print("RESULT:", result)
    finally:
        print("Multiplication completed")


def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("You cannot divide by zero")
    except TypeError:
        print("Please enter valid numbers")
    else:
        print("RESULT:", result)
    finally:
        print("Division completed")


while True:

    print("\n===== PYTHON CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Choose an operation (1-5): ")

    if choice == "5":
        print("Calculator closed")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice. Try again.")
        continue

    try:
        num1, num2 = ask()

        if choice == "1":
            add(num1, num2)

        elif choice == "2":
            subtract(num1, num2)

        elif choice == "3":
            multiply(num1, num2)

        elif choice == "4":
            divide(num1, num2)

    except ValueError:
        print("Please enter valid numbers")

    finally:
        print("Returning to calculator menu...")
