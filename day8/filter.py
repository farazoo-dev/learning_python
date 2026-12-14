expenses = [
    {"item": "Food", "month": 11, "amount": 500},
    {"item": "Bus", "month": 12, "amount": 150},
    {"item": "Books", "month": 12, "amount": 1200},
]

#Long way
december = []
for e in expenses:
    if e["month"] == 12:
        december.append(e)

#Short way 
december2 = [e for e in expenses if e["month"] == 12]

print(december2)

#Collect just the amounts
amounts = [e["amount"] for e in december2]
print(amounts)          
print(sum(amounts))     