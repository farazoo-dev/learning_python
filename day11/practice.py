# 1. Logical operators
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("You can enter")

day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("Weekend")

is_banned = False
if not is_banned:
    print("Welcome")


# 2. continue
for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n)


# 3. None
def find_student(students, name):
    for s in students:
        if s == name:
            return s
    return None

result = find_student(["Ali", "Sara"], "Usman")
if result is None:
    print("Not found")


# 4. Scope (pass in and return, not global)
def add_tax(price, tax):
    return price + tax

print(add_tax(100, 10))


# 5. try / except / else / finally
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Not a number")
else:
    print("You typed", number)
finally:
    print("Program finished")