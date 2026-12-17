age = int(input("Enter your age: "))

ticket_answer = input("Do you have a ticket? (YES/NO): ").lower()

while ticket_answer not in ["yes", "no"]:
    print("Invalid answer. Please enter yes or no.")
    ticket_answer = input("Do you have a ticket? (YES/NO): ").lower()

has_tickets = ticket_answer == "yes"

if age >= 18 and has_tickets:
    print("You are welcome")
else:
    print("Sorry! You cannot enter")

day = (input("enter the day:")).lower()
if day == "saturday" or day == "sunday":
    print("it is a weekend!")
else:
    print("it is a weekday!")
age = int(input("enter your age")) 
has_parent = input("do you have a parent? (yes/no)")
has_parent =  has_parent == "yes"

is_banned = False

if not is_banned:
    print("Welcome")

if age >= 18 or (age >= 13 and has_parent):
    print("Allowed")
else:
    print("not allowed")