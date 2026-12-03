with open("me.txt", "r") as file:
    text = file.read()

print("Welcome back")
print(text)
 
with open("notes.txt" , "r") as file:
    text = file.read()

print("notes:")
print(text)

with open("notes.txt", "r") as file:
    number = 1
    for line in file:
        print(number, ":", line.strip())
        number += 1