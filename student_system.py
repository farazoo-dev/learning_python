import json

students = []


# NEW: the blueprint for every student
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def show(self):
        print("\nName:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("Average:", self.average())

    def to_dict(self):
        return {"name": self.name, "age": self.age, "marks": self.marks}


def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please type a number")


# CHANGED: turns each student object into a dictionary before saving
def save_students():
    data = []
    for s in students:
        data.append(s.to_dict())

    with open("students.json", "w") as file:
        json.dump(data, file)


# CHANGED: rebuilds Student objects from the saved dictionaries
# (no "global" needed anymore, because append doesn't replace the list)
def load_students():
    try:
        with open("students.json", "r") as file:
            data = json.load(file)

        for item in data:
            s = Student(item["name"], item["age"], item["marks"])
            students.append(s)
    except FileNotFoundError:
        pass


# CHANGED: builds a Student object instead of a dictionary
def add_student():
    name = input("Enter student name: ")
    age = get_number("Enter student age: ")

    marks = []

    for i in range(3):
        mark = get_number("Enter subject marks: ")
        marks.append(mark)

    s = Student(name, age, marks)
    students.append(s)
    save_students()
    print("Student added successfully!")


# CHANGED: each student shows itself
def view_students():
    if len(students) == 0:
        print("No students found.")
    else:
        for s in students:
            s.show()


# CHANGED: uses s.name and s.show()
def search_student():
    search_name = input("Enter student name to search: ")

    for s in students:
        if s.name.lower() == search_name.lower():
            print("Student found!")
            s.show()
            return

    print("Student not found.")


# CHANGED: uses the average() method
def calculate_average():
    if len(students) == 0:
        print("No students available.")
        return

    for s in students:
        print(s.name, "Average:", s.average())


load_students()

while True:

    print("\n===== STUDENT INFORMATION SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Calculate Average")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_average()

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")