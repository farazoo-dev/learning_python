#parent
class Expense:
    def __init__(self, item , amount):
         self.item = item
         self.amount = amount
    def show(self):
        print(self.item, self.amount)


#the child
class RecurringExpense(Expense):
     def __init__(self, item, amount, every):
        super().__init__(item, amount)
        self.every = every
#using it together
rent = RecurringExpense("Rent", 20000, "monthly" )
rent.show()
print(rent.every)
rent = Expense("rent", 20000)
rent.show()

#changing a parents method / overriding

class RecurrringExpense(Expense):
     def __init__(self, item, amount, every):
         super().__init__(item, amount)
         self.every = every
     def show(self):
           print(self.item, self.amount, "every",  self.every)


rent = RecurrringExpense("Rent", 20000,  "month" )
rent.show()
food = Expense("Food", 500)
food.show()