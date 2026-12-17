for n in range (1,6):
    if n == 3:
        continue
    print(n)
print("\n")
for n in range (3,6):
    if n == 5:
        continue
    print(n)
print("\n")
marks = [12,-10,50,40,90,100]
obtained = 0
total = 600
for mark in marks:
    if mark < 0 or mark > 100:
        continue
    obtained += mark
print(" Total Marks:", obtained, "out of ", total)

result = None
print(result)     
if result is None:
    print("No result yet")     
students = [
    {"name": "Ali", "age": 20},
    {"name": "Ahmed", "age": 21},
    {"name": "Sara", "age": 19}
]


def find_student(students, name):
    for s in students:
        if s["name"] == name:
            return s
    return None

result = find_student(students, "Ali")
if result is None:
    print("Not found")
else:
    print(result)