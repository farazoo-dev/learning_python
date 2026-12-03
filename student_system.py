students = []



def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please type a number")



def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            m = student["marks"]
            file.write(f'{student["name"]},{student["age"]},{m[0]},{m[1]},{m[2]}\n')



def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                student = {
                    "name": parts[0],
                    "age": int(parts[1]),
                    "marks": (int(parts[2]), int(parts[3]), int(parts[4]))
                }
                students.append(student)
    except FileNotFoundError:
        pass


def add_student():
    name = input("Enter student name: ")
    age = get_number("Enter student age: ")        

    marks = []

    for i in range(3):
        mark = get_number("Enter subject marks: ")  
        marks.append(mark)

    student = {
        "name": name,
        "age": age,
        "marks": tuple(marks)
    }

    students.append(student)
    save_students()                               
    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No students found.")
    else:
        for student in students:
            print("\nName:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])


def search_student():
    search_name = input("Enter student name to search: ")

    for student in students:
        if student["name"].lower() == search_name.lower():
            print("Student found!")
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


def calculate_average():
    if len(students) == 0:
        print("No students available.")
        return

    for student in students:
        marks = student["marks"]
        average = sum(marks) / len(marks)

        print(student["name"], "Average:", average)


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