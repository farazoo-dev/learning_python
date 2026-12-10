class Expense:
    def __init__(self, item, amount, category):
        self.item = item
        self.amount = amount
        self.category = category

    def show(self):
        print(f"{self.item} | {self.category} | {self.amount}")

    def to_dict(self):
        return {"item": self.item, "amount": self.amount, "category": self.category}