score = 5
def change():
    global score
    score = 99
change()
print(score)
def add_tax(price, tax):
    return price + tax
total = add_tax(100, 10)
print(total)