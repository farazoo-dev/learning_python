file = open("notes.txt", "w")
file.write("Hello from python\n")
file.write("This is  line\n")
file.close()
file = open("notes.txt","r" )
text =file.read()
file.close()
print(text)
with open("notes.txt", "a")  as  file:
      file.write("line 3")
with open("notes.txt", "r") as file:
      for line in file:
        print(line.strip())

name = input("Enter your name: ")
age = int(input("Enter your age: "))

with open("me.txt", "w") as file:
    file.write(f"name={name}\n")
    file.write(f"age={age}\n")

with open("me.txt", "r") as file:
    text = file.read()

print("Welcome back")
print(text)