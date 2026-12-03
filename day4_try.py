try:
    with open("notes.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("No notes yet. Add one first!")

try:
    age = int(input("Enter your age: "))
    print("Next year you'll be", age + 1)
except ValueError:
    print("Please type a number ")

try:
    with open("me.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("no txt yet.add one first!")

while True:
    try:
        age = int(input("Enter your age: "))
        print("Next year you'll be", age + 1)
        break
    except ValueError:
        print("Please type a number, like 20")

while True:
    try:
        num = int(input("Enter a number: "))
        for i in range (1, 11):
            print(num, "x",  i, "=", num * i ) 
        break
    except ValueError:
        print("Please type a number")