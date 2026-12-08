class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(self.owner, "deposited", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print(self.owner, "does not have enough money")
        else:
            self.balance -= amount
            print(self.owner, "withdrew", amount)

    def show(self):
        print(self.owner, "has", self.balance)


acc1 = BankAccount("Ali", 1000)
acc2 = BankAccount("Usman", 500)

acc1.deposit(200)
acc1.withdraw(300)
acc2.withdraw(800)

acc1.show()
acc2.show()