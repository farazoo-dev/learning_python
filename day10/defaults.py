def greet(name, greeting="Hello"):
    print(greeting + ", " + name)


def withdraw(balance, amount, fee=0):
    total = amount + fee
    if total > balance:
        raise ValueError("Not enough money")
    return balance - total


greet("Ali")                      
greet("Sara", "Good morning")   
greet(greeting="Hi", name="Usman") 

print(withdraw(100, 30))           
print(withdraw(100, 30, fee=5))    