def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise ValueError("Not enough money")
    return balance - amount


try:
    balance = int(input("Enter the balance: "))
    amount = int(input("Enter the amount to withdraw: "))
    print("New balance:", withdraw(balance, amount))
except ValueError as error:
    print("Problem:", error)